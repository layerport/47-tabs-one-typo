# SPDX-License-Identifier: MIT
"""47 Tabs, One Typo — writes the funniest one-line excuse to entry.txt."""

import os


def main() -> None:
    line = (
        "I opened 47 tabs to fix one typo because tab 12 warned "
        "the typo was load-bearing, and I refuse to collapse "
        "production over a single 'e'."
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(
        os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline=""
    ) as f:
        f.write(line)


if __name__ == "__main__":
    main()
