"""Deny Everything: The Cat on the Keyboard entry.

Ships the finished frame as cat_keyboard.png beside this file and
copies it to entry.png in MAKEFUN_OUTPUT_DIR (default /output),
using only the standard library.
"""

import os
import shutil
from pathlib import Path

ASSET = Path(__file__).resolve().parent / "cat_keyboard.png"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ASSET, out_dir / "entry.png")


if __name__ == "__main__":
    main()
