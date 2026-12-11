"""Run from the project root with streamlit run app.py."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path

import streamlit as st

from src.analysis import TopicModels, train_classifier
from src.conversation import NewsConversation
from src.data_processing import read_bbc, read_coverage
from src.language_models import SemanticSearch
from src.multilingual import LanguageProcessor, compare_coverage
from src.system import prepare_index, trends


@st.cache_resource(show_spinner="Training the BBC model and indexing the demo articles…")
def load_demo(bbc_bytes):
    """Fit once per uploaded BBC file. Keep each user's query state separate."""
    import nltk
    import spacy
    from nltk.sentiment import SentimentIntensityAnalyzer

    bbc = read_bbc(BytesIO(bbc_bytes))
    classifier, metrics, _ = train_classifier(bbc)
    topics = TopicModels().fit(bbc.text)
    coverage = read_coverage(Path(__file__).parent / "data/raw/coverage.csv")
    nltk.download("vader_lexicon", quiet=True)
    analysis_tools = (classifier, topics, LanguageProcessor(),
                      spacy.load("en_core_web_sm"), SentimentIntensityAnalyzer())
    articles = prepare_index(coverage, *analysis_tools).reset_index(drop=True)
    return articles, SemanticSearch(articles), metrics, analysis_tools


def main():
    st.set_page_config(page_title="NewsBot 2.0", layout="wide")
    st.title("NewsBot 2.0")
    st.caption("Search and compare English and Spanish coverage of Artemis II.")
    uploaded = st.file_uploader("BBC News Train.csv", type=["csv"])
    if uploaded is None:
        st.info("Upload the labeled BBC training file to start the bundled four-article demo.")
        return
    bbc_bytes = uploaded.getvalue()
    try:
        articles, search, metrics, analysis_tools = load_demo(bbc_bytes)
    except (ValueError, OSError, ImportError) as error:
        st.error(f"Could not load the demo: {error}")
        return

    first, second = st.columns(2)
    first.metric("BBC holdout accuracy", f"{metrics['test_accuracy']:.2%}")
    second.metric("BBC holdout macro F1", f"{metrics['test_macro_f1']:.2%}")
    data_key = sha256(bbc_bytes).hexdigest()
    if st.session_state.get("demo_key") != data_key:
        st.session_state.demo_key = data_key
        st.session_state.bot = NewsConversation(articles, search, as_of=articles.published_at.max())
    bot = st.session_state.bot

    search_tab, compare_tab, trends_tab, analyze_tab = st.tabs(
        ["Search", "Compare coverage", "Trends", "Analyze articles"]
    )
    with search_tab:
        with st.form("search"):
            query = st.text_input("Search query", "Orion splashdown from this week")
            submitted = st.form_submit_button("Search")
        if submitted:
            command = query.strip().lower()
            if not command or command.startswith(("export", "compare", "summarize")):
                st.info("Enter a search phrase. Use the tabs and buttons for other actions.")
            else:
                response = bot.ask(query)
                if isinstance(response, str):
                    st.info(response)
        results = bot.last_results
        if not results.empty:
            columns = ["title", "source", "published_at", "sentiment", "url"]
            st.dataframe(results[columns], hide_index=True)
            if st.checkbox("Show summaries of the top two results"):
                st.dataframe(bot.ask("summarize the top two"), hide_index=True)
            st.download_button("Download CSV", results[columns].to_csv(index=False),
                               "newsbot_results.csv", "text/csv")

    with compare_tab:
        event = st.selectbox("Event", sorted(articles.event_id.unique()))
        st.dataframe(compare_coverage(articles, event), hide_index=True)
        st.caption("The demo pairs two publishers across two languages. Tone reflects the selected text.")
    with trends_tab:
        mood, topics = trends(articles)
        st.line_chart(mood["mean_sentiment"])
        st.bar_chart(topics.rename(columns=str))
    with analyze_tab:
        st.write("Analyze an English or Spanish article, or upload a CSV using the coverage template.")
        mode = st.radio("Input", ["Paste an article", "Upload coverage CSV"], horizontal=True)
        if mode == "Paste an article":
            article_text = st.text_area("Article text", max_chars=10000)
            if st.button("Analyze article", disabled=not article_text.strip()):
                import pandas as pd

                row = {
                    "id": "pasted", "title": "Pasted article", "text": article_text,
                    "published_at": pd.Timestamp.now(tz="UTC"), "source": "User input",
                    "url": "", "event_id": "pasted",
                }
                try:
                    analyzed = prepare_index(pd.DataFrame([row]), *analysis_tools).iloc[0]
                    st.write(f"Language: {analyzed.language} · Category: {analyzed.category} · Tone: {analyzed.sentiment}")
                    st.write(search.summarize(analyzed.text_en))
                    if analyzed.entities:
                        st.write("Entities", analyzed.entities)
                except ValueError as error:
                    st.info(str(error))
        else:
            coverage_file = st.file_uploader("Dated coverage CSV", type=["csv"], key="batch")
            if st.button("Analyze coverage", disabled=coverage_file is None):
                try:
                    batch = read_coverage(BytesIO(coverage_file.getvalue()))
                    if len(batch) > 25:
                        st.info("Use up to 25 articles per batch for this demo.")
                    else:
                        analyzed = prepare_index(batch, *analysis_tools)
                        st.dataframe(analyzed[["title", "language", "category", "sentiment", "topic"]], hide_index=True)
                except ValueError as error:
                    st.info(str(error))


if __name__ == "__main__":
    main()
