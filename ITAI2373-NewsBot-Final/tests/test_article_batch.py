from io import StringIO
import unittest

from src.data_processing import read_article_batch, read_coverage


class ArticleBatchTests(unittest.TestCase):
    def test_upload_with_alternate_header_and_missing_metadata(self):
        batch = read_article_batch(StringIO("Title, Content\nLaunch,The mission launched.\n"))
        self.assertEqual(batch.loc[0, "text"], "The mission launched.")
        self.assertEqual(batch.loc[0, "event_id"], "article-1")

    def test_rejects_metadata_only_export(self):
        with self.assertRaisesRegex(ValueError, "article text column"):
            read_article_batch(StringIO("title,source,url\nLaunch,NASA,https://www.nasa.gov\n"))

    def test_existing_dated_sample_remains_valid(self):
        self.assertEqual(len(read_coverage("data/raw/coverage.csv")), 4)
        self.assertEqual(len(read_article_batch("data/raw/coverage.csv")), 4)
