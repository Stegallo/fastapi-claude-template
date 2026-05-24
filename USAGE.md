> **Nota**: Elimina questo file dopo aver configurato il progetto.

# USAGE.md

Guida per chi configura il template prima di consegnarlo a Claude Code.

---

## Setup iniziale

```bash
git clone <repo-url> my-project
cd my-project
uv sync
cp .env.example .env     # compila le variabili necessarie
uv run fastapi dev       # verifica che il server parta su http://localhost:8000
```

---

## Prima di scrivere codice: compila i docs

Per ogni nuovo dominio o funzionalità, compila i template in `docs/` **prima** di aprire Claude Code.

**`docs/design.md`** — il *cosa* e il *perché*:
- Scopo del modulo e chi lo usa
- Comportamenti attesi e stati del sistema
- Contratti degli endpoint (metodo, path, schema, status code)
- Regole di business e autenticazione

**`docs/technical-design.md`** — il *come*:
- Responsabilità di ogni modulo (router, service, schemas, config)
- Firme delle funzioni pubbliche con type hints
- Dipendenze esterne e variabili d'ambiente richieste
- Edge case e comportamenti in caso di errore

Questi file sono la specifica che Claude Code userà per implementare. Più sono precisi, meno iterazioni servono.

---

## Come aggiungere un dominio

Crea una sottocartella in `app/` con questa struttura:

```
app/
└── payments/
    ├── __init__.py
    ├── router.py      # endpoint
    ├── schemas.py     # modelli Pydantic
    ├── service.py     # logica di business
    └── config.py      # variabili d'ambiente con pydantic-settings
```

Poi registra il router in `app/main.py`:

```python
from app.payments.router import router as payments_router
app.include_router(payments_router)
```

---

## Workflow TDD

Il progetto usa un ciclo Red → Green → Refactor:

1. **Prima del test**: `touch .tdd-red`
2. **Scrivi il test** in `tests/`
3. **Scrivi l'implementazione** in `app/` — il flag viene rimosso automaticamente
4. **Verifica**: `uv run pytest tests/ --tb=short -q`

Se i test falliscono senza `.tdd-red` attivo, il sistema blocca il salvataggio.
