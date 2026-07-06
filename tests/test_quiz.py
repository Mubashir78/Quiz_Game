import unittest
from unittest.mock import patch
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import Q_A_Game as quiz


class TestQuizGame(unittest.TestCase):
    def test_question_count_increments(self):
        quiz.question_count = 0
        with patch("builtins.input", return_value="7"):
            with patch("sys.stdout", new_callable=quiz.StringIO):
                quiz.question_maker("test?", "7")
        self.assertEqual(quiz.question_count, 1)

    def test_correct_answer(self):
        quiz.question_count = 0
        with patch("builtins.input", return_value="7"):
            with patch("sys.stdout", new_callable=quiz.StringIO):
                quiz.question_maker("test?", "7")

    def test_wrong_then_correct(self):
        quiz.question_count = 0
        with patch("builtins.input", side_effect=["wrong", "7"]):
            with patch("sys.stdout", new_callable=quiz.StringIO):
                quiz.question_maker("test?", "7")

    def test_no_more_questions(self):
        with patch("sys.stdout", new_callable=quiz.StringIO):
            quiz.no_more_questions()

    def test_main_quit(self):
        with patch("builtins.input", return_value="n"):
            with patch("sys.stdout", new_callable=quiz.StringIO):
                quiz.main()


if __name__ == "__main__":
    unittest.main()
