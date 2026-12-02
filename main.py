#!/usr/bin/env python3
"""Dream Weekend in One Line — make.fun entry.

Writes a single original dream-weekend line (<=280 characters)
to /output/entry.txt.
"""

import os

LINE = (
    "My dream weekend: a lakeside cabin with no Wi-Fi, my grandmother's "
    "cooking, and a thunderstorm that cancels every plan but naps, card "
    "games, and watching the rain argue with the tin roof."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
