# fizbuz

A lightweight, self-contained, CPU-only FizzBuzz game written with the Python
standard library only. No GPU, cloud, or network dependencies.

## Requirements

- Python 3.8+ (standard library only)

## Play

Print the FizzBuzz sequence for a range (defaults: `--start 1 --end 15`):

```bash
python3 -m fizbuz
python3 -m fizbuz --start 1 --end 30
```

Interactive mode — enter integers to get `Fizz`, `Buzz`, `FizzBuzz`, or the
number itself; invalid input is handled gracefully; enter `q` or `quit` to
exit:

```bash
python3 -m fizbuz --interactive
```

Show usage:

```bash
python3 -m fizbuz --help
```

## Test

Run the automated test suite locally (takes well under a second):

```bash
python3 -m unittest discover -s tests -v
```

## Rules

Rules live in the pure function `fizbuz.core.fizzbuzz_value(number)`:

- multiple of 15 -> `FizzBuzz`
- multiple of 3 -> `Fizz`
- multiple of 5 -> `Buzz`
- otherwise -> the number itself

Zero and negative integers follow the same divisibility rules.
