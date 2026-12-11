# Bonus web app

The Streamlit frontend reuses the BBC classifier and the existing bilingual indexing, semantic search, and summary code.

## Local demo

Use Python 3.12. From the project folder:

```bash
python -m pip install -r requirements.txt -r requirements-web.txt
python -m spacy download en_core_web_sm
python -m streamlit run app.py
```

## Live demo

Open [NewsBot](https://omanmalek-newsbot-2.streamlit.app/) and click Search. The four Artemis II excerpts are available immediately. The displayed baseline metrics, topics, categories and sentiment come from saved evaluation reports. The two Spanish excerpts have prepared English translations. Search and summarization use TF-IDF by default. Enable MiniLM for neural semantic search.

Uploading BBC News Train.csv is optional. It trains a separate fast Naive Bayes classifier and NMF topic model for this session. The live scores replace the saved metrics. The original tuned logistic regression and LDA experiments remain in the notebooks. Analyzing new articles loads spaCy and VADER on demand. Spanish input also loads Marian translation weights. Initial downloads may take time.

- **Search:** Run “Orion splashdown from this week,” open the summaries of the top two results, and download the CSV. The demo anchors the week to the last stored date.
- **Compare coverage:** Choose the launch or return event to compare NASA and RTVE records.
- **Trends:** Review the sentiment line and topic-count chart by publication date.
- **Analyze articles:** Paste an article or upload a batch using `data/raw/coverage_template.csv`.

