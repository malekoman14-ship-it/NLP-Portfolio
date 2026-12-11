# Module 02 — Text Processing and Cleaning

**Oman Malek · ITAI 2373 · Natural Language Processing**

In Lab 02, I used Python, NLTK, and spaCy in Google Colab to explore how preprocessing changes the meaning of text. I compared how different cleaning choices affected simple sentences, social media posts, and product reviews.

## Lab files

- [Lab 02 notebook — Colab PDF](./L02_Oman_Malek_ITAI_2373.ipynb%20-%20Colab.pdf) includes the code, saved outputs, and comparisons between preprocessing methods.
- [Reflection journal](./L02_Journal_Oman_Malek_ITAI_2373.pdf) explains how I would choose which words and symbols to keep for different NLP tasks.

## What I compared

| Technique | What I examined |
| --- | --- |
| Tokenization | How NLTK and spaCy split contractions and handle punctuation, hashtags, and emojis |
| Stop-word removal | How filtering changes vocabulary size and can remove words that express negation |
| Stemming and lemmatization | How quickly reducing words to stems compares with finding their dictionary forms |
| Preprocessing pipelines | How different cleaning settings affect each type of text |

## What I learned

In the lab’s stop-word example, the NLTK pipeline reduced the vocabulary by **28.6%** and the spaCy pipeline reduced it by **50%**. The spaCy pipeline also removed punctuation, so the filtering rules help explain the difference.

For a customer review, I would keep negations. Removing “not” from “I would not recommend this product” reverses the recommendation. For social media posts, I would also check whether emojis convey emotion or hashtags identify the topic before removing them.
