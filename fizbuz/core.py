"""Pure FizzBuzz rule logic, separated from input/output."""

from typing import Union


def fizzbuzz_value(number: int) -> Union[str, int]:
    """Return the FizzBuzz result for ``number``.

    Rules (checked in precedence order):
    - multiple of 15 -> "FizzBuzz"
    - multiple of 3 -> "Fizz"
    - multiple of 5 -> "Buzz"
    - anything else -> the number itself

    ``0`` and negative integers follow the same divisibility rules.
    """
    if number % 15 == 0:
        return "FizzBuzz"
    if number % 3 == 0:
        return "Fizz"
    if number % 5 == 0:
        return "Buzz"
    return number


def fizzbuzz_sequence(start: int, end: int):
    """Yield FizzBuzz results for every integer from ``start`` to ``end`` inclusive."""
    if start > end:
        raise ValueError("start must be less than or equal to end")
    for number in range(start, end + 1):
        yield fizzbuzz_value(number)
