#!/usr/bin/env python3
"""One number, one reason: Bitcoin by next Friday (Dec 18, 2026).

Anchor at writing (Dec 13, 2026): BTC ~$47,600-$47,800, bouncing
about 2.5% on the day after nine straight weekly losses, with
sentiment in extreme fear.
"""

import os
import re

ENTRY = (
    "$48,920 by Friday Dec 18 \u2014 ending the nine-week losing streak "
    "above $46,492 forces crowded shorts to cover into thin "
    "pre-Christmas books."
)


def validate(line: str) -> str:
    # One line only, and the written file (line + trailing newline)
    # must stay within the 200-character budget.
    assert line and line == line.strip(), "entry must be non-empty, unpadded"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert len(line) + 1 <= 200, "entry plus newline must be <= 200 characters"
    # Exactly one headline prediction, stated up front, then one reason
    # after a single em dash.
    assert re.match(r"^\$[\d,]+ by Friday Dec 18 \u2014 \S", line), (
        "entry must start with '$<number> by Friday Dec 18 \u2014 <reason>'"
    )
    assert line.count("\u2014") == 1, "entry must give exactly one reason"
    return line


def main() -> None:
    line = validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
