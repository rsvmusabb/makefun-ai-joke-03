"""make.fun ai-joke-03 entry.

Writes exactly one joke about AI coding agents to entry.txt.
Standard library only. No network, no randomness, no model calls.
Deterministic: the same bytes on every run.
"""

import os
from pathlib import Path

JOKE = "My agent fixed the bug in one line, then charged me for the prologue, the plot twist, and the subscription."


def resolve_output_dir() -> Path:
    """Output dir from $MAKEFUN_OUTPUT_DIR, else /output (the sandbox dir)."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    output_dir = resolve_output_dir()
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
