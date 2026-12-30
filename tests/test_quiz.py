import io
import unittest
from unittest.mock import patch

from fizbuz.cli import main
from fizbuz.core import (
    QuizState,
    expected_answer,
    generate_quiz_numbers,
    is_correct_answer,
    parse_answer,
)


class QuizCoreTests(unittest.TestCase):
    def test_expected_answer(self):
        self.assertEqual(expected_answer(3), "Fizz")
        self.assertEqual(expected_answer(5), "Buzz")
        self.assertEqual(expected_answer(15), "FizzBuzz")
        self.assertEqual(expected_answer(7), "7")

    def test_parse_answer_accepts_valid_forms(self):
        self.assertEqual(parse_answer(" fizz "), "fizz")
        self.assertEqual(parse_answer("BUZZ"), "buzz")
        self.assertEqual(parse_answer("FizzBuzz"), "fizzbuzz")
        self.assertEqual(parse_answer(" 07 "), "7")
        self.assertIsNone(parse_answer(""))
        self.assertIsNone(parse_answer("abc"))
        self.assertIsNone(parse_answer("1.5"))

    def test_is_correct_answer_case_insensitive(self):
        self.assertTrue(is_correct_answer(9, "fizz"))
        self.assertTrue(is_correct_answer(10, "BUZZ"))
        self.assertTrue(is_correct_answer(30, "FizzBuzz"))
        self.assertTrue(is_correct_answer(7, "7"))
        self.assertFalse(is_correct_answer(7, "Fizz"))
        self.assertFalse(is_correct_answer(7, "not-a-number"))

    def test_generate_quiz_numbers_seed_is_deterministic(self):
        first = generate_quiz_numbers(10, seed=42)
        second = generate_quiz_numbers(10, seed=42)
        different = generate_quiz_numbers(10, seed=43)
        self.assertEqual(first, second)
        self.assertNotEqual(first, different)
        self.assertEqual(len(first), 10)
        self.assertTrue(all(1 <= n <= 100 for n in first))

    def test_generate_quiz_numbers_rejects_negative_rounds(self):
        with self.assertRaises(ValueError):
            generate_quiz_numbers(-1)

    def test_quiz_state_tracks_score_and_invalid_input(self):
        state = QuizState([3, 5, 15])
        self.assertEqual(state.current_number, 3)
        self.assertIsNone(state.submit_answer("bogus"))
        self.assertEqual(state.index, 0)  # invalid input does not advance
        self.assertTrue(state.submit_answer("fizz"))
        self.assertEqual(state.score, 1)
        self.assertFalse(state.submit_answer("fizz"))
        self.assertEqual(state.score, 1)
        self.assertTrue(state.submit_answer("fizzbuzz"))
        self.assertTrue(state.is_finished)
        self.assertEqual(state.summary(), "Final score: 2/3")

    def test_submit_answer_after_finish_raises(self):
        state = QuizState([3])
        state.submit_answer("Fizz")
        with self.assertRaises(ValueError):
            state.submit_answer("Fizz")


class QuizCliTests(unittest.TestCase):
    def run_cli(self, argv, stdin_text=""):
        stdout = io.StringIO()
        stderr = io.StringIO()
        with patch("sys.stderr", stderr):
            code = main(argv, stdin=io.StringIO(stdin_text), stdout=stdout)
        return code, stdout.getvalue(), stderr.getvalue()

    def test_quiz_correct_and_incorrect_answers(self):
        code, out, _ = self.run_cli(
            ["--quiz", "--rounds", "3", "--seed", "1"],
            stdin_text="fizz\n5\n15\n",
        )
        # Verify scoring using the same seeded questions deterministically.
        state = QuizState.from_seed(rounds=3, seed=1)
        nums = list(state.numbers)
        self.assertEqual(code, 0)
        self.assertIn("Correct!", out)
        self.assertIn("Wrong!", out)
        self.assertIn("The correct answer is", out)
        self.assertIn(f"Final score:", out)
        # Compute expected score for the answers given.
        answers = ["fizz", "5", "15"]
        expected_score = sum(
            is_correct_answer(n, a) for n, a in zip(nums, answers)
        )
        self.assertIn(f"Final score: {expected_score}/3", out)

    def test_quiz_invalid_input_is_rejected_then_q_exits(self):
        code, out, _ = self.run_cli(
            ["-q", "--rounds", "1", "--seed", "7"],
            stdin_text="nonsense\n\nq\n",
        )
        self.assertEqual(code, 0)
        self.assertEqual(out.count("Invalid input"), 2)
        self.assertIn("Final score: 0/1", out)

    def test_quiz_eof_exits_cleanly(self):
        code, out, _ = self.run_cli(
            ["--quiz", "--rounds", "5", "--seed", "2"],
            stdin_text="",
        )
        self.assertEqual(code, 0)
        self.assertIn("Quiz ended early", out)
        self.assertIn("Final score: 0/5", out)

    def test_quiz_q_exits_cleanly(self):
        code, out, _ = self.run_cli(
            ["--quiz", "--rounds", "5", "--seed", "2"],
            stdin_text="q\n",
        )
        self.assertEqual(code, 0)
        self.assertIn("Quiz ended early", out)
        self.assertIn("Final score: 0/5", out)

    def test_quiz_seed_is_reproducible(self):
        _, out1, _ = self.run_cli(
            ["--quiz", "--rounds", "3", "--seed", "123"],
            stdin_text="q\n",
        )
        _, out2, _ = self.run_cli(
            ["--quiz", "--rounds", "3", "--seed", "123"],
            stdin_text="q\n",
        )
        self.assertEqual(out1, out2)
        numbers = generate_quiz_numbers(3, seed=123)
        self.assertIn(f"Round 1/3: {numbers[0]}", out1)

    def test_quiz_default_rounds_is_ten(self):
        code, out, _ = self.run_cli(["--quiz", "--seed", "1"], stdin_text="q\n")
        self.assertEqual(code, 0)
        self.assertIn("10 round(s)", out)
        self.assertIn("Final score: 0/10", out)

    def test_quiz_negative_rounds_fails_gracefully(self):
        code, out, err = self.run_cli(
            ["--quiz", "--rounds", "-1"],
            stdin_text="",
        )
        self.assertEqual(code, 2)
        self.assertEqual(out, "")
        self.assertIn("must be non-negative", err)

    def test_quiz_help_lists_options(self):
        parser = __import__("fizbuz.cli", fromlist=["build_parser"]).build_parser()
        help_text = parser.format_help()
        self.assertIn("--quiz", help_text)
        self.assertIn("--rounds", help_text)
        self.assertIn("--seed", help_text)


if __name__ == "__main__":
    unittest.main()
