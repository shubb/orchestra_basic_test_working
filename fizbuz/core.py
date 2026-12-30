"""Pure FizzBuzz rule logic, separated from input/output."""

import random
from dataclasses import dataclass
from typing import List, Optional, Sequence, Union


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


# ---------------------------------------------------------------------------
# Quiz mode pure logic
# ---------------------------------------------------------------------------

QUIZ_MIN_NUMBER = 1
QUIZ_MAX_NUMBER = 100
_FIZZ_WORDS = {"fizz", "buzz", "fizzbuzz"}


def expected_answer(number: int) -> str:
    """Return the canonical quiz answer string for ``number``."""
    return str(fizzbuzz_value(number))


def parse_answer(text: str) -> Optional[str]:
    """Normalize a quiz answer, or return ``None`` if it is not a valid answer.

    Accepted forms are ``Fizz``, ``Buzz``, ``FizzBuzz`` (case-insensitive) or
    any integer (for example ``7``).
    """
    stripped = text.strip()
    if not stripped:
        return None
    lowered = stripped.casefold()
    if lowered in _FIZZ_WORDS:
        return lowered
    try:
        return str(int(stripped))
    except ValueError:
        return None


def is_correct_answer(number: int, answer: str) -> bool:
    """Return ``True`` if ``answer`` correctly names the FizzBuzz value of ``number``."""
    parsed = parse_answer(answer)
    if parsed is None:
        return False
    return parsed.casefold() == expected_answer(number).casefold()


def generate_quiz_numbers(
    rounds: int,
    seed: Optional[int] = None,
    low: int = QUIZ_MIN_NUMBER,
    high: int = QUIZ_MAX_NUMBER,
) -> List[int]:
    """Return ``rounds`` quiz numbers, optionally deterministic via ``seed``."""
    if rounds < 0:
        raise ValueError("rounds must be non-negative")
    if low > high:
        raise ValueError("low must be less than or equal to high")
    rng = random.Random(seed)
    return [rng.randint(low, high) for _ in range(rounds)]


@dataclass
class QuizState:
    """Pure score/round tracking for a single quiz session."""

    numbers: Sequence[int]
    index: int = 0
    score: int = 0

    @classmethod
    def from_seed(
        cls,
        rounds: int = 10,
        seed: Optional[int] = None,
        low: int = QUIZ_MIN_NUMBER,
        high: int = QUIZ_MAX_NUMBER,
    ) -> "QuizState":
        return cls(numbers=generate_quiz_numbers(rounds, seed=seed, low=low, high=high))

    @property
    def total_rounds(self) -> int:
        return len(self.numbers)

    @property
    def is_finished(self) -> bool:
        return self.index >= self.total_rounds

    @property
    def current_number(self) -> Optional[int]:
        if self.is_finished:
            return None
        return self.numbers[self.index]

    def submit_answer(self, answer: str) -> Optional[bool]:
        """Submit an answer for the current round.

        Returns ``None`` when the input is not a valid answer (the round does
        not advance), otherwise ``True``/``False`` and advances the round.
        """
        if self.is_finished:
            raise ValueError("quiz is already finished")
        number = self.numbers[self.index]
        parsed = parse_answer(answer)
        if parsed is None:
            return None
        correct = parsed.casefold() == expected_answer(number).casefold()
        if correct:
            self.score += 1
        self.index += 1
        return correct

    def summary(self) -> str:
        return f"Final score: {self.score}/{self.total_rounds}"
