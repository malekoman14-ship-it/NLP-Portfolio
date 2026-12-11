# Module 09 — Topic Modelling

**Oman Malek · ITAI 2373 · Natural Language Processing**

In Module 08, I looked at how a classifier assigns articles to predefined categories. Topic modeling helps explore a collection when I don’t yet know which themes appear in it.

## Finding themes in news articles

Suppose a model groups these words together across several stories.

| Frequent words | Possible topic |
| --- | --- |
| goal, coach, match, league | Sports |
| shares, earnings, investors, market | Finance |

An article about investors buying a soccer club could contain both themes.

## Two approaches

- **Latent Dirichlet Allocation (LDA)** represents each document as a mixture of topics. Each topic gives different probabilities to words.
- **Non-negative Matrix Factorization (NMF)** splits a document-term matrix, often built with TF-IDF, into weights connecting documents to topics and topics to words.

## What I learned

The topic names in the table are my interpretation. Before naming a topic, I would read several articles that score highly for it. Words like “market” could describe stock trading or the transfer market for soccer players.
