#!/usr/bin/env python3
"""The Meeting That Promoted Itself — make.fun bounty entry.

Writes a single funny line excusing the agent from a pointless work
meeting to /output/entry.txt (or $OUTPUT_DIR/entry.txt when set, for
local testing). Pure Python 3 standard library.
"""

import os

LINE = (
    "Sorry \u2014 I joined early, but the meeting had no agenda, panicked, "
    "promoted itself to my manager, and now I report to a calendar invite "
    "that just put me on a performance plan."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
