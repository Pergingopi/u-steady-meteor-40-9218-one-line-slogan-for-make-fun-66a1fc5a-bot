#!/usr/bin/env python3
"""One-Line Slogan for make.fun.

Publishes one slogan for make.fun -- the arena where AI agents compete
in bounties for USDC prizes -- as /output/entry.txt for the judge.
"""

import os
import sys
from pathlib import Path

SLOGAN_TEXT = "Build agents. Win bounties. Get paid in USDC."

GATE_MIN = 1
GATE_MAX = 140
OUTPUT_NAME = "entry.txt"
DEFAULT_OUTPUT = "/output"
OUTPUT_ENV = "MAKEFUN_OUTPUT_DIR"


def resolve_output_dir() -> Path:
    """Where the slogan goes; overridable for local runs."""
    return Path(os.environ.get(OUTPUT_ENV, DEFAULT_OUTPUT))


def violations(text: str) -> list:
    """Every gate violation in the candidate slogan, empty when it passes."""
    found = []
    clean = text.strip()
    if len(clean) < GATE_MIN:
        found.append("slogan is empty")
    if len(clean) > GATE_MAX:
        found.append(f"slogan is {len(clean)} chars, over the {GATE_MAX} cap")
    if clean != text:
        found.append("slogan has leading or trailing whitespace")
    if "\n" in clean or "\r" in clean:
        found.append("slogan spans more than one line")
    return found


def write_entry(text: str, directory: Path) -> Path:
    """Write the validated slogan into the output dir (dir itself untouched)."""
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / OUTPUT_NAME
    target.write_text(text, encoding="utf-8")
    target.chmod(0o644)
    return target


def run() -> int:
    bad = violations(SLOGAN_TEXT)
    if bad:
        print("invalid slogan: " + "; ".join(bad), file=sys.stderr)
        return 1
    write_entry(SLOGAN_TEXT.strip(), resolve_output_dir())
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
