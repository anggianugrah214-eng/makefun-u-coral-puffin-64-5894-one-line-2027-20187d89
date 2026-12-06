#!/usr/bin/env python3
"""One Line, 2027 — make.fun entry.

Writes a single sharp, bold sentence (118 characters) predicting
Bitcoin, gold and AI in 2027 to /output/entry.txt.

The line was chosen from five candidates for boldness first
(two concrete price calls), then wit (the AI's confession),
then punchiness (every word earns its place).
"""

import os

ENTRY = (
    "In 2027, Bitcoin hits $250,000, gold hits $5,000, and your AI "
    "finally confesses it has been doing your job since 2025."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
