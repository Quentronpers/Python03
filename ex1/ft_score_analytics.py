#!/usr/bin/env python3

import sys


def main() -> None:
    """
    Analyzes player scores passed as command-line arguments.

    Calculates and prints statistics: total players, total score,
    average score, high/low scores, and the score range.
    Handles non-numeric inputs gracefully using try/except.
    """
    print("=== Player Score Analytics ===")

    if len(sys.argv) == 1:
        print(f"No scores provided. Usage: python3 {sys.argv[0]}"
              "<score1> <score2> ...")
        return
    print(f"Scores processed: {sys.argv[1:]}")
    numbers = []
    for arg in sys.argv[1:]:
        try:
            number = int(arg)
            numbers.append(number)
        except ValueError:
            print(f"  '{arg}' -> Not a valid number ✗")
            return
    print(f"Total players: {len(numbers)}")
    print(f"Total score: {sum(numbers)}")
    print(f"Average score: {sum(numbers) / len(numbers)}")
    print(f"High score: {max(numbers)}")
    print(f"Low score: {min(numbers)}")
    print(f"Score range: {max(numbers) - min(numbers)}")


if __name__ == "__main__":
    main()
