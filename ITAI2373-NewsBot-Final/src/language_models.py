"""Embedding search and extractive summaries."""
import re

import numpy as np


class SemanticSearch:
    def __init__(self, articles, encoder=None):
        if encoder is None:
            from sentence_transformers import SentenceTransformer

            encoder = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
        self.encoder = encoder
        self.vectors = encoder.encode(articles.text_en.tolist(), normalize_embeddings=True)

    def rank(self, query, candidates):
        """Rank a filtered dataframe by embedding cosine similarity."""
        results = candidates.copy()
        if results.empty:
            results["similarity"] = []
            return results
        expansions = {"jobs": "employment hiring labor", "tech": "technology computing",
                      "inflation": "consumer prices cost of living"}
        words = set(re.findall(r"\w+", query.lower()))
        related = " ".join(value for word, value in expansions.items() if word in words)
        vector = self.encoder.encode([f"{query} {related}".strip()], normalize_embeddings=True)[0]
        results["similarity"] = self.vectors[results.index.to_numpy()] @ vector
        return results.sort_values("similarity", ascending=False, kind="stable")

    def summarize(self, text, sentence_count=2):
        """Extract sentences close to the article's embedding centroid."""
        sentences = re.split(r"(?<=[.!?])\s+", text.strip())
        sentences = [sentence for sentence in sentences if sentence]
        if len(sentences) <= sentence_count:
            return " ".join(sentences)
        vectors = self.encoder.encode(sentences, normalize_embeddings=True)
        top = np.argsort(vectors @ vectors.mean(axis=0))[-sentence_count:]
        return " ".join(sentences[index] for index in sorted(top))
