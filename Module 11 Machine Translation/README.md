# Module 11 — Machine Translation

**Oman Malek · ITAI 2373 · Natural Language Processing**

Machine translation has to preserve meaning when languages use different words and sentence structures. Even a short phrase can have several accurate translations.

## How translation systems work

- **Rule-based systems** use dictionaries and grammar rules.
- **Statistical systems** learn likely translations from collections of paired texts.
- **Neural systems** use an encoder to represent the source text and a decoder to generate the translation. Attention helps the decoder focus on relevant source words.

## Checking meaning across languages

The English sentence “I’m hungry” can be translated into Spanish as “Tengo hambre.” A literal translation back into English gives “I have hunger.” The wording changes, but the meaning stays the same.

BLEU measures overlap between a translation and reference wording using sequences of words. A valid alternative may receive a lower score if it uses different phrasing.

## What I learned

I would pair an automatic score with a bilingual review. A fluent translation can still change a crucial detail, such as whether an event was confirmed or only proposed.
