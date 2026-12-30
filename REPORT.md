# t-4d78bbd4 — fizbuz implementation report

## Summary
Implemented `fizbuz`, a lightweight CPU-only FizzBuzz game using Python standard
library only. No external dependencies, GPU, container/cloud provisioning, or
RunPod setup were added.

## Files added
- `fizbuz/core.py` — pure rule function `fizzbuzz_value(number)` and sequence helper.
- `fizbuz/cli.py` — CLI with range mode (`--start`/`--end`), interactive mode (`-i`/`--interactive`), `--help`, and graceful invalid-input handling.
- `fizbuz/__main__.py` — enables `python3 -m fizbuz`.
- `fizbuz/__init__.py` — package exports.
- `tests/test_core.py` — unittest tests for multiples of 3, 5, 15, plain numbers, 0, 1, negatives, sequences.
- `tests/test_cli.py` — unittest tests for default/custom ranges, invalid range handling, interactive mode with valid/invalid input, EOF handling, and `--help` subprocess smoke test.
- `README.md` — run/play and test instructions.
- `.gitignore` — ignores Python bytecode.

## Verification (local CPU)
```
$ python3 -m unittest discover -s tests -v
Ran 15 tests in 0.035s
OK

$ python3 -m fizbuz --start 1 --end 15
1 2 Fizz 4 Buzz Fizz 7 8 Fizz Buzz 11 Fizz 13 14 FizzBuzz

$ printf '3\nabc\n15\nq\n' | python3 -m fizbuz --interactive
fizbuz interactive mode. Enter an integer, or 'q' to quit.
> Fizz
> Invalid input: 'abc' is not an integer. Try again.
> FizzBuzz
> Goodbye!
```

All checks completed locally in under a second.
