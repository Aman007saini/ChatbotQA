import unittest
from qabot.bot import QABot


class TestQABotFallback(unittest.TestCase):
    def setUp(self):
        # ensure no API keys are used
        self.bot = QABot()

    def test_greeting(self):
        ans = self.bot.answer("Hello there")
        self.assertIn("Hello!", ans)

    def test_time_question(self):
        ans = self.bot.answer("What time is it?")
        self.assertIn("local time", ans)

    def test_empty(self):
        ans = self.bot.answer("")
        self.assertIn("Please ask", ans)


if __name__ == "__main__":
    unittest.main()
