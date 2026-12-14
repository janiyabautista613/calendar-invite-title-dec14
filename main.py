#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Write one calendar invite title that says too much."""

import os
from pathlib import Path

LINE = "15-Minute Check-In: HR + Skip-Level — Please Bring Your Laptop and Badge"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
