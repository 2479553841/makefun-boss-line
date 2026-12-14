#!/usr/bin/env python3
"""One Line to Your Boss You'd Never Send — make.fun entry.

Writes one line (at most 200 characters) to entry.txt in the output
directory: $MAKEFUN_OUTPUT_DIR when set (local grading), else /output
(the production sandbox).

The line names the exact moment: the all-hands where the boss presented
the entrant's March idea as their own Q3 initiative, word for word,
including a typo planted in the original to prove whose it was.
"""

import os

LINE = (
    "Great all-hands, boss — you presented my March idea as your Q3 "
    "initiative, word for word, right down to the typo I planted to "
    "prove it was mine."
)

# The gate: UTF-8 text of 1 to 200 characters, not only white space.
assert 1 <= len(LINE) <= 200, len(LINE)
assert "\n" not in LINE and LINE.strip() == LINE


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    payload = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(payload)
    os.chmod(path, 0o644)
    # Self-check: what landed on disk is exactly the line plus newline.
    with open(path, "rb") as fh:
        assert fh.read() == payload


if __name__ == "__main__":
    main()
