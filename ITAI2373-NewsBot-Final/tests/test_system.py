"""Offline smoke checks using synthetic inputs and a deterministic test encoder."""
import unittest

import numpy as np
import pandas as pd

from src.analysis import TopicModels, train_classifier
from src.conversation import NewsConversation
from src.language_models import SemanticSearch
from src.multilingual import compare_coverage
from src.system import trends


class TestEncoder:
    def encode(self, texts, normalize_embeddings=True):
        return np.array([[1.0, 0.0] if "software" in text else [0.0, 1.0] for text in texts])


class NewsBotTests(unittest.TestCase):
    def setUp(self):
        self.data = pd.DataFrame({
            "id": ["a", "b"], "title": ["Software update", "Market report"],
            "text_en": ["New software arrived. The update improves access.", "Markets declined."],
            "source": ["Test EN", "Test ES"], "url": ["https://example.org/a", "https://example.org/b"],
            "published_at": pd.to_datetime(["2026-12-07", "2026-12-08"], utc=True),
            "event_id": ["event1", "event1"], "language": ["en", "es"],
            "topic": [0, 1], "sentiment_score": [0.4, -0.4],
            "sentiment": ["positive", "negative"], "category": ["tech", "business"],
        })

    def test_query_and_context(self):
        bot = NewsConversation(self.data, SemanticSearch(self.data, TestEncoder()), "2026-12-09")
        self.assertEqual(bot.ask("positive tech this week").id.tolist(), ["a"])
        self.assertEqual(bot.ask("summarize the top two").source.tolist(), ["Test EN"])
        self.assertEqual(bot.ask("negative tech"), "No articles match those filters.")
        self.assertEqual(bot.ask("summarize"), "Search for articles before requesting a follow-up summary.")

    def test_comparison_and_trends(self):
        self.assertEqual(compare_coverage(self.data, "event1").language.tolist(), ["en", "es"])
        sentiment, topics = trends(self.data)
        self.assertEqual(sentiment.articles.sum(), 2)
        self.assertEqual(topics.to_numpy().sum(), 2)

    def test_classifier_and_topics(self):
        articles = pd.DataFrame([
            {"text": f"{text} example{i}", "category": category}
            for category, text in [
                ("tech", "software computer circuit updates"),
                ("sport", "basketball team tournament playoffs"),
                ("business", "markets equity inflation finance"),
            ]
            for i in range(12)
        ])
        model, metrics, report = train_classifier(articles)
        self.assertEqual(metrics["test_rows"], 9)
        self.assertEqual(len(report.loc[["tech", "sport", "business"]]), 3)
        self.assertEqual(model.predict(["software circuit"]).tolist(), ["tech"])
        topics = TopicModels(3).fit(articles.text)
        self.assertEqual(set(topics.describe().model), {"LDA", "NMF"})
        self.assertEqual(topics.assign(["unseenword"])[0], -1)


if __name__ == "__main__":
    unittest.main()
