---
description: Code review del file corrente rispetto alle linee guida di CLAUDE.md
---

Fai una code review di `$ARGUMENTS` (se non specificato, usa il file attivo corrente).

Valuta il file rispetto alle regole definite in `CLAUDE.md`:

- I route handler e le dipendenze usano `async def`?
- Le dipendenze usano `Annotated[T, Depends(...)]` e non la forma legacy?
- Le settings usano `pydantic-settings` con `BaseSettings`?
- Le chiamate HTTP esterne usano `httpx.AsyncClient`?
- Non viene mai usato `date.today()` o `datetime.now()` senza timezone esplicito?
- La struttura del file rispetta la convenzione domain-based (`router.py`, `schemas.py`, `service.py`, `config.py`)?
- I test hanno tutti un docstring che spiega cosa valutano e perché?

Per ogni problema trovato indica:
1. Il numero di riga (approssimativo)
2. La regola violata
3. Come correggerlo

Alla fine dai un giudizio complessivo: ✅ conforme / ⚠️ da correggere / ❌ non conforme.
