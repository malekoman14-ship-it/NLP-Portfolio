"""Small, offline demo with saved report values and live TF-IDF retrieval."""
import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

from src.data_processing import read_coverage
from src.language_models import SemanticSearch

ROOT = Path(__file__).resolve().parents[1]
# English renderings of the two bundled Spanish excerpts only.
TRANSLATIONS = {
    "launch-es": "Artemis II launched from Florida to take a crew toward the Moon. Orion reached Earth orbit a few minutes after launch. The flight marks the return of astronauts to the vicinity of the Moon after more than half a century.",
    "return-es": "Orion returned to Earth with a splashdown in the Pacific Ocean. Artemis II ended after the crew traveled around the far side of the Moon. American astronauts Reid Wiseman, Christina Koch and Victor Glover flew with Canadian Jeremy Hansen.",
}


class DemoEncoder:
    def __init__(self, articles):
        self.vectorizer = TfidfVectorizer(stop_words="english").fit(articles.text_en)

    def encode(self, texts, normalize_embeddings=True):
        return self.vectorizer.transform(texts).toarray(order="C")


def load_sample():
    raw = read_coverage(ROOT / "data/raw/coverage.csv")
    report = pd.read_csv(ROOT / "reports/coverage_analysis.csv")
    fields = ["id", "language", "category", "confidence", "sentiment_score", "topic"]
    articles = raw.merge(report[fields], on="id", validate="one_to_one")
    articles["text_en"] = articles.id.map(TRANSLATIONS).fillna(articles.text)
    scores = articles.sentiment_score
    articles["sentiment"] = np.select([scores >= .05, scores <= -.05],
                                       ["positive", "negative"], default="neutral")
    metrics = json.loads((ROOT / "reports/classifier_metrics.json").read_text())
    return articles, SemanticSearch(articles, DemoEncoder(articles)), metrics


def fit_upload(data):
    """Fast single fit for the web UI. Full tuning remains in the research pipeline."""
    from sklearn.model_selection import train_test_split
    from sklearn.metrics import accuracy_score, f1_score
    from sklearn.naive_bayes import MultinomialNB
    from sklearn.pipeline import make_pipeline
    from sklearn.decomposition import NMF
    from threadpoolctl import threadpool_limits
    from src.analysis import TopicModels

    if data.category.nunique() < 2 or data.category.value_counts().min() < 4:
        raise ValueError("Use at least two categories and four unique articles per category.")
    train, test = train_test_split(data, test_size=.25, random_state=42, stratify=data.category)
    classifier = make_pipeline(TfidfVectorizer(stop_words="english", max_features=20000,
                                               sublinear_tf=True), MultinomialNB(alpha=.1))
    with threadpool_limits(limits=1):
        classifier.fit(train.text, train.category)
        predictions = classifier.predict(test.text)
        topics = TopicModels()
        topics.models = {"NMF": (TfidfVectorizer(stop_words="english", max_features=3000),
                                 NMF(n_components=5, init="random", solver="mu",
                                     random_state=42, max_iter=150, tol=.001))}
        topics.fit(data.text)
    return classifier, topics, dict(test_accuracy=accuracy_score(test.category, predictions),
                                    test_macro_f1=f1_score(test.category, predictions, average="macro"))
