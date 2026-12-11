# Module 06 — Syntax Parsing and Semantic Analysis

**Oman Malek · ITAI 2373 · Natural Language Processing**

In Module 05, I learned how part-of-speech tagging identifies nouns, verbs, and other word classes. In this module, I explored how words fit together in a sentence and how their relationships help us understand meaning.

## Two ways to parse a sentence

Consider the sentence **“The detective cleverly solved the case.”**

| Method | What it shows | Example |
| --- | --- | --- |
| Dependency parsing | How individual words relate to one another | “Detective” is the subject of “solved,” “case” is its object, and “cleverly” describes how the detective solved it. |
| Constituency parsing | How words form phrases | “The detective” is the noun phrase that serves as the subject. “Cleverly solved the case” is the verb phrase. |

## Semantic roles and context

Semantic role labeling helps answer questions like *Who performed the action?* and *What caused it?* In “The key opened the door,” the key is an instrument. In “The storm opened the door,” the storm is a cause. Both sentences have the same grammatical pattern, but their subjects play different roles in the event.

## What I learned

The sentence “I saw her duck” helped me understand why context matters. The speaker could have seen a bird belonging to someone or watched someone lower her head. Each interpretation gives “duck” a different part of speech and changes the structure of the sentence.

In a question-answering system, dependency parsing can help identify “the detective” as the answer to “Who solved the case?” When a sentence has more than one possible reading, the system may need the surrounding conversation to choose the right one.
