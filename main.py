"""Front-page courier for the 4 December 2026 world briefing.

The broadsheet was painted at build time and ships beside this file
as news.png. At run time this courier only delivers those bytes to
the judges' output folder as entry.png — no drawing, no image
libraries, stdlib only.
"""
import os
import shutil
import sys
from pathlib import Path

BUNDLED_PAGE = Path(__file__).resolve().parent / "news.png"
BYTE_BUDGET = 1048576


def resolve_output_dir():
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(raw) if raw else Path("/output")


def deliver_front_page():
    target_dir = resolve_output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    destination = target_dir / "entry.png"
    if not BUNDLED_PAGE.is_file():
        print(f"missing bundled page: {BUNDLED_PAGE}", file=sys.stderr)
        return 1
    shutil.copyfile(BUNDLED_PAGE, destination)
    # Byte-compare: the delivered file must be the bundled page, untouched.
    if BUNDLED_PAGE.read_bytes() != destination.read_bytes():
        print("copy mismatch: entry.png differs from bundled news.png", file=sys.stderr)
        return 1
    delivered = destination.stat().st_size
    if delivered > BYTE_BUDGET:
        print(f"entry.png over budget: {delivered} bytes", file=sys.stderr)
        return 1
    print(f"delivered {destination} ({delivered} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(deliver_front_page())
