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


def read_article_batch(path):
    """Read article text and optional metadata for the web analysis tab."""
    frame = pd.read_csv(path, dtype=str, keep_default_na=False)
    frame.columns = [re.sub(r"[\s-]+", "_", name.strip().casefold()) for name in frame.columns]
    if frame.columns.duplicated().any():
        raise ValueError("Use unique column names in your CSV.")
    for column in ("text", "article_text", "articletext", "content", "body", "article"):
        if column in frame and frame[column].str.strip().ne("").any():
            frame["text"] = frame[column].str.strip()
            break
    else:
        raise ValueError("Add an article text column named text, article_text, content, or body. A results export contains no article bodies.")
    if frame["text"].eq("").any():
        raise ValueError("Every row needs article text. Remove blank rows or fill in the missing text.")

    row_ids = pd.Series([f"article-{i}" for i in range(1, len(frame) + 1)], index=frame.index)
    for field, default in {
        "id": row_ids, "title": row_ids.str.replace("article-", "Article ", regex=False),
        "source": "Uploaded CSV", "url": "", "event_id": row_ids, "published_at": "",
    }.items():
        if field in frame:
            frame[field] = frame[field].str.strip().replace("", pd.NA).fillna(default)
        else:
            frame[field] = default

    frame["published_at"] = pd.to_datetime(frame["published_at"], utc=True, format="mixed", errors="coerce")
    return frame[["id", "title", "text", "published_at", "source", "url", "event_id"]]
