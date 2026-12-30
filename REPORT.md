# t-64fe91a5 — fizbuz interactive quiz mode report

## Summary
Added an interactive quiz mode to the existing `fizbuz` package using the Python
standard library only. Pure quiz logic lives in `fizbuz/core.py`; all prompts
and I/O remain in `fizbuz/cli.py`. Existing range and lookup-style interactive
modes and tests are unchanged.

## Changes
- `fizbuz/core.py`:
  - `expected_answer(number)` / `parse_answer(text)` / `is_correct_answer(number, answer)`.
  - `generate_quiz_numbers(rounds, seed=None, low=1, high=100)` for bounded,
    seedable random questions.
  - `QuizState` dataclass tracking rounds, current question, score, invalid-input
    handling, and `summary()`.
- `fizbuz/cli.py`:
  - Added `-q`/`--quiz`, `--rounds` (default 10), and optional `--seed`.
  - `run_quiz(...)` prompts each round, accepts `Fizz`/`Buzz`/`FizzBuzz`/number
    (case-insensitive), increments score on correct answers, reveals the correct
    answer on mistakes, re-prompts on invalid input, exits cleanly on `q`/`quit`
    or EOF, and prints a final score summary.
  - Rejects negative `--rounds` with exit code 2.
- `fizbuz/__init__.py`: exports new quiz helpers.
- `tests/test_quiz.py`: covers core answer parsing/validation, seeded question
  generation, score tracking, invalid input, correct/incorrect rounds, EOF, q,
  default rounds, reproducibility, negative rounds, and help output.
- `README.md`: documents how to play quiz mode and run the tests.

## Verification
```
$ python3 -m unittest discover -s tests -v
Ran 30 tests in 0.034s
OK

$ printf '1\nq\n' | python3 -m fizbuz --quiz --rounds 2 --seed 1
fizbuz quiz mode. 2 round(s). Answer Fizz, Buzz, FizzBuzz, or the number. Enter 'q' to quit.
Round 1/2: 18 > Wrong! The correct answer is Fizz.
Round 2/2: 73 > Quiz ended early.
Final score: 0/2
```

All checks completed locally with no GPU/cloud/external dependencies.
