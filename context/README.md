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
- Alla fine: notebook uno dopo l'altro, si cancellano `[LOAD]`/`[SAVE]` → notebook unico.

## Storico aggiornamenti

| Data | Cosa |
|---|---|
| 2026-12-01 | Creata la cartella. Analisi dei notebook del corso (Lesson 01–07): **il prof usa Keras** → scelto Keras per la 1.3 e la Parte 2. Aggiunto il resoconto delle modifiche di peykoff su `main`. |
| 2026-12-01 | `requirements.txt` svuotato (solo nota: da aggiornare a fine progetto). Spostati in `old/`: `bozza.ipynb`, `progress_part1.ipynb`, `part1_3_cells.ipynb`, `figures/`. |
