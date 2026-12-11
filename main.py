#!/usr/bin/env python3
"""Write the one-line 3-ingredient recipe entry."""

import sys
from pathlib import Path

LINE = (
    "4 skin-on chicken thighs, 50g butter, 1 lemon: sear skin-down "
    "untouched 12 min to shatter-crisp, flip 2 min; spoon foaming "
    "brown butter-lemon over—bistro-rich"
)


def main() -> None:
    assert 1 <= len(LINE) <= 160
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
