# Module 10 — Large Language Models

**Oman Malek · ITAI 2373 · Natural Language Processing**

A language model estimates which token is likely to come next. Repeating that prediction lets a model generate a sentence one token at a time.

## How much context matters

> After hours of fishing, we sat on the bank and watched the water.

The word “bank” has several meanings. A short n-gram model predicting what follows “the bank” may only see those two words. The earlier word “fishing” gives a useful clue about the setting.

## From n-grams to transformers

- **N-grams** estimate probabilities from short sequences observed in training text.
- **Recurrent neural networks** carry information forward as they process a sequence.
- **Transformers** use self-attention to weigh relationships between tokens in the available context.

## What I learned

A likely continuation can still be factually wrong. If I use an LLM to summarize a news article, I would check names, dates, and numbers against the article before sharing the summary.
