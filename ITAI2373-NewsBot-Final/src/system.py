"""Compose the four NewsBot modules into one project workflow."""
import pandas as pd

from src.analysis import article_analysis
from src.conversation import NewsConversation
from src.language_models import SemanticSearch


def prepare_index(coverage, classifier, topics, language_processor, nlp, sentiment):
    """Translate and enrich each dated article while preserving provenance."""
    rows = []
    for article in coverage.to_dict(orient="records"):
        try:
            language, english = language_processor.english(article["text"])
        except ValueError as error:
            raise ValueError(f"Coverage row {article['id']}: {error}") from error
        analysis = article_analysis(english, classifier, nlp, sentiment)
        rows.append({**article, **analysis, "language": language, "text_en": english})
    enriched = pd.DataFrame(rows)
    enriched["topic"] = topics.assign(enriched.text_en)
    return enriched


def trends(articles):
    """Aggregate sentiment and topic coverage by UTC publication day."""
    day = articles.published_at.dt.floor("D")
    sentiment = articles.groupby(day).agg(
        mean_sentiment=("sentiment_score", "mean"), articles=("id", "size")
    )
    topics = articles.loc[articles.topic.ge(0)].groupby([day, "topic"]).size().unstack(fill_value=0)
    return sentiment, topics


def create_conversation(articles, as_of=None):
    """Build a semantic search index and start a user conversation."""
    articles = articles.reset_index(drop=True)
    return NewsConversation(articles, SemanticSearch(articles), as_of)
