# Module 04 — Introduction to Text Representation

**Oman Malek · ITAI 2373 · Natural Language Processing**

In Lab 04, I converted movie reviews into numerical features and compared how different representations capture word frequency, word order, and meaning.

## Lab files

- [Jupyter notebook](./L04_Oman_Malek_ITAI_2373.ipynb) · [Open in Google Colab](https://colab.research.google.com/github/malekoman14-ship-it/NLP-Portfolio/blob/main/Module%2004%20Introduction%20to%20Text%20Representation/L04_Oman_Malek_ITAI_2373.ipynb)
- [Reflection journal (PDF)](./L04_Journal_Oman_Malek_ITAI_2373.pdf)

## What I explored

I built Bag of Words and TF-IDF representations from scratch and compared them with scikit-learn’s vectorizers. I also used cosine similarity to compare reviews and explored word relationships with an offline embedding model.

| Method | What it captures |
| --- | --- |
| Bag of Words | How often each word appears in a review |
| TF-IDF | Which words help distinguish one review from the rest |
| N-grams | Short sequences of words, such as “great movie” |
| Word embeddings | Relationships between words, such as “movie” and “film” |

## Sentiment classification results

I balanced the positive and negative examples before splitting the demonstration dataset into **140 training reviews and 60 test reviews**. The Bag of Words, TF-IDF, and n-gram classifiers each correctly labeled all 60 test reviews.

The offline dataset repeats similar sentence patterns, which makes the classes easier to separate. I would test the same methods on reviews with sarcasm, mixed opinions, and spelling errors before choosing a model for real customer feedback.

## What I learned

“The dog ate my homework” and “The homework ate my dog” have identical word counts, yet switching the word order changes who did what. This example helped me understand why n-grams can be useful when individual word counts miss important context.
