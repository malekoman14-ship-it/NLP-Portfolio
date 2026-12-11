"""Stateful news queries and report export."""
from pathlib import Path
import re

import pandas as pd

from src.multilingual import compare_coverage


class NewsConversation:
    def __init__(self, articles, search, as_of=None):
        self.articles = articles
        self.search = search
        self.as_of = pd.Timestamp.now(tz="UTC") if as_of is None else pd.to_datetime(as_of, utc=True)
        self.last_results = articles.iloc[:0]

    def ask(self, query, event_id=None):
        """Handle supported search, summary, comparison and export intents."""
        text = query.lower().strip()
        if not text:
            return "Enter a news query."
        if text.startswith("export"):
            if self.last_results.empty:
                return "Run a search that returns results before exporting."
            path = Path("newsbot_results.csv")
            columns = ["id", "title", "source", "url", "published_at", "category", "sentiment"]
            self.last_results[columns].to_csv(path, index=False)
            ax = self.last_results.category.value_counts().plot.bar(title="Articles by category")
            ax.figure.tight_layout()
            ax.figure.savefig("newsbot_results.png", dpi=140)
            return "Exported newsbot_results.csv and newsbot_results.png."
        if text.startswith("compare") and event_id:
            return compare_coverage(self.articles, event_id)
        if text.startswith("compare"):
            return "Pass an event_id to compare coverage."
        follow_up = re.fullmatch(r"summarize(?: the top (one|two|three|\d+))?", text)
        if follow_up:
            quantity = follow_up[1] or "one"
            number = {"one": 1, "two": 2, "three": 3}.get(quantity)
            if number is None:
                number = min(max(int(quantity), 1), 10)
            if self.last_results.empty:
                return "Search for articles before requesting a follow-up summary."
            return pd.DataFrame([
                {"title": row.title, "source": row.source, "url": row.url,
                 "summary": self.search.summarize(row.text_en)}
                for row in self.last_results.head(number).itertuples()
            ])

        filters = self.articles
        words = set(re.findall(r"\w+", text))
        moods = words & {"positive", "negative", "neutral"}
        if moods:
            filters = filters.loc[filters.sentiment.isin(moods)]
        aliases = {"tech": "tech", "technology": "tech", "sports": "sport"}
        categories = set(filters.category.unique()) | {"business", "politics", "entertainment", "sport", "tech"}
        matches = {aliases.get(word, word) for word in words} & categories
        if matches:
            filters = filters.loc[filters.category.isin(matches)]
        if "this week" in text:
            monday = self.as_of.normalize() - pd.Timedelta(days=self.as_of.weekday())
            filters = filters.loc[filters.published_at.between(monday, self.as_of)]
        if text.startswith("summarize "):
            ranked = self.search.rank(text.removeprefix("summarize "), filters).head(5)
        else:
            ranked = self.search.rank(text, filters).head(5)
        self.last_results = ranked
        if ranked.empty:
            return "No articles match those filters."
        if text.startswith("summarize ") or "and summarize" in text:
            return self.ask("summarize the top two")
        return ranked[["id", "title", "source", "url", "published_at", "sentiment", "similarity"]]
