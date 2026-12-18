#!/usr/bin/env python3
"""Local gate check mirroring the kit: UTF-8, 1-120 chars, one line."""
import os
import subprocess
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    out = Path(tmp) / "entry.txt"
    env = {**os.environ, "OUTPUT_PATH": str(out)}
    subprocess.run([sys.executable, "main.py"], check=True, env=env)
    text = out.read_text(encoding="utf-8").strip()
    assert text, "empty entry"
    assert len(text) <= 120, f"too long: {len(text)}"
    assert "\n" not in text, "not one line"
    print(f"PASS ({len(text)} chars): {text}")
