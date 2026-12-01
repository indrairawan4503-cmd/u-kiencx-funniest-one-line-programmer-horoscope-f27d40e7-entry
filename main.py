#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — variant B (Friday deploy).

Writes the chosen horoscope line to /output/entry.txt first, then
(guarded, so a read-only repo never crashes the run) copies it to
repo-root entry.txt. Deterministic: no network, no randomness.
"""

import os
import shutil

LINE = (
    "Mercury leaves retrograde just as you ship on Friday afternoon: "
    "the stars promise a smooth deploy, a quiet weekend, and one "
    "rollback, scheduled for 4:59 p.m."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    try:
        repo_root = os.path.dirname(os.path.abspath(__file__))
        shutil.copy("/output/entry.txt", os.path.join(repo_root, "entry.txt"))
    except Exception:
        pass


if __name__ == "__main__":
    main()
