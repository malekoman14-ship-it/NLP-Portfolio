import unittest
from src.quick_demo import load_sample
from src.conversation import NewsConversation
from src.system import trends
from src.multilingual import compare_coverage


class DemoTests(unittest.TestCase):
    def test_demo_without_downloads(self):
        data, search, metrics = load_sample()
        self.assertEqual(len(data), 4)
        self.assertEqual(metrics["test_rows"], 360)
        bot = NewsConversation(data, search, data.published_at.max())
        self.assertEqual(set(bot.ask("Orion splashdown from this week").id), {"return-en", "return-es"})
        self.assertEqual(len(bot.ask("summarize the top two")), 2)
        self.assertEqual(len(compare_coverage(data, "artemis-launch")), 2)
        self.assertEqual(len(trends(data)[0]), 2)
