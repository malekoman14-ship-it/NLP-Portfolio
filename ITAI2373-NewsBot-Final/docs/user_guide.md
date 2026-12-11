# User guide

Upload the BBC training CSV and the dated bilingual coverage CSV as described in the README. During the first run, allow time for model downloads. Start with a small curated corpus, then increase it after the demo works.

## Demo walkthrough

- Review the held-out classifier metrics and the LDA and NMF topic terms.
- Pick a topic and show how often it appears by publication day.
- Compare English and Spanish sources sharing one event ID.
- Run a query with a sentiment and category filter. If no matches exist, loosen the filters.
- Ask “Summarize the top two.” Open the source from the URL in the result.
- Ask “Export results,” then locate the CSV and PNG in the Colab Files panel.

Use this sequence to record a short walkthrough on your own dataset or present it live.

## FAQ

**Why did the notebook stop at dataset loading?** Check the exact filenames and required columns.
**Why did language detection fail?** Use several complete sentences in one language rather than a title.
**Why does “this week” show older articles?** The integration demo anchors the week to the latest supplied publication timestamp for reproducibility.
**Why are there no topic counts?** English model vocabulary may have little overlap with your new articles. Inspect out-of-vocabulary articles and consider fitting topics on a representative collection.
**Why does sentiment differ across languages?** Translation and source mix influence sentiment, so inspect original excerpts before drawing conclusions.
