"""Run from the project root with streamlit run app.py."""
from hashlib import sha256
from io import BytesIO


import streamlit as st

from src.quick_demo import load_sample, fit_upload
from src.conversation import NewsConversation
from src.data_processing import read_article_batch, read_bbc
from src.language_models import SemanticSearch
from src.multilingual import LanguageProcessor, compare_coverage
from src.system import prepare_index, trends


@st.cache_resource(show_spinner=False)
def sample():
    return load_sample()


@st.cache_resource(show_spinner="Preparing translation, entity recognition and sentiment models…")
def language_tools():
    import nltk
    import spacy
    from nltk.sentiment import SentimentIntensityAnalyzer
    nltk.download("vader_lexicon", quiet=True)
    return LanguageProcessor(), spacy.load("en_core_web_sm"), SentimentIntensityAnalyzer()


@st.cache_resource(show_spinner="Building the MiniLM semantic index…")
def semantic_index():
    return SemanticSearch(sample()[0])


def training():
    with st.spinner("Fitting the uploaded BBC dataset…"):
        return fit_upload(read_bbc(BytesIO(st.session_state.bbc_file.getvalue())))


def main():
    st.set_page_config(page_title="NewsBot 2.0", layout="wide")
    st.title("NewsBot 2.0")
    st.caption("Search and compare English and Spanish coverage of Artemis II.")
    articles, search, metrics = sample()
    st.caption("Quick demo · Four saved reports with English translations and TF-IDF search. No upload required.")
    semantic = st.checkbox("Use MiniLM semantic search (downloads a model on first use)")
    if semantic:
        try:
            search = semantic_index()
        except Exception as error:
            st.warning(f"MiniLM unavailable. Using TF-IDF instead. {error}")

    uploaded = st.file_uploader("Optional · BBC News Train.csv", type=["csv"], key="bbc_file")
    data_key = "sample"
    analysis_tools = None
    if uploaded is not None:
        try:
            digest = sha256(uploaded.getvalue()).hexdigest()
            if st.session_state.get("trained_key") != digest:
                st.session_state.fitted = training()
                st.session_state.trained_key = digest
            classifier, topics, live_metrics = st.session_state.fitted
            updated = articles.copy()
            updated["category"] = classifier.predict(updated.text_en)
            updated["topic"] = topics.assign(updated.text_en)
            articles, metrics = updated, live_metrics
            data_key = digest
            analysis_tools = (classifier, topics)
        except Exception as error:
            st.warning(f"Upload could not be processed. Showing the saved demo. {error}")
    st.caption("Live BBC holdout · TF-IDF + Naive Bayes, NMF topics" if analysis_tools else
               "Saved BBC evaluation · Logistic regression, 360 held-out articles")
    data_key += type(search.encoder).__name__
    first, second = st.columns(2)
    first.metric("BBC holdout accuracy", f"{metrics['test_accuracy']:.2%}")
    second.metric("BBC holdout macro F1", f"{metrics['test_macro_f1']:.2%}")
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
            export_columns = columns + ["id", "event_id", "text", "language", "category", "topic"]
            st.download_button("Download CSV", results[export_columns].to_csv(index=False),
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
        if analysis_tools is None:
            st.info("Upload BBC News Train.csv above to analyze new articles. Search, comparisons and trends work without it.")
            return
        st.write("Analyze an English or Spanish article, or upload a CSV with an article text column.")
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
                    analyzed = prepare_index(pd.DataFrame([row]), *analysis_tools, *language_tools()).iloc[0]
                    st.write(f"Language: {analyzed.language} · Category: {analyzed.category} · Tone: {analyzed.sentiment}")
                    st.write(search.summarize(analyzed.text_en))
                    if analyzed.entities:
                        st.write("Entities", analyzed.entities)
                except Exception as error:
                    st.info(str(error))
        else:
            st.caption("Use text, article_text, content, or body for your article text. Other columns are optional.")
            st.download_button("Download article CSV template", "title,text\n", "article_batch_template.csv", "text/csv")
            coverage_file = st.file_uploader("Article CSV", type=["csv"], key="batch")
            if st.button("Analyze coverage", disabled=coverage_file is None):
                try:
                    batch = read_article_batch(BytesIO(coverage_file.getvalue()))
                    if len(batch) > 25:
                        st.info("Use up to 25 articles per batch for this demo.")
                    else:
                        analyzed = prepare_index(batch, *analysis_tools, *language_tools())
                        st.dataframe(analyzed[["title", "language", "category", "sentiment", "topic"]], hide_index=True)
                except Exception as error:
                    st.info(str(error))


if __name__ == "__main__":
    main()
