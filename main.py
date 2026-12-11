"""The Houseplant's Long Memory — make.fun one-line entry.

Writes exactly one line of text to the output path (default
/output/entry.txt, or argv[1] when given). Stdlib only, no network,
deterministic, no trailing newline.
"""

import os
import sys

LINE = "Don't worry about me \u2014 I've learned to drink the condensation off the window, so your visits are purely social now."


def validate(line):
    """Check the line against the kit gate: 1-200 chars, single line,
    not only whitespace, exactly one sentence ending in '.'."""
    if not line or not line.strip():
        raise ValueError("line must not be empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("line must be 1-200 characters, got %d" % len(line))
    if not line.endswith("."):
        raise ValueError("line must end with '.'")
    if sum(line.count(t) for t in ".!?") != 1:
        raise ValueError("line must contain exactly one sentence-terminating character (. ! ?)")
    import unicodedata
    if any(unicodedata.category(ch) == "Cc" for ch in line):
        raise ValueError("line must not contain control characters")
    return True


def main():
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    validate(LINE)
    parent = os.path.dirname(os.path.abspath(output_path))
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    with open(output_path, "rb") as f:
        data = f.read()
    assert data == LINE.encode("utf-8"), "written bytes do not match LINE"
    return 0


if __name__ == "__main__":
    sys.exit(main())
