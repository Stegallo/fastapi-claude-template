#!/usr/bin/env python3
"""
tdd_transition.py — PreToolUse hook
Rimuove .tdd-red prima che Claude scriva in app/, segnando la transizione red→green.

Riceve via stdin il JSON del tool call che sta per essere eseguito.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent.parent


def main() -> None:
    try:
        data = json.load(sys.stdin)
    except (json.JSONDecodeError, EOFError):
        sys.exit(0)

    file_path = data.get("tool_input", {}).get("file_path", "")
    if not file_path:
        sys.exit(0)

    # Transizione red→green: prima scrittura in app/ con flag presente
    tdd_red = ROOT / ".tdd-red"
    if "app" in Path(file_path).parts and tdd_red.exists():
        tdd_red.unlink()

    sys.exit(0)


if __name__ == "__main__":
    main()
