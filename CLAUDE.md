# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Development Commands

```bash
uv run fastapi dev   # Start dev server with hot reload at http://localhost:8000
uv run fastapi run   # Start production server
uv add <package>     # Add a dependency (updates pyproject.toml + uv.lock)
uv run python -m pytest  # Run tests
```

The API docs are auto-generated at http://localhost:8000/docs (Swagger) and http://localhost:8000/redoc.

## Stack

- **Runtime**: Python 3.11+, managed with `uv`
- **Framework**: FastAPI with standard extras (includes uvicorn, pydantic, etc.)
- **Entry point**: `app/main.py` — the `app` FastAPI instance is the ASGI app

## Struttura — ESATTA, non deviare

```
fastapi-claude-template/
├── .claude/
│   ├── commands/
│   │   ├── review.md
│   │   ├── sync-readme.md
│   │   └── test.md
│   ├── hooks/
│   │   ├── run_tests.py
│   │   ├── tdd_transition.py
│   │   └── update_readme.py
│   └── settings.json
├── app/
│   ├── __init__.py
│   └── main.py
├── docs/
│   ├── design.md
│   └── technical-design.md
├── tests/
│   └── test_main.py
├── .env.example
├── .gitignore
├── CLAUDE.md
├── README.md
└── pyproject.toml
```

Non creare file o cartelle non presenti in questo albero senza chiedere prima.

## Test

- Ogni funzione `test_*` deve avere un docstring che spiega cosa valuta e perché, in modo da capirne l'intento a colpo d'occhio senza leggere le asserzioni.

### Workflow TDD

Il hook `run_tests.py` blocca su ogni failure **a meno che** non esista il file `.tdd-red` nella root del progetto.

| Fase | Azione richiesta |
|---|---|
| Red — scrivo il test prima dell'implementazione | `touch .tdd-red` |
| Green — scrivo l'implementazione | nessuna — il hook rimuove `.tdd-red` automaticamente alla prima scrittura in `app/` |
| Refactor | nessuna — `.tdd-red` è già assente, il hook blocca su regressioni |

`.tdd-red` è gitignored. Non committarlo mai.

## Struttura domain-based

Se il progetto ha uno o più domini distinti (es. strava, auth, payments), crea una sottocartella per dominio in `app/` con questa struttura:

```
app/
└── {domain}/
    ├── __init__.py
    ├── router.py
    ├── schemas.py
    ├── service.py
    └── config.py
```

## Regole tecniche

- Usa `async def` per tutti i route handler e le dipendenze
- Usa `Annotated[T, Depends(...)]` — non la forma legacy con default arg
- Usa `pydantic-settings` con `BaseSettings` per leggere `.env`
- Usa `httpx.AsyncClient` per chiamate HTTP esterne
- Mai usare `date.today()` o `datetime.now()` senza timezone esplicito — usare sempre il timezone dell'utente o del dato sorgente
- Non toccare mai `.env`

## Come lavorare

- Un task alla volta. Aspetta conferma prima di procedere al prossimo.
- Prima di scrivere codice, descrivi cosa intendi fare e aspetta approvazione.
- Se noti una contraddizione in queste istruzioni, segnalala — non interpretare.
- Non aggiungere dipendenze senza chiedere prima.
- Ogni nuovo endpoint deve avere almeno un test corrispondente. Non scrivere codice in `app/` senza creare il test relativo in `tests/` nello stesso task.
