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
| `main` | peykoff (Petar) | un solo `main.ipynb` | 1.1 e 1.2 estese, **1.3 completa in Keras** (commit del 01/12). ✅ Portato su `refactor/notebooks` il 01/12; da ora si lavora solo su `refactor/notebooks` |

**Decisione:** si lavora su `refactor/notebooks`. Le modifiche di `main` (fino al commit `1dd77c6`) sono state portate nei notebook separati il 2026-12-01 seguendo [`MODIFICHE_MAIN_peykoff.md`](MODIFICHE_MAIN_peykoff.md). Niente `git merge main`.

## Decisioni prese

| Data | Decisione | Motivo |
|---|---|---|
| 2026-11-25 | Un notebook per punto, da riunire alla fine | lavorare meglio su punti separati |
| 2026-12-01 | **Keras** (backend torch) per 1.3 e Parte 2 | è la libreria usata dal prof (Lesson 07, slide "Why Keras?") |

## Avanzamento per notebook

| Notebook | Stato su questa branch | Da fare |
|---|---|---|
| `00_data` | ✅ codice = main (import Keras) | rieseguire |
| `11_pixel` | ✅ codice = main (validation, scelta k, threshold + Dice, kNN con k diversi, per tipo di tumore) | rieseguire (lento: kNN k=1001 su 60 immagini intere) |
| `12_patch` | ✅ codice = main (single pixel vs patch, feature hand-crafted) | rieseguire |
| `13_nn_patch` | ✅ codice = main (1.3 Keras: MLP + CNN) | rieseguire |
| `21_fcn` | ⬜ scheletro (`[LOAD]` aggiornato) | da fare (Keras) |
| `22_unet` | ⬜ scheletro (`[LOAD]` aggiornato) | da fare (Keras, Functional API) |

Le celle portate da main sono senza output: vanno rieseguiti **tutti i notebook in ordine** (00 → 11 → 12 → 13) per rigenerare output e `cache/`.

### Cosa salvano / caricano ora `[SAVE]` e `[LOAD]`

| Notebook | `[SAVE]` → `cache/` | Caricato da |
|---|---|---|
| `00_data` | images, masks, labels, pids, train/val/test_idx, splits | tutti |
| `11_pixel` | train_px, test_px, X/y_train, X/y_test, models_11, probs_11, show, **val_px, X_val, y_val, best_k, best_threshold** | 12, 13, 21, 22 |
| `12_patch` | Xp_train, Xp_test, models_12, probs_12, seg_12, svm_subset, **models_hc, probs_hc, seg_hc** | 13, 21, 22 |
| `13_nn_patch` | **probs_13, seg_13, history_13** + `cnn_13.keras` | 21, 22 (`cnn` ricaricato con `keras.models.load_model`) |

`models_hc` / `probs_hc` / `seg_hc` vanno salvati e ricaricati anche se la Parte 2 non li usa: senza, `run_definitions("12_patch.ipynb")` eseguirebbe `models_hc["RF"].feature_importances_` su una random forest non addestrata ed andrebbe in errore.

## Altre cose da sistemare

- `README.md`: descrive ancora il vecchio notebook unico `brain_tumor_segmentation.ipynb` (1.3 "PyTorch", risultati della bozza) e linka `figures/`, ora in `old/figures/` → riscrivere a fine progetto.
- `requirements.txt`: volutamente vuoto (solo nota) → compilare a fine progetto con l'ambiente reale (keras, torch come backend, joblib, …).
- ✅ 2026-12-01: versioni vecchie spostate in `old/` (`bozza.ipynb`, `progress_part1.ipynb`, `part1_3_cells.ipynb`, `figures/`).

## Note di Mattia (`note.txt`, aggiornato 2026-12-01)

Dettaglio completo (testo originale, cosa va fatto, stato) in [`../note.txt`](../note.txt).

| # | Stato | Argomento |
|---|---|---|
| 1 | ❓ chiedere al prof | pixel con coordinate come feature (1.1) |
| 2 | ✅ fatto, chiedere se tenere | visualizzazioni per tipo di tumore (1.1) |
| 3 | ✅ fatto | diversi k per il kNN (1.1) |
| 4 | 🔧 **da fare** | spiegazione delle 7 feature hand-crafted + nota sulla SVM su 10'000 pixel (1.2) |
| 5 | ✅ fatto | originale, ground truth, prob. single pixel contro patch (1.2) |
| 6 | ✅ fatto | patch di tumore e di sfondo (1.2) |
| 7 | ⏳ più avanti | distribuzione delle intensità prima dello scaling (00_data) |
| 8 | ⏳ dopo | patch più grandi (31x31) |
| 9 | 📝 conclusioni | come migliora l'AUC tra i metodi + limiti risolti dal passo dopo |
| 10 | 📝 conclusioni | provare il modello su un altro dataset |
| 11 | 🔧 **da fare** | togliere threshold e Dice (non nel corso), tenere solo le mappe di probabilità (11, 12, 13) |
| 12 | 📝 conclusioni / presentazione | capire tutto, segnare le parti fatte con l'AI |

