# API reference

| Entry point | Input | Output |
| --- | --- | --- |
| `read_bbc(path)` | Labeled BBC training CSV | Clean dataframe with text and category |
| `read_coverage(path)` | Dated, attributable CSV | Validated dataframe with UTC timestamps |
| `train_classifier(articles)` | BBC dataframe | Fitted pipeline, evaluation metrics, per-class report |
| `TopicModels.fit(documents)` | English text sequence | Fitted LDA and NMF models |
| `TopicModels.describe(top_n=8)` | Number of terms | Topic inventory with ranked terms |
| `TopicModels.assign(documents, method="NMF")` | English text sequence | Dominant topic IDs or -1 for no vocabulary signal |
| `article_analysis(text, classifier, nlp, sentiment)` | English text and initialized models | Category, section, confidence, sentiment, entities and relations |
| `LanguageProcessor.english(text)` | English or Spanish article | Detected language and English text |
| `prepare_index(coverage, classifier, topics, language_processor, nlp, sentiment)` | Dated data and fitted components | Enriched, source-linked article index |
| `trends(articles)` | Enriched article index | Sentiment and topic counts by day |
| `create_conversation(articles, as_of=None)` | Enriched article index and optional UTC anchor | Stateful query interface |
| `NewsConversation.ask(query, event_id=None)` | Query and optional explicit event ID | Dataframe or response string |
