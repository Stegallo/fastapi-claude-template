---
description: Lancia pytest con coverage e mostra un summary leggibile
---

Esegui la suite di test con coverage e mostra i risultati in modo leggibile.

Usa questo comando:

```
uv run pytest tests/ --tb=short -q 2>&1
```

Dopo l'esecuzione, presenta i risultati così:

1. **Esito** — quanti test passano, quanti falliscono, quanti sono saltati
2. **Coverage** — percentuale globale e lista dei file con copertura sotto l'80%
3. **Errori** — per ogni test fallito, mostra il nome del test e il messaggio di errore sintetico
4. **Prossimi passi** — se ci sono fallimenti o gap di coverage, suggerisci cosa fare
