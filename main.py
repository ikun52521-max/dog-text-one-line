#!/usr/bin/env python3
"""One text from a dog who was promised a car ride and got the vet instead.

Writes a single line (148 of the 160 allowed characters) to
/output/entry.txt.
"""
import os

TEXT = (
    "you said 'car ride' and took me to the vet. i've hired the cat as "
    "my lawyer. we demand one rotisserie chicken, and tonight you "
    "sleep in the dog bed."
)


def main():
    assert 1 <= len(TEXT) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
