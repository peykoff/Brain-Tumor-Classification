# Stato del progetto

> **Aggiornato: 2026-12-01**

## Scadenze (da `project_rules.md`)

| Data | Attività |
|---|---|
| Mer 25.11 | presentazione intermedia (non valutata), inizio Parte 2 ✅ |
| **Mer 02.12** | lavoro sulla Parte 2, preparazione presentazione finale |
| **Mer 09.12** | **presentazione finale + orale (valutati)** |

## Branch

| Branch | Chi | Struttura | Contenuto |
|---|---|---|---|
| `refactor/notebooks` | Mattia | notebook separati con `[LOAD]`/`[SAVE]` | dati, 1.1 e 1.2 alla versione del 25/11; 1.3, 2.1, 2.2 solo scheletri `# TODO` |
| `main` | peykoff | un solo `main.ipynb` | 1.1 e 1.2 estese, **1.3 completa in Keras** (commit del 01/12) |

**Decisione:** si lavora su `refactor/notebooks`; le modifiche di `main` si portano a mano nei notebook separati seguendo [`MODIFICHE_MAIN_peykoff.md`](MODIFICHE_MAIN_peykoff.md). Niente `git merge main`.

## Decisioni prese

| Data | Decisione | Motivo |
|---|---|---|
| 2026-11-25 | Un notebook per punto, da riunire alla fine | lavorare meglio su punti separati |
| 2026-12-01 | **Keras** (backend torch) per 1.3 e Parte 2 | è la libreria usata dal prof (Lesson 07, slide "Why Keras?") |

## Avanzamento per notebook

| Notebook | Stato su questa branch | Da fare |
|---|---|---|
| `00_data` | ✅ completo | import Keras al posto di `torch.nn`/`copy` (vedi MODIFICHE) |
| `11_pixel` | ✅ versione 25/11 | portare: validation, scelta k, threshold + Dice, kNN con k diversi, risultati per tipo di tumore, commenti, `[SAVE]` |
| `12_patch` | ✅ versione 25/11 | portare: single pixel vs patch, feature hand-crafted, commenti |
| `13_nn_patch` | ⬜ scheletro | sostituire con la 1.3 Keras di main, `[SAVE]` |
| `21_fcn` | ⬜ scheletro | da fare (Keras) |
| `22_unet` | ⬜ scheletro | da fare (Keras, Functional API) |

## Altre cose da sistemare

- `README.md`: descrive ancora il vecchio notebook unico `brain_tumor_segmentation.ipynb` (1.3 "PyTorch", risultati della bozza) e linka `figures/`, ora in `old/figures/` → riscrivere a fine progetto.
- `requirements.txt`: volutamente vuoto (solo nota) → compilare a fine progetto con l'ambiente reale (keras, torch come backend, joblib, …).
- ✅ 2026-12-01: versioni vecchie spostate in `old/` (`bozza.ipynb`, `progress_part1.ipynb`, `part1_3_cells.ipynb`, `figures/`).
