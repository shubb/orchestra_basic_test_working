import io
import subprocess
import sys
import unittest

from fizbuz.cli import main


class CliTests(unittest.TestCase):
    def run_cli(self, argv, stdin_text=""):
        stdout = io.StringIO()
        stderr = io.StringIO()
        original_stderr = sys.stderr
        sys.stderr = stderr
        try:
            code = main(argv, stdin=io.StringIO(stdin_text), stdout=stdout)
        finally:
            sys.stderr = original_stderr
        return code, stdout.getvalue(), stderr.getvalue()

    def test_range_mode_default(self):
        code, out, _ = self.run_cli([])
        lines = out.splitlines()
        self.assertEqual(code, 0)
        self.assertEqual(len(lines), 15)
        self.assertEqual(
            lines,
            [
                "1",
                "2",
                "Fizz",
                "4",
                "Buzz",
                "Fizz",
                "7",
                "8",
                "Fizz",
                "Buzz",
                "11",
                "Fizz",
                "13",
                "14",
                "FizzBuzz",
            ],
        )

    def test_custom_range(self):
        code, out, _ = self.run_cli(["--start", "3", "--end", "5"])
        self.assertEqual(code, 0)
        self.assertEqual(out.splitlines(), ["Fizz", "4", "Buzz"])

    def test_invalid_range_fails_gracefully(self):
        code, out, err = self.run_cli(["--start", "5", "--end", "1"])
        self.assertEqual(code, 2)
        self.assertEqual(out, "")
        self.assertIn("must be less than or equal", err)

    def test_interactive_mode_valid_and_invalid_input(self):
        code, out, _ = self.run_cli(
            ["--interactive"],
            stdin_text="3\n5\n15\n7\nabc\n\nq\n",
        )
        self.assertEqual(code, 0)
        self.assertIn("Fizz", out)
        self.assertIn("Buzz", out)
        self.assertIn("FizzBuzz", out)
        self.assertIn("7", out)
        self.assertIn("Invalid input", out)
        self.assertIn("Goodbye!", out)

    def test_interactive_eof_exits_cleanly(self):
        code, out, _ = self.run_cli(["--interactive"], stdin_text="")
        self.assertEqual(code, 0)
        self.assertIn("Goodbye!", out)

    def test_help_subprocess_smoke(self):
        result = subprocess.run(
            [sys.executable, "-m", "fizbuz", "--help"],
            capture_output=True,
            text=True,
            check=True,
        )
        self.assertIn("FizzBuzz", result.stdout)
        self.assertIn("--interactive", result.stdout)


if __name__ == "__main__":
    unittest.main()
