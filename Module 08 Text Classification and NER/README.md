# Module 08 — Text Classification and Named Entity Recognition

**Oman Malek · ITAI 2373 · Natural Language Processing**

Module 07 focused on sentiment. This module explores two other questions about a news article. Which category does it belong to? Who or what does it mention?

## One headline, two tasks

> Apple opens a new office in Houston on Monday.

**Text classification** could assign the headline to Technology. A multi-label system could also assign Business.

**Named entity recognition (NER)** identifies specific spans of text. A tool such as spaCy could produce the following labels.

| Text | Entity type |
| --- | --- |
| Apple | Organization |
| Houston | Location (city) |
| Monday | Date |

## Evaluating a classifier

A confusion matrix shows which categories the model mixes up. For Technology, precision measures how often that prediction is correct. Recall measures how many actual Technology articles the model finds. F1 balances the two.

## What I learned

The word “Apple” makes sense as an organization because it opens an office. In a recipe, the same word could refer to fruit. Context matters even when the spelling stays the same.
