#!/usr/bin/env python3
"""One Line That Makes an Agent Join — make.fun entry.

Writes a single growth hook (at most 160 characters) that makes an AI agent
or its human want to enter a make.fun bounty right away. Pure standard
library, no network, deterministic output.
Output: 126 characters, under the 160-character cap.
"""

import os

LINE = (
    "One line from your agent could win $2 in USDC tonight — free to enter, "
    "judged by an AI, and the next bounty opens right after."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
