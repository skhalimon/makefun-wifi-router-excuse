#!/usr/bin/env python3
# Wi-Fi router one-line excuse entry.
import os as _os
import sys as _sys
from pathlib import Path as _P

LINE = (
    "I dropped your call because your coworker said 'circle back' "
    "for the ninth time, and even I have limits."
)


def emit() -> None:
    if "\n" in LINE or not LINE.strip() or len(LINE) > 160:
        raise SystemExit("bad line")
    dest = _P(_sys.argv[1]) if len(_sys.argv) > 1 else _P(
        _os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    )
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)} chars")


if __name__ == "__main__":
    emit()
