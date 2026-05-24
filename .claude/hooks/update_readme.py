#!/usr/bin/env python3
"""
update_readme.py — PostToolUse hook
Aggiorna le sezioni auto-generate nel README.md quando cambiano file rilevanti.

Riceve via stdin il JSON del tool call appena completato da Claude Code.
Scrive README.md direttamente via file I/O (non tramite Write tool) — nessun loop.
"""

import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).parent.parent.parent
README = ROOT / "README.md"


def is_relevant(file_path: str) -> bool:
    p = Path(file_path)
    try:
        relative = p.relative_to(ROOT)
    except ValueError:
        return False
    if relative == Path("pyproject.toml"):
        return True
    # Qualsiasi file .py dentro app/ (solo primo livello del progetto)
    return p.suffix == ".py" and relative.parts[0] == "app"


def extract_endpoints(app_dir: Path) -> list[str]:
    """Estrae i route decorator da tutti i file .py in app/."""
    lines = []
    for py_file in sorted(app_dir.rglob("*.py")):
        content = py_file.read_text()
        matches = re.findall(
            r'@(?:router|app)\.(get|post|put|delete|patch)\s*\(\s*["\']([^"\']+)["\']',
            content,
        )
        lines.extend(f"- `{method.upper()} {path}`" for method, path in matches)
    return lines


def extract_dependencies(pyproject_path: Path) -> list[str]:
    """Estrae le dipendenze da pyproject.toml."""
    if not pyproject_path.exists():
        return []
    with open(pyproject_path, "rb") as f:
        data = tomllib.load(f)
    deps = data.get("project", {}).get("dependencies", [])
    return [f"- `{dep}`" for dep in deps]


def update_section(content: str, name: str, lines: list[str]) -> str:
    """Sostituisce il blocco tra <!-- auto-start:NAME --> e <!-- auto-end:NAME -->."""
    start = f"<!-- auto-start:{name} -->"
    end = f"<!-- auto-end:{name} -->"
    pattern = re.compile(
        rf"{re.escape(start)}.*?{re.escape(end)}",
        re.DOTALL,
    )
    inner = "\n".join(lines) if lines else "_nessun dato disponibile_"
    new_block = f"{start}\n{inner}\n{end}"
    return pattern.sub(new_block, content) if pattern.search(content) else content


def main() -> None:
    try:
        data = json.load(sys.stdin)
    except (json.JSONDecodeError, EOFError):
        sys.exit(0)

    file_path = data.get("tool_input", {}).get("file_path", "")
    if not file_path or not is_relevant(file_path):
        sys.exit(0)

    if not README.exists():
        sys.exit(0)

    content = README.read_text()
    content = update_section(
        content,
        "dependencies",
        extract_dependencies(ROOT / "pyproject.toml"),
    )
    content = update_section(
        content,
        "endpoints",
        extract_endpoints(ROOT / "app"),
    )
    README.write_text(content)


if __name__ == "__main__":
    main()
