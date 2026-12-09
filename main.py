"""The Funniest Lazy One-Liner — make.fun entry.

Writes a single original lazy one-liner (under 200 characters) to
/output/entry.txt, where the program/v1 harness reads it for judging.
Pure Python standard library, deterministic: every run writes the
exact same bytes.
"""

import os

LINE = (
    "I outsourced my chores to my future self, but he keeps rescheduling, "
    "so now we take turns doing nothing and call it teamwork."
)

OUTPUT_PATH = os.environ.get("LAZY_ONELINER_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 200, "one-liner must be 1-200 characters"
    assert "\n" not in text, "one-liner must be a single line"
    directory = os.path.dirname(OUTPUT_PATH)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
