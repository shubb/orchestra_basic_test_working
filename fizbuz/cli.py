"""Command-line interface for the fizbuz FizzBuzz game."""

import argparse
import sys
from typing import Optional, Sequence, TextIO

from .core import (
    QuizState,
    expected_answer,
    fizzbuzz_sequence,
    fizzbuzz_value,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="fizbuz",
        description="Lightweight CPU-only FizzBuzz game.",
    )
    parser.add_argument(
        "--start",
        type=int,
        default=1,
        help="First number to print in range mode (default: 1).",
    )
    parser.add_argument(
        "--end",
        type=int,
        default=15,
        help="Last number to print in range mode (default: 15).",
    )
    parser.add_argument(
        "-i",
        "--interactive",
        action="store_true",
        help="Play interactively: enter numbers and get Fizz/Buzz/FizzBuzz/number feedback.",
    )
    parser.add_argument(
        "-q",
        "--quiz",
        action="store_true",
        help="Play quiz mode: answer Fizz/Buzz/FizzBuzz/number prompts and track your score.",
    )
    parser.add_argument(
        "--rounds",
        type=int,
        default=10,
        help="Number of rounds in quiz mode (default: 10).",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="Optional random seed for deterministic quiz questions.",
    )
    return parser


def run_interactive(
    stdin: TextIO = sys.stdin,
    stdout: TextIO = sys.stdout,
) -> int:
    """Run an interactive prompt loop until 'q', 'quit', or end-of-input."""
    print(
        "fizbuz interactive mode. Enter an integer, or 'q' to quit.",
        file=stdout,
    )
    while True:
        print("> ", end="", file=stdout, flush=True)
        line = stdin.readline()
        if line == "":
            print("\nGoodbye!", file=stdout)
            return 0

        text = line.strip()
        if text.lower() in {"q", "quit"}:
            print("Goodbye!", file=stdout)
            return 0
        if not text:
            print("Invalid input: please enter an integer.", file=stdout)
            continue
        try:
            number = int(text)
        except ValueError:
            print(
                f"Invalid input: {text!r} is not an integer. Try again.",
                file=stdout,
            )
            continue
        print(fizzbuzz_value(number), file=stdout)


def run_quiz(
    stdin: TextIO = sys.stdin,
    stdout: TextIO = sys.stdout,
    rounds: int = 10,
    seed: Optional[int] = None,
) -> int:
    """Run a bounded quiz session, tracking score and revealing correct answers."""
    state = QuizState.from_seed(rounds=rounds, seed=seed)
    print(
        f"fizbuz quiz mode. {rounds} round(s). "
        "Answer Fizz, Buzz, FizzBuzz, or the number. Enter 'q' to quit.",
        file=stdout,
    )
    while not state.is_finished:
        number = state.current_number
        assert number is not None
        print(
            f"Round {state.index + 1}/{state.total_rounds}: {number} > ",
            end="",
            file=stdout,
            flush=True,
        )
        line = stdin.readline()
        if line == "":
            print("\nQuiz ended early (end of input).", file=stdout)
            break
        text = line.strip()
        if text.lower() in {"q", "quit"}:
            print("Quiz ended early.", file=stdout)
            break
        result = state.submit_answer(text)
        if result is None:
            print(
                "Invalid input: please enter Fizz, Buzz, FizzBuzz, or the number.",
                file=stdout,
            )
            continue
        if result:
            print("Correct!", file=stdout)
        else:
            print(
                f"Wrong! The correct answer is {expected_answer(number)}.",
                file=stdout,
            )
    print(state.summary(), file=stdout)
    return 0


def main(
    argv: Optional[Sequence[str]] = None,
    stdin: TextIO = sys.stdin,
    stdout: TextIO = sys.stdout,
) -> int:
    """Entry point for the fizbuz CLI."""
    parser = build_parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return int(exc.code) if exc.code is not None else 0

    if args.interactive:
        return run_interactive(stdin=stdin, stdout=stdout)

    if args.quiz:
        if args.rounds < 0:
            print(
                f"Error: --rounds ({args.rounds}) must be non-negative.",
                file=sys.stderr,
            )
            return 2
        return run_quiz(
            stdin=stdin,
            stdout=stdout,
            rounds=args.rounds,
            seed=args.seed,
        )

    if args.start > args.end:
        print(
            f"Error: --start ({args.start}) must be less than or equal to --end ({args.end}).",
            file=sys.stderr,
        )
        return 2

    for value in fizzbuzz_sequence(args.start, args.end):
        print(value, file=stdout)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
