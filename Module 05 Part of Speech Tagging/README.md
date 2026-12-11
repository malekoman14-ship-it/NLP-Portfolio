# Module 05 — Part-of-Speech Tagging

**Oman Malek · ITAI 2373 · Natural Language Processing**

In Lab 05, I used NLTK and spaCy to identify the grammatical role of each word in a sentence. I compared the tags they assigned to everyday sentences, informal messages, and customer service conversations.

[View the notebook and saved results](./L05_Malek_Oman_ITAI2373-2.ipynb) · [Open in Google Colab](https://colab.research.google.com/github/malekoman14-ship-it/NLP-Portfolio/blob/main/Module%2005%20Part%20of%20Speech%20Tagging/L05_Malek_Oman_ITAI2373-2.ipynb)

## What I explored

- **Tag sets.** I compared detailed Penn Treebank labels with broader Universal labels. In the same sample sentence, I found eight distinct Penn Treebank tags and six Universal tags.
- **Context and ambiguity.** I tested how the taggers handled words such as “lead” and “bank” in different sentences.
- **Customer service.** I extracted adjectives that describe how customers feel, verbs that suggest actions, and nouns that identify the issue. I also looked for signs of urgency.
- **Performance and errors.** I timed the taggers on different text samples and examined how they handled slang, emojis, URLs, and unusual sentence structures.

## What I learned

In “The quick brown fox jumps over the lazy dog,” NLTK labeled “brown” as a noun (`NN`), while spaCy labeled it as an adjective (`ADJ`). Since “brown” describes the fox, spaCy’s label fits this sentence better.

Another example was “I bank with Chase.” NLTK tagged “bank” as a noun even though it describes an action here. Both examples showed me why checking for unknown words alone can miss errors. To measure tagging accuracy, I would compare the predictions with labels reviewed by a person on examples from the intended use case.
