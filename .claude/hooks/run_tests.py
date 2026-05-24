#!/usr/bin/env python3
"""
run_tests.py — PostToolUse hook
Esegue pytest con coverage dopo ogni modifica a file Python in app/ o tests/.

Riceve via stdin il JSON del tool call appena completato da Claude Code.
Pytest gira come subprocess — nessun loop possibile.
"""

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).parent.parent.parent

RELEVANT_PARENTS = {"app", "tests"}


def is_relevant(file_path: str) -> bool:
    p = Path(file_path)
    if p.suffix != ".py":
        return False
    try:
        relative = p.relative_to(ROOT)
    except ValueError:
        return False
    return any(part in RELEVANT_PARENTS for part in relative.parts)


def main() -> None:
    try:
        data = json.load(sys.stdin)
    except (json.JSONDecodeError, EOFError):
        sys.exit(0)

    file_path = data.get("tool_input", {}).get("file_path", "")
    if not file_path or not is_relevant(file_path):
        sys.exit(0)

    result = subprocess.run(
        ["uv", "run", "python", "-m", "pytest"],
        cwd=ROOT,
    )

    # Se il flag è ancora presente siamo in fase red: non bloccare.
    # Senza flag, un failure è una regressione e blocca.
    if (ROOT / ".tdd-red").exists():
        sys.exit(0)

    sys.exit(result.returncode)


if __name__ == "__main__":
    main()
