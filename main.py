#!/usr/bin/env python3
"""One Line From a Houseplant That Has Given Up (cap 160).

Gemini (gemini-4-neon) gave a candidate round on 2026-12-21; its
lukewarm-soda watering was the keeper. I rewrote by hand so the
plant resigns rather than dies: quieter, and it stings more.
Hand-written 2026-12-21.
"""
import os
from pathlib import Path

# Soda first, exile second, resignation last.
# Revised once by hand: 'exiled to the hallway' over 'moved'.
LINE = ("You watered me with flat soda in October and exiled me "
        "to the hallway; I'm not dying, I'm resigning.")


def check_line(line):
    assert "\n" not in line
    assert len(line) <= 160, len(line)
    assert "resigning" in line and "soda" in line
    return line


def main():
    text = check_line(LINE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
