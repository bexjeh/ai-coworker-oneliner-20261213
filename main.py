"""Writes the one-liner entry for the AI Coworker One-Liner Sprint.

The joke: a promotion turns the AI's errors into delegated mentorship.
Deterministic, standard library only, one UTF-8 line under the cap.
"""
import os
from pathlib import Path

ENTRY = "We promoted our AI coworker to senior: it now proudly delegates its mistakes to junior AIs and calls it mentorship."


def emit_entry() -> None:
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    emit_entry()