**Domande per il prof (02.12):** note 1 (coordinate come feature) e 2 (tenere le visualizzazioni per tipo di tumore?).

## Accessibilità per daltonici (da fare su tutto il progetto)

- ✅ 2026-12-01: contorno del tumore vero **ciano** (prima verde lime) sopra il velo rosso, in 11 e 12 (13 usa le stesse funzioni).
- ⬜ palette per daltonici per i grafici con più serie (ROC, barre AUC, curve di training, curve per k): es. `plt.style.use("tableau-colorblind10")` nella cella import di `00_data`;
- ⬜ dove ci sono più curve, distinguerle anche con stile di linea o marker;
- ⬜ controllare l'animazione di `00_data` (testo verde, contorno `autumn`) e le figure della Parte 2 quando ci saranno.

## Cache dei passaggi lenti (dal 2026-12-01)

In `00_data` (cella dopo gli import) ci sono `USE_CACHE`, `cached`, `fit_cached`, `proba_cached` e `fit_keras_cached`. Training e mappe di probabilità vengono salvati in `cache/memory/` (ignorata da git) con una chiave che è l'hash di **modello e parametri, dati e impostazioni**.

| Cambi… | Effetto |
|---|---|
| un iperparametro (k, min_samples_leaf, layer, epoche, lr, …) o i dati | ricalcola solo quello che cambia |
| il **codice di una funzione** usata dentro (es. `image_patches`, `handcrafted_features`) | ❌ non lo vede → `USE_CACHE = False` una volta per quel passaggio, o spostare i file relativi |

Ogni file si chiama `<passaggio>-<modello>-<hash>` ed è elencato in `cache/memory/index.csv` (descrizione, data, **tempo di calcolo**, ultimo uso). `clean_cache(since)` sposta in `cache/unused/` i file non usati da una certa ora (non viene chiamata automaticamente). I file salvati prima dei nomi leggibili vengono rinominati la prima volta che vengono usati.

Celle diverse da `main.ipynb` di Petar solo per questo: 11 (scelta k, training + `evaluate`, `pixel_prob_map`), 12 (training raw e hand-crafted, `seg_12`, `seg_hc`), 13 (training Keras).
Con la cache attiva i **tempi stampati** (training time, s per image) non sono reali.

**Velocità (2026-12-01):**
- `11_pixel`: kNN con k ≤ 101 (`k_values = [1, 5, 11, 21, 51, 101]`). Con k = 1001 servivano circa 16 s per immagine e la curva AUC era già piatta da k = 51; scelto k = 101.
- `proba_cached` predice **in parallelo su tutti i core** (`parallel_proba`, `joblib.Parallel`): stessi risultati, la SVM sulle immagini intere passa da più di 2 min a circa 12 s per immagine.
- Tolto `torch.set_num_threads(1)` dagli import: torch usa tutti i core. Test in `cache/test_threads.ipynb`: CNN 1.6 volte più veloce, nessun crash (RF, SVM in parallelo e Keras insieme).
- Cache riempita il 2026-12-01 per 11, 12 e 13: rieseguendoli, si ricarica tutto in pochi secondi.

## ⚠️ Da fare al riassemblaggio finale (notebook unico)

1. Mettere i notebook uno dopo l'altro (00 → 11 → 12 → 13 → 21 → 22) e **cancellare le celle `[LOAD]` e `[SAVE]`** di ognuno.
2. **Celle degli import**: tenere un'unica cella import (quella di `00_data`) e verificare che contenga tutto quello che usano le parti successive (es. Keras, layer della U-Net aggiunti nella Parte 2).
3. **Rieseguire il notebook unico con la cache accesa (`USE_CACHE = True`)**: deciso il 2026-12-01, **non si riallena niente**. I modelli e le mappe si caricano da `cache/memory/`, gli hash coincidono perché ogni parte riparte da `np.random.seed(0)` (11, 12) o da `keras.utils.set_random_seed(0)` (13). Poi **ricommentare sui risultati**. I tempi di training e di predizione da citare sono la colonna `compute_seconds` di `cache/memory/index.csv`, non quelli stampati (con la cache sono tempi di caricamento).
   - **Salvataggio dei modelli finali (da decidere al riassemblaggio):** oltre alla cache, salvare i modelli definitivi in modo esplicito (es. `models/` con nomi chiari, `.keras` per le reti) così il notebook finale si può consegnare ed eseguire senza riallenare. Opzioni discusse: A (cache nel notebook finale, scelta attuale) eventualmente + D (modelli finali con nome fisso).
   - **Non aggiornare le librerie** (numpy, scikit-learn, keras, torch) prima del run finale: con versioni diverse gli hash possono cambiare e la cache non verrebbe trovata.
4. Aggiornare `README.md` (struttura, 1.3 in Keras, risultati, link a `figures/` ora in `old/`) e compilare `requirements.txt` con l'ambiente reale (`keras`, `torch` come backend, `joblib`, ...).
