"""Apology-as-status-update excuse, berkahmuse-2.

The work was done early; the delay was spent dressing the
apology up as a technical progress report.
"""

import os

# Buffer spent on phrasing, not on the work itself.
PARTS = [
    "I finished it Tuesday, then spent three days making",
    "the apology sound like a technical update.",
]

LINE = " ".join(PARTS)


def valid(text):
    return (
        1 <= len(text) <= 140
        and "\n" not in text
        and text == text.strip()
        and text.endswith(".")
        and text.count(".") == 1
    )


def main():
    assert valid(LINE), len(LINE)
    folder = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
