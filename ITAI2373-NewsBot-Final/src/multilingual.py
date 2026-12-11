"""English and Spanish language processing."""
import pandas as pd


class LanguageProcessor:
    def __init__(self):
        from langdetect import DetectorFactory
        DetectorFactory.seed = 42
        self.translator = None

    def english(self, text):
        """Detect language and translate Spanish using a local pretrained model."""
        from langdetect import detect
        from langdetect.lang_detect_exception import LangDetectException

        try:
            language = detect(text)
        except LangDetectException as error:
            raise ValueError("Language detection needs more article text.") from error
        if language == "en":
            return language, text
        if language != "es":
            raise ValueError(f"Unsupported detected language: {language}. Expected en or es.")
        if self.translator is None:
            from transformers import MarianMTModel, MarianTokenizer

            model_id = "Helsinki-NLP/opus-mt-es-en"
            self.translator = MarianTokenizer.from_pretrained(model_id), MarianMTModel.from_pretrained(model_id)
        tokenizer, model = self.translator
        token_ids = tokenizer(text, add_special_tokens=False, truncation=False).input_ids
        chunks = [token_ids[i:i + 350] for i in range(0, len(token_ids), 350)]
        translations = []
        for chunk in chunks:
            batch = tokenizer.prepare_for_model(chunk, return_tensors="pt", prepend_batch_axis=True)
            result = model.generate(**batch, max_new_tokens=450)
            translations.append(tokenizer.decode(result[0], skip_special_tokens=True))
        return language, " ".join(translations)


def compare_coverage(articles, event_id):
    """Compare descriptive measures for a single event across source languages."""
    subset = articles.loc[articles.event_id.eq(event_id)]
    if subset.empty:
        return pd.DataFrame()
    return subset.groupby("language", as_index=False).agg(
        articles=("id", "size"),
        mean_sentiment=("sentiment_score", "mean"),
        sources=("source", lambda values: ", ".join(sorted(set(values)))),
    )
