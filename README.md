# FastAPI Claude Template

Template generico per progetti FastAPI con workflow TDD, hook Claude Code e auto-aggiornamento del README.

## Quickstart

```bash
uv sync                  # installa dipendenze
uv run fastapi dev       # avvia il server di sviluppo su http://localhost:8000
uv run python -m pytest  # esegui i test
```

## Endpoints

<!-- auto-start:endpoints -->
- `GET /health`
<!-- auto-end:endpoints -->

## Dipendenze

<!-- auto-start:dependencies -->
- `fastapi[standard]>=0.115`
- `pydantic>=2.7`
- `pydantic-settings>=2.4`
- `httpx>=0.27`
<!-- auto-end:dependencies -->

## Struttura

```
fastapi-claude-template/
├── .claude/hooks/       # Hook Claude Code (TDD + README auto-update)
├── app/                 # Codice applicativo
├── docs/                # Documentazione e design
├── tests/               # Test pytest
├── .env.example         # Template variabili d'ambiente
└── pyproject.toml       # Dipendenze e config pytest/coverage
```

## TDD Workflow

```bash
touch .tdd-red           # Fase red: i test possono fallire
# scrivi il test, poi implementa — il hook rimuove .tdd-red automaticamente
uv run python -m pytest  # Verifica
```
