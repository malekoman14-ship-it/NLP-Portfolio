# Module 12 — Conversational AI

**Oman Malek · ITAI 2373 · Natural Language Processing**

A conversational system needs to identify the user’s goal and keep track of details across turns. A news chatbot shows why both skills matter.

## A two-turn NewsBot example

> **User** — Show me technology news from Canada this week.  
> **User** — What about India?

| Detail | First request | Follow-up |
| --- | --- | --- |
| Intent | Find news | Find news |
| Topic | Technology | Technology |
| Country | Canada | India |
| Time range | This week | This week |

**Intent classification** identifies the goal. **Slot filling** records details such as the country and time range. **Dialogue state tracking** lets the bot update the country while keeping the other details.

## Choosing a response

A rule-based bot follows predefined steps. A retrieval-based bot selects existing content. Retrieval-augmented generation (RAG) retrieves relevant articles and uses them as context for a generated answer.

## What I learned

The second question makes sense only because of the first. If the conversation started with “What about India?”, I would have the bot ask which topic the user wants before searching.
