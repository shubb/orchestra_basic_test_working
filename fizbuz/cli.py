"""Command-line interface for the fizbuz FizzBuzz game."""

import argparse
import sys
from typing import Optional, Sequence, TextIO

from .core import fizzbuzz_sequence, fizzbuzz_value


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
