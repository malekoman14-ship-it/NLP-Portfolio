# Bonus web app

The Streamlit frontend reuses the BBC classifier and the existing bilingual indexing, semantic search, and summary code.

## Local demo

Use Python 3.12. From the project folder:

```bash
python -m pip install -r requirements.txt -r requirements-web.txt
python -m spacy download en_core_web_sm
python -m streamlit run app.py
```

Open the local URL shown by Streamlit and upload the approved **BBC News Train.csv**. Training and first-time model downloads can take several minutes. The app uses the included Artemis II sample and automatically downloads the VADER lexicon.

- **Search:** Run “Orion splashdown from this week,” open the summaries of the top two results, and download the CSV. The demo anchors the week to the last stored date.
- **Compare coverage:** Choose the launch or return event to compare NASA and RTVE records.
- **Trends:** Review the sentiment line and topic-count chart by publication date.
- **Analyze articles:** Paste an article or upload a batch using `data/raw/coverage_template.csv`.

To meet the live frontend bonus requirement, deploy the app to a Python 3.12 host with enough memory and internet access for model downloads, make both dependency files and the spaCy model available, and confirm the professor can reach the URL. Leave the BBC CSV out of public commits. Test the upload and the three tabs on the deployed instance before recording the demo.
