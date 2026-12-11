"""Leakage-aware classification, topic models, and linguistic analysis."""
import numpy as np
import pandas as pd
from sklearn.decomposition import LatentDirichletAllocation, NMF
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, f1_score
from sklearn.model_selection import GridSearchCV, train_test_split
from sklearn.pipeline import make_pipeline


def train_classifier(articles):
    """Tune on training folds and evaluate the chosen pipeline on held-out articles."""
    train, test = train_test_split(
        articles, test_size=0.25, random_state=42, stratify=articles.category
    )
    pipeline = make_pipeline(
        TfidfVectorizer(stop_words="english", ngram_range=(1, 2), sublinear_tf=True),
        LogisticRegression(max_iter=1000, class_weight="balanced"),
    )
    search = GridSearchCV(pipeline, {"logisticregression__C": [0.5, 2, 8]}, cv=3, scoring="f1_macro")
    search.fit(train.text, train.category)
    prediction = search.predict(test.text)
    metrics = {
        "train_rows": len(train), "test_rows": len(test), "cv_macro_f1": search.best_score_,
        "test_accuracy": accuracy_score(test.category, prediction),
        "test_macro_f1": f1_score(test.category, prediction, average="macro"),
    }
    report = pd.DataFrame(classification_report(
        test.category, prediction, output_dict=True, zero_division=0
    )).T
    return search.best_estimator_, metrics, report


class TopicModels:
    """Fit LDA on counts and NMF on TF-IDF with a shared topic count."""

    def __init__(self, n_topics=5):
        self.n_topics = n_topics
        self.models = {
            "LDA": (CountVectorizer(stop_words="english", max_features=6000),
                    LatentDirichletAllocation(n_components=n_topics, random_state=42)),
            "NMF": (TfidfVectorizer(stop_words="english", max_features=6000),
                    NMF(n_components=n_topics, init="nndsvda", max_iter=500, random_state=42)),
        }

    def fit(self, documents):
        for vectorizer, model in self.models.values():
            model.fit(vectorizer.fit_transform(documents))
        return self

    def describe(self, top_n=8):
        rows = []
        for name, (vectorizer, model) in self.models.items():
            terms = vectorizer.get_feature_names_out()
            for index, weights in enumerate(model.components_):
                words = terms[np.argsort(weights)[-top_n:][::-1]]
                rows.append({"model": name, "topic": index, "terms": ", ".join(words)})
        return pd.DataFrame(rows)

    def assign(self, documents, method="NMF"):
        """Group documents by their largest topic weight. Use -1 for zero signal."""
        vectorizer, model = self.models[method]
        matrix = vectorizer.transform(documents)
        weights = model.transform(matrix)
        return np.where((matrix.getnnz(axis=1) > 0) & (weights.sum(axis=1) > 0),
                        weights.argmax(axis=1), -1)


def article_analysis(text, classifier, nlp, sentiment):
    """Analyze English article text with the same classifier pipeline used to train."""
    if not text.strip():
        raise ValueError("Article text is empty.")
    probabilities = classifier.predict_proba([text])[0]
    best = int(probabilities.argmax())
    sentences = nlp(text[:30000])
    relations = []
    for sentence in sentences.sents:
        for verb in sentence:
            if verb.pos_ != "VERB":
                continue
            subjects = [child.text for child in verb.children if child.dep_ == "nsubj"]
            objects = [child.text for child in verb.children if child.dep_ in {"dobj", "obj"}]
            relations.extend((subject, verb.lemma_, obj) for subject in subjects for obj in objects)
    entity_pairs = sorted({
        tuple(sorted((left, right)))
        for sentence in sentences.sents
        for index, left in enumerate(sorted({entity.text for entity in sentence.ents}))
        for right in sorted({entity.text for entity in sentence.ents})[index + 1:]
    })
    score = sentiment.polarity_scores(text)["compound"]
    category = str(classifier.classes_[best])
    return {
        "category": category,
        "section": "culture and sports" if category in {"entertainment", "sport"} else "current affairs",
        "confidence": float(probabilities[best]),
        "sentiment_score": score,
        "sentiment": "positive" if score >= 0.05 else "negative" if score <= -0.05 else "neutral",
        "entities": [(entity.text, entity.label_) for entity in sentences.ents],
        "relations": relations,
        "entity_pairs": entity_pairs,
    }
