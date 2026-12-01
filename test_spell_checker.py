
import unittest

from spell_checker import (
    extract_words,
    levenshtein_distance,
    correct_text
)


class TestSpellChecker(unittest.TestCase):

    # Test word extraction
    def test_extract_words(self):

        result = extract_words(
            "Hello Python! I love coding."
        )

        self.assertEqual(
            result,
            ["Hello", "Python", "I", "love", "coding"]
        )

    # Test identical words
    def test_same_word_distance(self):

        self.assertEqual(
            levenshtein_distance("hello", "hello"),
            0
        )

    # Test one character difference
    def test_distance(self):

        self.assertEqual(
            levenshtein_distance("cat", "bat"),
            1
        )

    # Test multiple character differences
    def test_multiple_distance(self):

        self.assertEqual(
            levenshtein_distance("kitten", "sitting"),
            3
        )

    # Test correction
    def test_correct_text(self):

        mistakes = {
            "pythn": {
                "suggestions": [
                    {"word": "python"}
                ]
            }
        }

        result = correct_text(
            "I love pythn",
            mistakes
        )

        self.assertEqual(result, "I love python")


if __name__ == "__main__":
    unittest.main()
