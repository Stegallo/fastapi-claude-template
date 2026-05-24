---
description: Forza l'aggiornamento del README indipendentemente dall'hook
---

Aggiorna `README.md` riflettendo lo stato attuale del progetto, ignorando la logica dell'hook `update_readme.py`.

Leggi i seguenti file per raccogliere le informazioni necessarie:
- `CLAUDE.md` — comandi di sviluppo, stack, struttura
- `app/main.py` — entry point e route registrate
- `pyproject.toml` — nome progetto, versione, dipendenze

Poi riscrivi (o aggiorna) `README.md` includendo:

1. **Titolo e descrizione** — cosa fa il progetto
2. **Requisiti** — Python 3.11+, uv
3. **Setup** — come installare le dipendenze e configurare `.env`
4. **Comandi principali** — dev server, production, test
5. **Struttura del progetto** — albero delle cartelle rilevanti
6. **Endpoint disponibili** — lista degli endpoint registrati con metodo e path

Non inventare informazioni: usa solo ciò che trovi nei file. Se una sezione non ha dati sufficienti, lascia un segnaposto `<!-- TODO -->`.
