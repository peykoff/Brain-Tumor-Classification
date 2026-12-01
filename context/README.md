# Cartella di contesto del progetto

> **Ultimo aggiornamento: 2026-12-01** · branch `refactor/notebooks`

Raccoglie le informazioni che servono per tenere il progetto **in linea con il corso** (SUPSI Computer Vision, prof. A. Giusti) e con la struttura di lavoro a notebook separati.
Va aggiornata (data qui sopra + riga nello storico) ogni volta che cambia qualcosa di rilevante.

## Indice

| File | Contenuto |
|---|---|
| [`corso_strumenti_e_stile.md`](corso_strumenti_e_stile.md) | Cosa usa il prof nei notebook delle lezioni (librerie, stile del codice Keras), e cosa ne segue per il progetto |
| [`stato_progetto.md`](stato_progetto.md) | Stato attuale: branch, notebook, cosa è fatto e cosa manca, decisioni prese, scadenze |
| [`MODIFICHE_MAIN_peykoff.md`](MODIFICHE_MAIN_peykoff.md) | Modifiche fatte da peykoff su `main` (01/12), cella per cella, da portare nei notebook separati |
| [`../project_rules.md`](../project_rules.md) | Consegna ufficiale del progetto (non duplicata qui) |
| [`../old/`](../old/README.md) | Versioni vecchie (bozza, notebook unico, 1.3 PyTorch, figure della bozza): solo riferimento |

## Regola di lavoro (vale per ogni modifica)

- Un notebook per punto: `00_data` → `11_pixel` → `12_patch` → `13_nn_patch` → `21_fcn` → `22_unet`, eseguiti in ordine.
- Prima cella `[LOAD]` e ultima `[SAVE]` esistono solo per la divisione; tutte le altre celle sono scritte **esattamente come nel notebook unico**.
- Nuova variabile usata più avanti → aggiungerla al `[SAVE]` del notebook dove nasce e al `[LOAD]` di quelli che la usano. Import/funzioni/costanti li legge `run_definitions(...)`.
- **Grafici leggibili da chi è daltonico (tutto il progetto)**: niente coppie rosso/verde; contorno del tumore vero in **ciano** sul velo rosso; più serie sullo stesso grafico → palette per daltonici (es. `plt.style.use("tableau-colorblind10")`) e, se possibile, anche stili di linea o marker diversi, non solo il colore; mappe di colore `gray`/`viridis`/`magma`.
- Alla fine: notebook uno dopo l'altro, si cancellano `[LOAD]`/`[SAVE]` → notebook unico. **Checklist completa (import, ricommentare i risultati, README, requirements) in [`stato_progetto.md`](stato_progetto.md#️-da-fare-al-riassemblaggio-finale-notebook-unico).**

## Storico aggiornamenti

| Data | Cosa |
|---|---|
| 2026-12-01 | Creata la cartella. Analisi dei notebook del corso (Lesson 01–07): **il prof usa Keras** → scelto Keras per la 1.3 e la Parte 2. Aggiunto il resoconto delle modifiche di peykoff su `main`. |
| 2026-12-01 | `requirements.txt` svuotato (solo nota: da aggiornare a fine progetto). Spostati in `old/`: `bozza.ipynb`, `progress_part1.ipynb`, `part1_3_cells.ipynb`, `figures/`. |
| 2026-12-01 | **Portate le modifiche di Petar (main, `1dd77c6`)** nei notebook separati: 00 (import Keras), 11 (+12 celle, 6 modificate), 12 (+7, 6 modificate), 13 (1.3 Keras completa). Aggiornati `[SAVE]` di 11/12/13 e `[LOAD]` di 12/13/21/22. Aggiunta la checklist del riassemblaggio finale. |
| 2026-12-01 | Aggiunta la **cache dei passaggi lenti** (`fit_cached`, `proba_cached`, `fit_keras_cached` in `00_data`, file in `cache/memory/`): si riaddestra solo se cambiano modello, parametri o dati. Notebook 11 → 13 eseguiti per riempirla. |
| 2026-12-01 | kNN con k ≤ 101; predizioni in parallelo su tutti i core; tolto `torch.set_num_threads(1)` (test: 1.6 volte più veloce, nessun crash). Cache piena per 11, 12 e 13. |
| 2026-12-01 | Scelta per il notebook finale: **cache accesa, nessun riaddestramento** (opzione A). Aggiunti `np.random.seed(0)` all'inizio di 11 e 12 (stessi hash nei notebook separati e nel notebook unico), nomi leggibili dei file in cache, `index.csv` con i tempi di calcolo, `clean_cache`. Da decidere al riassemblaggio: salvataggio esplicito dei modelli finali. |
| 2026-12-01 | Rivisto `note.txt` nota per nota (testo originale, cosa va fatto, stato). Da fare ora: note 4 e 11. Da chiedere al prof: note 1 e 2. Riepilogo in `stato_progetto.md`. |
| 2026-12-01 | `11_pixel`: tolta la colonna binaria "P > 0.5" dalla segmentazione e i riferimenti alla soglia 0.5 nei testi di quella sezione. Contorno del tumore vero da verde a **ciano** in 11 e 12 (vale anche per 13). Nuova regola: progetto leggibile da chi è daltonico. |
