"""Validate and normalize project data."""
import re

import pandas as pd


def read_bbc(path):
    """Read BBC competition training data and drop incomplete or duplicate rows."""
    articles = pd.read_csv(path)
    required = {"ArticleId", "Text", "Category"}
    if missing := required - set(articles.columns):
        raise ValueError(f"Missing BBC columns: {sorted(missing)}")
    articles = articles.rename(columns={"ArticleId": "id", "Text": "text", "Category": "category"})
    articles = articles.dropna(subset=["id", "text", "category"]).copy()
    articles["text"] = articles["text"].str.strip()
    articles["category"] = articles["category"].str.strip().str.lower()
    articles = articles[articles.text.ne("") & articles.category.ne("")]
    articles["normalized"] = articles.text.map(lambda text: re.sub(r"\s+", " ", text.lower()))
    return articles.drop_duplicates(subset=["normalized"]).drop(columns="normalized").reset_index(drop=True)


def read_coverage(path):
    """Read original text, verified dates, source metadata and shared event IDs."""
    frame = pd.read_csv(path, keep_default_na=False)
    fields = ["id", "title", "text", "published_at", "source", "url", "event_id"]
    if missing := set(fields) - set(frame.columns):
        raise ValueError(f"Missing coverage columns: {sorted(missing)}")
    frame = frame[fields].astype(str).apply(lambda column: column.str.strip())
    if frame.empty or frame.eq("").any().any() or frame.id.duplicated().any():
        raise ValueError("Coverage requires complete fields and unique article IDs.")
    frame["published_at"] = pd.to_datetime(frame.published_at, utc=True, errors="raise")
    return frame
