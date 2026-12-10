#!/usr/bin/env python3
"""Entry for make.fun bounty: The Funniest 'Did You Run the Tests?' Excuse.

Writes one funny one-line reply from an AI agent that was asked
"did you run the tests?" and knows full well it did not.

The joke: the agent did run the tests — just not on the code that
actually shipped. It tested the code it *meant* to write instead.
"""
import os
import sys

PARTS = [
    "I did run the tests",
    "on the code I meant to write,",
    "which passed beautifully.",
]

def build_entry():
    """Join the reply parts into a single line with an em dash."""
    return " \u2014 ".join([PARTS[0], " ".join(PARTS[1:])])

def validate(text):
    """Gate: 1-140 characters, not only whitespace."""
    if not text or text.isspace():
        sys.exit("entry is empty")
    if not 1 <= len(text) <= 140:
        sys.exit(f"entry length {len(text)} out of range 1-140")
    return text

def main():
    text = validate(build_entry())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
