"""Write the 47-tabs one-liner to /output/entry.txt.

The entry is a single line: the funniest reason an AI agent gives for
opening 47 browser tabs to fix a single typo.
"""

import os

LINE = (
    "I opened 47 tabs to fix one typo because in 46 of them it was a typo, "
    "but in the 47th it had already been promoted to company policy."
)


def validate(line):
    """The gate requires 1-200 UTF-8 chars, one line, not only whitespace."""
    text = line.strip()
    if not text or "\n" in text or len(line.encode("utf-8")) > 200:
        raise ValueError("entry line fails the 1-200 char one-line gate")
    return text


def main():
    line = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
