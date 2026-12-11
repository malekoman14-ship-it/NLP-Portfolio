# Team reflective journal

Oman Malek, Tobias Chow, Cris Williams, and Mahdi Mohammadkhani

## What the team built

### From midterm to final

The midterm classified BBC news and extracted linguistic features. NewsBot 2.0 adds topic discovery, semantic search, bilingual coverage comparison, and a conversation that remembers the previous search. One notebook connects the workflow from data upload to results export.

### Oman Malek | Integration, evaluation, and export

Connect the workflow in the integration notebook, present the evaluation results, and demonstrate the CSV and PNG export. Open a source link during the live demo and coordinate the final submission.

### Tobias Chow | Classification and topic modeling

Explain the classifier and its held-out evaluation. Show how LDA and NMF use different text representations and walk through representative topic terms.

### Cris Williams | Semantic search, summaries, and conversation

Demonstrate the Orion splashdown search and ask for a summary of the top two articles. Explain how the conversation retains the ranked results and links each summary to its source.

### Mahdi Mohammadkhani | Translation and coverage comparison

Explain language detection and Spanish-to-English translation. Compare the English and Spanish reports using the shared Artemis II launch event ID, and discuss the limits of comparing tone across publishers.

### A shared technical lesson

The midterm fitted TF-IDF before the split. In the revised classifier, TF-IDF is fitted within training folds and the selected pipeline transforms held-out articles. This keeps held-out vocabulary out of model fitting and gives the reported scores a clearer interpretation.

## Individual reflections

### Oman Malek

Connecting the workflow showed me how much a useful demo depends on the handoff between steps. The splashdown search, follow-up summary, and export use the same result set. Keeping the source URL in the CSV gives a reviewer a direct way to trace a result. I would add a fresh-runtime check that verifies the export contains the same article IDs as the displayed results.

### Tobias Chow

LDA learns topics from word counts, while NMF uses TF-IDF to give more weight to distinguishing terms. The NMF topic with mobile, phone, and broadband was easy to recognize as technology. The Spanish launch record, however, was assigned to the NMF component with sports terms. That example shows why it is worth reading the article alongside its topic terms, especially when applying BBC-trained topics to space news.

### Cris Williams

The launch query ranked both launch reports ahead of the return reports. The separate splashdown query returned both return records, and the follow-up summarized those two articles with their source links. This showed me how context makes a short question useful. I would test paraphrases and unrelated queries with expected article IDs to see when the system should return fewer results.

### Mahdi Mohammadkhani

In the launch pair, NASA's English report emphasizes the crewed test flight and launch from Florida, while the RTVE-derived Spanish text describes reaching Earth orbit and the mission's historical context. Comparing the reports is easier when both share an event ID. Translation can change wording that influences VADER sentiment, so I would review the Spanish text and English translation alongside the linked source before interpreting the score.

## Evidence, limitations, and next steps

### What the evaluation showed

The BBC classifier correctly predicted 349 of 360 held-out articles for 96.94% accuracy and 96.80% macro F1. Technology had the lowest recall at 91.53%, making it a useful category for error review. The bilingual workflow identified two English and two Spanish records. In the demonstration, same-event search returned the relevant pair and the follow-up produced two source-linked summaries.

### What we learned about the data

The bilingual demo uses four source-linked records covering two mission events. The English reports come from NASA and the Spanish reports from RTVE. The launch pair received different sentiment scores, but the example combines changes in language, publisher, and choice of excerpt. We treat the scores as descriptions of the selected text and use the source links to check context.

### What we would improve next

We would collect more reports from multiple publishers in each language for the same events. Before running the system, we would label which articles should answer each query. That would let us measure how often relevant stories appear near the top and check whether search quality changes after translation.

### Verification and attribution

The project's analysis cells were verified locally with the supplied BBC data and the Marian, MiniLM, spaCy, and VADER assets. The results are recorded in the repository's evaluation notes. ChatGPT assisted with the code, tests, and journal drafting. The individual entries reflect the responsibilities assigned in the presentation.
