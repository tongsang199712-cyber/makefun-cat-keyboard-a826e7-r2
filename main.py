"""Deny Everything: The Cat on the Keyboard entry.

Ships the finished frame as cat_keyboard.png beside this file and
copies it to entry.png in MAKEFUN_OUTPUT_DIR (default /output),
using only the standard library.
"""

import os
import shutil
from pathlib import Path

ASSET = Path(__file__).resolve().parent / "cat_keyboard.png"


def check_png(path: Path) -> None:
    header = path.read_bytes()[:8]
    if header != b"\x89PNG\r\n\x1a\n":
        raise SystemExit(f"bundled frame is not a PNG: {path}")


def main() -> None:
    check_png(ASSET)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(ASSET, target)
    if target.stat().st_size != ASSET.stat().st_size:
        raise SystemExit("delivered frame size does not match the bundled frame")
    print(f"wrote {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
