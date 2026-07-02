import unittest

from bot import get_prediction


class PredictionTests(unittest.TestCase):
    def test_prediction_is_from_known_choices(self):
        expected = [
            "Звезды говорят — определенно ДА! (Но это не точно)",
            "Звезды говорят — скорее ДА!",
            "Звезды говорят — скорее НЕТ!",
            "Звезды говорят — определенно НЕТ! (Но это не точно)",
        ]

        for _ in range(20):
            self.assertIn(get_prediction(), expected)


if __name__ == "__main__":
    unittest.main()
