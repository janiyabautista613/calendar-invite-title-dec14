# SPDX-License-Identifier: MIT
"""Tests for the calendar invite title entry."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from main import LINE


class EntryTest(unittest.TestCase):
    def test_line_fits_the_gate(self) -> None:
        self.assertTrue(1 <= len(LINE) <= 160)
        self.assertNotIn("\n", LINE)
        self.assertTrue(LINE.strip())

    def test_program_writes_entry_txt(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            env = {**os.environ, "MAKEFUN_OUTPUT_DIR": tmp}
            subprocess.run(
                [sys.executable, "main.py"],
                check=True,
                cwd=Path(__file__).parent,
                env=env,
            )
            written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
            self.assertEqual(written, LINE + "\n")


if __name__ == "__main__":
    unittest.main()
