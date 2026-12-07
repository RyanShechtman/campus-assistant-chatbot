"""Portfolio smoke tests for the original chatbot implementation."""
import subprocess
import sys
import unittest
from pathlib import Path

from campus_chatbot import intent_detector


class IntentTests(unittest.TestCase):
    def test_known_intents(self):
        examples = {
            "hello": "greeting",
            "bye": "goodbye",
            "help": "help",
            "where is the library": "information_request",
            "thank you": "gratitude",
        }
        for phrase, expected in examples.items():
            with self.subTest(phrase=phrase):
                self.assertEqual(intent_detector(phrase), expected)

    def test_unknown_intent(self):
        self.assertEqual(intent_detector("zzzzzz"), "unknown")
        self.assertEqual(intent_detector(""), "unknown")

    def test_cli_conversation(self):
        script = Path(__file__).with_name("campus_chatbot.py")
        result = subprocess.run(
            [sys.executable, str(script)],
            input="hello\nwhere is the library\nwhere is the cafeteria\nbye\n",
            text=True, capture_output=True, check=True, timeout=30,
        )
        self.assertIn("Hello, how can I help you today?", result.stdout)
        self.assertIn("The library is accessible", result.stdout)
        self.assertIn("I'm sorry, I don't know that one.", result.stdout)
        self.assertIn("Goodbye!", result.stdout)


if __name__ == "__main__":
    unittest.main()
