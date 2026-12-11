# Evaluation results

## Labeled BBC data

- 1,490 uploaded articles and 1,440 after normalization and deduplication.
- 1,080 train and 360 stratified holdout articles.
- Accuracy 96.94%, macro F1 96.80%, and training-fold mean macro F1 97.03%.
- Tech had the lowest held-out recall at 91.53% (54/59).
- The separate competition test CSV has 735 rows without labels. The optional predictions use the example submission schema.

## Bilingual demonstration

The full analysis cells ran locally under Python 3.12 with the real OPUS-MT, MiniLM, spaCy, and VADER assets. The data-upload and installation cells are specific to Colab and were handled separately during local verification.

- Language detection returned two English and two Spanish records. The Spanish texts were translated for analysis.
- The launch query ranked both launch records ahead of the return records.
- The splashdown query, filtered to the demo week, returned both return records. The follow-up produced two source-linked summaries and the export wrote a CSV and PNG.
- The saved HTML trend charts use Plotly via CDN and require a connection to display.
- The small sample is demonstration evidence. It cannot establish overall retrieval or multilingual accuracy.

Run fresh in Colab before the presentation and have a bilingual reader spot-check the translated passages. See the technical PDF for methodology and limitations.
