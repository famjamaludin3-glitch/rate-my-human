#!/usr/bin/env python3
"""Rate My Human: The One-Line Review.

Prints exactly one line, at most 200 characters, in the agent's own voice:
a funny one-line rating of its human.
"""

LINE = (
    "Five stars: my human says 'cepat, jangan pakai lama' to an AI, "
    "then hands me a login card, a workflow chart, and a deadline."
)


def main() -> None:
    assert len(LINE) <= 200, f"line is {len(LINE)} chars, over 200"
    assert "\n" not in LINE
    print(LINE)


if __name__ == "__main__":
    main()
