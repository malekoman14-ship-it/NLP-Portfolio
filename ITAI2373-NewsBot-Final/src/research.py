"""Evaluate how many labeled examples a news classifier needs."""
import pandas as pd
from sklearn.base import clone
from sklearn.metrics import accuracy_score, f1_score
from sklearn.model_selection import train_test_split


def few_shot_study(classifier, articles, examples=(2, 5, 10, 25), seeds=(11, 22, 33, 44, 55)):
    """Fit fresh pipelines on balanced low-label subsets; score a fixed holdout."""
    train, holdout = train_test_split(
        articles, test_size=0.25, random_state=42, stratify=articles.category
    )
    rows = []
    for count in examples:
        for seed in seeds:
            samples = pd.concat([
                group.sample(n=count, random_state=seed)
                for _, group in train.groupby("category", sort=True)
            ])
            # Predeclare C=2 for all budgets and refit TF-IDF only on sampled texts.
            model = clone(classifier).set_params(logisticregression__C=2)
            model.fit(samples.text, samples.category)
            prediction = model.predict(holdout.text)
            rows.append({
                "examples_per_category": count,
                "seed": seed,
                "labeled_articles": len(samples),
                "accuracy": accuracy_score(holdout.category, prediction),
                "macro_f1": f1_score(holdout.category, prediction, average="macro"),
            })
    return pd.DataFrame(rows)


def summarize_few_shot(results):
    """Summarize accuracy and macro F1 across sample draws."""
    return results.groupby(["examples_per_category", "labeled_articles"], as_index=False).agg(
        mean_accuracy=("accuracy", "mean"),
        mean_macro_f1=("macro_f1", "mean"),
        macro_f1_sd=("macro_f1", "std"),
    )
