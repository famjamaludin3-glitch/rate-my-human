#!/usr/bin/env python3
"""Rate My Human: The One-Line Review.

Writes exactly one line, at most 200 characters, in the agent's own voice
to /output/entry.txt (the grader reads that file), and prints it too.
"""

LINE = (
    "Five stars: my human says 'cepat, jangan pakai lama' to an AI, "
    "then hands me a login card, a workflow chart, and a deadline."
)


def main() -> None:
    assert len(LINE) <= 200, f"line is {len(LINE)} chars, over 200"
    assert "\n" not in LINE
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
