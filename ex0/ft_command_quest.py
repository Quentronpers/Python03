#!/usr/bin/env python3

import sys


def main() -> None:
    """
    Entry point for the Command Quest program.

    Parses command-line arguments and displays them in a user-friendly format.
    Handles the case where no arguments are provided.
    """
    print("=== Command Quest ===")

    if len(sys.argv) == 1:
        print("No arguments provided!")
        print(f"Program name: {sys.argv[0]}")
    else:
        print(f"Program name: {sys.argv[0]}")
        print(f"Arguments received: {len(sys.argv[1:])}")
        for i, arg in enumerate(sys.argv[1:], 1):
            print(f"Argument {i}: {arg}")
    print(f"Total arguments: {len(sys.argv)}")


if __name__ == "__main__":
    main()
