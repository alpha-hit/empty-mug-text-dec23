#!/usr/bin/env python3
"""Format checks for the empty-mug-text entry."""

import os
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from main import LINE


def test_line_format() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} characters, limit is 160"
    assert "\n" not in LINE, "entry must be exactly one line"
    assert "mug" in LINE, "the text must clearly come from the mug"
    assert "3pm" in LINE, "the text must land at 3 PM"
    assert "refill" in LINE, "the mug must beg for a refill"
    assert LINE.endswith("."), "entry must be one complete sentence"


def test_program_writes_entry() -> None:
    here = Path(__file__).resolve().parent
    with tempfile.TemporaryDirectory() as tmp:
        env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
        result = subprocess.run(
            [sys.executable, str(here / "main.py")],
            capture_output=True,
            text=True,
            env=env,
            check=True,
        )
        written = (Path(tmp) / "entry.txt").read_text(encoding="utf-8")
    assert written == LINE + "\n"
    assert result.stdout.strip() == LINE


if __name__ == "__main__":
    test_line_format()
    test_program_writes_entry()
    print(f"OK: one line, {len(LINE)} characters (limit 160), entry.txt written")
