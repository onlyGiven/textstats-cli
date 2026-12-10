#!/usr/bin/env python3
"""Count lines, words, and characters in a file or stdin.

A simple dependency-free CLI built with GitHub Copilot assistance
for MLH Global Hack Week: Open Source Week.
"""

import argparse
import sys


def count_text(text):
    lines = text.count("\n") + (1 if text and not text.endswith("\n") else 0)
    words = len(text.split())
    characters = len(text)
    return lines, words, characters


def main():
    parser = argparse.ArgumentParser(description="Count lines, words, and characters.")
    parser.add_argument("file", nargs="?", help="Path to a text file (reads stdin if omitted)")
    args = parser.parse_args()

    if args.file:
        with open(args.file, "r", encoding="utf-8") as handle:
            text = handle.read()
    else:
        text = sys.stdin.read()

    lines, words, characters = count_text(text)
    print(f"Lines: {lines}")
    print(f"Words: {words}")
    print(f"Characters: {characters}")


if __name__ == "__main__":
    main()
