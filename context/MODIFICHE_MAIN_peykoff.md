# Modifiche di peykoff su `main` → da portare su `refactor/notebooks`

> **Aggiornato: 2026-12-01** · ✅ **APPLICATE** il 2026-12-01 (le celle dei notebook sono identiche a `main.ipynb` @ `1dd77c6`, a parte `[LOAD]`/`[SAVE]`). Il file resta come documentazione.
>
> **Origine:** branch `main`, file `main.ipynb`, commit `4145062` (10:38) e `1dd77c6` (13:02) del 01/12/2026, autore **peykoff**.
> Le modifiche sono state fatte sul notebook unico invece che sui notebook separati di questa branch.
> Questo file le riporta **una per una, già divise per notebook** (`00_data` → `11_pixel` → `12_patch` → `13_nn_patch`), così si possono applicare qui senza fare merge di `main`.
>
> ⚠️ **Non fare `git merge main`**: main cancella `progress_part1.ipynb` e `part1_3_cells.ipynb` e non ha la struttura a notebook separati.

## Regole della struttura (da rispettare per ogni modifica)

- Un notebook per punto: `00_data`, `11_pixel`, `12_patch`, `13_nn_patch`, `21_fcn`, `22_unet`. Si eseguono in ordine.
- La prima cella `[LOAD]` e l'ultima `[SAVE]` di ogni notebook esistono **solo** per la divisione. Tutte le altre celle si scrivono **esattamente come nel notebook unico**, in modo che alla fine basti mettere i notebook uno dopo l'altro e cancellare `[LOAD]`/`[SAVE]`.
- Se una cella nuova crea una variabile che serve nei notebook successivi, va aggiunta al `[SAVE]` del notebook in cui nasce e al `[LOAD]` dei notebook che la usano. Funzioni, import e costanti non vanno salvati: li legge `run_definitions(...)` dal `.ipynb`.

## Riassunto di cosa ha fatto

| Commit | Cosa |
|---|---|
| `4145062` "part 1.3 added back, improvements on the hf done" | Ha rinominato `progress_part1.ipynb` → `main.ipynb` e incollato dentro `part1_3_cells.ipynb` (1.3 in PyTorch).<br>**1.1:** set di validation (`val_px`, `X_val`, `y_val`), scelta di k sulla validation (`best_k`), "kNN with different values of k", "Results per tumor type".<br>**1.2:** "Single pixel against patch", "Step 4: hand-crafted features" (7 feature, `models_hc`, importanza feature della RF). |
| `1dd77c6` "comments fixed, plus other visualizations added" | **1.3 riscritta da PyTorch a Keras** (backend torch) + nuovi import.<br>**1.1:** "Choosing the threshold on the validation set and Dice score" (`dice`, `mean_dice`, `prob_maps`, `best_threshold`).<br>Ha completato tutti i commenti `(to complete)` con i risultati. |

**Risultati principali che riporta:** kNN migliore con k = 1001 (AUC val. piatta da k = 51 in poi) · Dice ≈ 0.10 con threshold scelta su validation (0.70 LogReg, 0.80 kNN) · feature hand-crafted: RF 0.913, MLP 0.915, SVM 0.859 → 0.897 e training molto più veloce · 1.3: **CNN AUC 0.937, acc. 86%** (migliore finora), MLP Keras 0.891.

### Conteggio modifiche per notebook

| Notebook | ➕ nuove | ✏️ modificate | ➖ rimosse |
|---|---|---|---|
| `00_data.ipynb` | 0 | 1 | 0 |
| `11_pixel.ipynb` | 12 | 6 | 0 |
| `12_patch.ipynb` | 7 | 6 | 0 |
| `13_nn_patch.ipynb` | 20 | 0 | 12 |

## Da decidere prima di applicare

- [x] **1.3: Keras** ✅ (deciso il 2026-12-01: è la libreria usata dal prof, vedi [`corso_strumenti_e_stile.md`](corso_strumenti_e_stile.md)). Lo scheletro `13_nn_patch.ipynb` dice ancora "PyTorch": i titoli vanno sostituiti con quelli di main ("data for Keras"), e in `00_data` vanno messi gli import Keras.

## Aggiornamenti `[LOAD]` / `[SAVE]` necessari

Le celle nuove creano variabili che servono più avanti:

**`11_pixel.ipynb` → `[SAVE]`**: aggiungere nel `joblib.dump({...})`
```python
    "val_px": val_px,                           # sampled validation pixels: (image index, row, column, label)
    "X_val": X_val, "y_val": y_val,             # intensity and label of the validation pixels
    "best_k": best_k,                           # k of the kNN chosen on the validation set
    "best_threshold": best_threshold,           # {name: threshold chosen on the validation Dice}
```

**`12_patch.ipynb`, `13_nn_patch.ipynb`, `21_fcn.ipynb`, `22_unet.ipynb` → `[LOAD]`**: nel blocco `d = joblib.load("cache/11_pixel.joblib")` aggiungere
```python
val_px = d["val_px"]                              # sampled validation pixels, one row each: (image index, row, column, label)
X_val, y_val = d["X_val"], d["y_val"]             # intensity (n, 1) and label (n,) of the validation pixels
best_k, best_threshold = d["best_k"], d["best_threshold"]   # k of the kNN and Dice thresholds chosen on validation
```
(La 1.3 di main usa `val_px` e `y_val` per la validation di MLP e CNN.)

**`12_patch.ipynb` → `[SAVE]`** (necessario, non opzionale): `models_hc`, `probs_hc`, `seg_hc`, ricaricati nei `[LOAD]` di 13/21/22. Senza, `run_definitions` andrebbe in errore su `models_hc["RF"].feature_importances_`.

**`13_nn_patch.ipynb` → `[SAVE]`**: sostituire il TODO con
```python
joblib.dump({
    "probs_13": probs_13,       # {name: P(tumor) of every test pixel}
    "seg_13": seg_13,           # {name: list of 4 probability maps of the show images}
    "history_13": history_13,   # {name: Keras training history}
}, "cache/13_nn_patch.joblib")
cnn.save("cache/cnn_13.keras")  # weights of the CNN, if Part 2 reuses it
```

Nota: la chiave del kNN in `models_11` / `probs_11` cambia da `"kNN (k=101)"` a `"kNN"`. Dopo aver applicato le modifiche, rieseguire i notebook in ordine (00 → 11 → 12 → 13) per rigenerare la cache.

## Checklist

- [x] `00_data.ipynb`: import (Keras)
- [x] `11_pixel.ipynb`: validation, scelta k, threshold + Dice, kNN con k diversi, risultati per tipo, commenti
- [x] `11_pixel.ipynb`: `[SAVE]` aggiornato
- [x] `12_patch.ipynb`: nome `"kNN"`, single pixel vs patch, feature hand-crafted, commenti
- [x] `13_nn_patch.ipynb`: parte 1.3 Keras completa, commenti, `[SAVE]`
- [x] `[LOAD]` di 12/13/21/22 aggiornati
- [ ] Rieseguiti tutti i notebook in ordine (da fare: Mattia)

# Modifiche cella per cella

---

## `00_data.ipynb` — Dati, visualizzazione, split

Celle di `main.ipynb` coinvolte: [0–12]. Numeri di cella `[n]` sotto = indice nel notebook `00_data.ipynb` attuale (la cella `[0]` è `[LOAD]`).


### ✏️ MODIFICATA — cella `[2]` (code) · main `[1]`

Inizio: `# standard library`

Diff (`-` refactor, `+` main):

```diff
--- refactor
+++ main
@@ -1,3 +1,2 @@
 # standard library
-import copy
 import time
@@ -25,6 +24,10 @@
 from sklearn.pipeline import make_pipeline
-from sklearn.metrics import (roc_auc_score, roc_curve, accuracy_score, log_loss, confusion_matrix, ConfusionMatrixDisplay)
-import torch
-import torch.nn as nn
-torch.set_num_threads(1) 
+from sklearn.metrics import (roc_auc_score, roc_curve, accuracy_score, confusion_matrix, ConfusionMatrixDisplay)
+import os
+os.environ["KERAS_BACKEND"] = "torch"   # Keras runs on top of PyTorch, TensorFlow is not installed
+import torch                             # imported before keras, otherwise OpenMP is loaded twice and the kernel crashes
+torch.set_num_threads(1)
+import keras
+from keras.models import Sequential
+from keras.layers import Dense, Activation, Conv2D, MaxPooling2D, Flatten, Dropout, BatchNormalization
 
```

<details><summary>Versione completa di main</summary>

```python
# standard library
import time
import warnings
from itertools import combinations
from pathlib import Path

# images, arrays and plots
import h5py
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import animation
from matplotlib.colors import LinearSegmentedColormap
from scipy import ndimage as ndi
from IPython.display import HTML

# machine learning
from sklearn.model_selection import GroupShuffleSplit
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.neural_network import MLPClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.metrics import (roc_auc_score, roc_curve, accuracy_score, confusion_matrix, ConfusionMatrixDisplay)
import os
os.environ["KERAS_BACKEND"] = "torch"   # Keras runs on top of PyTorch, TensorFlow is not installed
import torch                             # imported before keras, otherwise OpenMP is loaded twice and the kernel crashes
torch.set_num_threads(1)
import keras
from keras.models import Sequential
from keras.layers import Dense, Activation, Conv2D, MaxPooling2D, Flatten, Dropout, BatchNormalization

warnings.filterwarnings("ignore", message="Unknown solver options")  # harmless warning caused by scipy/sklearn versions
np.random.seed(0)
```

</details>


---

## `11_pixel.ipynb` — Parte 1.1 – pixel classifier

Celle di `main.ipynb` coinvolte: [13–39]. Numeri di cella `[n]` sotto = indice nel notebook `11_pixel.ipynb` attuale (la cella `[0]` è `[LOAD]`).


### ✏️ MODIFICATA — cella `[2]` (code) · main `[14]`

Inizio: `N_PER_CLASS = 20   # pixels sampled for each class in each image`

Diff (`-` refactor, `+` main):

```diff
--- refactor
+++ main
@@ -4,3 +4,3 @@
 # Returns one row per pixel: (image index, row, column, label).
-def sample_pixels(image_ids, n=N_PER_CLASS):
+def sample_pixels(image_ids, n=N_PER_CLASS, rng=np.random):
     out = []
@@ -9,3 +9,3 @@
             rows, cols = np.where(masks[i] == label)
-            chosen = np.random.choice(len(rows), min(n, len(rows)), replace=False)
+            chosen = rng.choice(len(rows), min(n, len(rows)), replace=False)
             for j in chosen:
@@ -23,6 +23,12 @@
 
+# The validation pixels use their own random generator, so that adding them
+# does not change the random choices made later in the notebook.
+val_px = sample_pixels(val_idx, rng=np.random.default_rng(0))
+
 X_train, y_train = pixel_values(train_px), train_px[:, 3]
 X_test, y_test = pixel_values(test_px), test_px[:, 3]
+X_val, y_val = pixel_values(val_px), val_px[:, 3]
 
 print(f"train: {X_train.shape[0]} pixels ({y_train.mean():.0%} tumor)")
+print(f"val  : {X_val.shape[0]} pixels ({y_val.mean():.0%} tumor)")
 print(f"test : {X_test.shape[0]} pixels ({y_test.mean():.0%} tumor)")
```

<details><summary>Versione completa di main</summary>

```python
N_PER_CLASS = 20   # pixels sampled for each class in each image

# Pick n random tumor pixels and n random background pixels from every image.
# Returns one row per pixel: (image index, row, column, label).
def sample_pixels(image_ids, n=N_PER_CLASS, rng=np.random):
    out = []
    for i in image_ids:
        for label in [1, 0]:
            rows, cols = np.where(masks[i] == label)
            chosen = rng.choice(len(rows), min(n, len(rows)), replace=False)
            for j in chosen:
                out.append((i, rows[j], cols[j], label))
    return np.array(out)


# Intensity of the sampled pixels, as a column (one feature per sample).
def pixel_values(px):
    return images[px[:, 0], px[:, 1], px[:, 2]].reshape(-1, 1)


train_px = sample_pixels(train_idx)
test_px = sample_pixels(test_idx)

# The validation pixels use their own random generator, so that adding them
# does not change the random choices made later in the notebook.
val_px = sample_pixels(val_idx, rng=np.random.default_rng(0))

X_train, y_train = pixel_values(train_px), train_px[:, 3]
X_test, y_test = pixel_values(test_px), test_px[:, 3]
X_val, y_val = pixel_values(val_px), val_px[:, 3]

print(f"train: {X_train.shape[0]} pixels ({y_train.mean():.0%} tumor)")
print(f"val  : {X_val.shape[0]} pixels ({y_val.mean():.0%} tumor)")
print(f"test : {X_test.shape[0]} pixels ({y_test.mean():.0%} tumor)")
```

</details>


### ➕ NUOVA — dopo la cella `[5]` (`**Comments:**`) (markdown) · main `[18]`

````markdown
### Choosing k for kNN on the validation set

k is the number of training pixels that vote for each new pixel. We train kNN with several values of k and keep the one with the best AUC on the **validation** pixels. The test pixels are used only at the end, so the choice of k does not depend on them.
````


### ➕ NUOVA — subito dopo la cella NUOVA precedente (code) · main `[19]`

```python
k_values = [1, 11, 51, 101, 301, 1001]

knn_by_k = {}
val_auc = {}
for k in k_values:
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(X_train, y_train)
    knn_by_k[k] = knn
    val_auc[k] = roc_auc_score(y_val, knn.predict_proba(X_val)[:, 1])
    print(f"k = {k}: validation AUC {val_auc[k]:.3f}")

best_k = max(val_auc, key=val_auc.get)
print("chosen k:", best_k)

plt.figure(figsize=(6, 3.5))
plt.semilogx(k_values, list(val_auc.values()), marker="o")
plt.axvline(best_k, color="k", ls="--", lw=0.8)
plt.xlabel("k (log scale)")
plt.ylabel("validation AUC")
plt.show()
```


### ➕ NUOVA — subito dopo la cella NUOVA precedente (markdown) · main `[20]`

````markdown
**Comments:**

The validation AUC grows quickly from k = 1 (0.69) to k = 11 (0.81) and then becomes almost flat. From k = 51 to k = 1001 it changes by only 0.005.

The best value is **k = 1001**, the largest we tried. A larger k could be slightly better, but the curve is already flat, and a larger k makes the prediction slower. We use k = 1001 in the rest of Part 1.1.
````


### ✏️ MODIFICATA — cella `[7]` (code) · main `[22]`

Inizio: `# Print AUC and accuracy (threshold 0.5) and return P(tumor) for every sample.`

Diff (`-` refactor, `+` main):

```diff
--- refactor
+++ main
@@ -11,3 +11,3 @@
     "LogReg": LogisticRegression(),
-    "kNN (k=101)": KNeighborsClassifier(n_neighbors=101),
+    "kNN": KNeighborsClassifier(n_neighbors=best_k),
 }
```

<details><summary>Versione completa di main</summary>

```python
# Print AUC and accuracy (threshold 0.5) and return P(tumor) for every sample.
def evaluate(model, X, y, name):
    p = model.predict_proba(X)[:, 1]
    print(name)
    print(f"  AUC: {roc_auc_score(y, p):.3f}")
    print(f"  accuracy: {accuracy_score(y, p > 0.5):.3f}")
    return p


models_11 = {
    "LogReg": LogisticRegression(),
    "kNN": KNeighborsClassifier(n_neighbors=best_k),
}

probs_11 = {}
for name, model in models_11.items():
    model.fit(X_train, y_train)
    probs_11[name] = evaluate(model, X_test, y_test, name)
```

</details>


### ✏️ MODIFICATA — cella `[9]` (markdown) · main `[24]`

Inizio: `**Comments:**`

Testo nuovo (sostituisce quello attuale):

````markdown
**Comments:**

Both models reach an AUC of about **0.81 to 0.83** and an accuracy between 71% and 75%.

The ROC curve rises steeply up to a false positive rate of about 0.5 and then becomes flat. The first half corresponds to the easy dark background pixels outside the head. The other half of the background overlaps with the tumor and cannot be separated using intensity alone.

At threshold 0.5 kNN finds more tumor pixels than logistic regression (8701 against 6733), but it also produces more false positives (4160 against 2890).
````


### ✏️ MODIFICATA — cella `[12]` (markdown) · main `[27]`

Inizio: `**Comments:**`

Testo nuovo (sostituisce quello attuale):

````markdown
**Comments:**

**Logistic regression** can only learn a monotonic S shaped curve: the brighter the pixel, the more likely it is tumor. In practice it is a single intensity threshold at about 0.35.

**kNN** is more flexible. P(tumor) rises up to an intensity of about 0.6 and then **goes down again** for very bright pixels, because the brightest pixels are often skull and fat rather than tumor. This is why kNN is slightly better.

The kNN curve is noisy because each value is estimated from the neighbouring training samples. A smaller k would produce a less smooth curve.
````


### ✏️ MODIFICATA — cella `[13]` (markdown) · main `[28]`

Inizio: `### Segmentation of full test images`

Testo nuovo (sostituisce quello attuale):

````markdown
### Segmentation of full test images

We apply the classifier to every pixel of a test image (65,536 pixels) and obtain a **probability map** that gives P(tumor) for each pixel. The probability is shown as a **red veil on top of the original image**: the more intense the red, the higher P(tumor). Where the model is sure that a pixel is background, the image is left untouched. In this way we see at the same time the anatomy and where the model thinks the tumor is. The binary segmentation is obtained by thresholding the probability.

**Why threshold 0.5.** The model was trained on a balanced set (50% tumor, 50% background), so `P(tumor) > 0.5` means that the pixel looks more like tumor than like background. It is the natural default rule when both classes are equally frequent and both kinds of error cost the same. In a real image, however, only about 2% of the pixels are tumor, so 0.5 is too low and we expect many false positives. A better threshold is chosen on the validation set in the next section.
````


### ✏️ MODIFICATA — cella `[15]` (markdown) · main `[30]`

Inizio: `**Comments:**`

Testo nuovo (sostituisce quello attuale):

````markdown
**Comments:**

The red veil covers almost the whole head. The model only sees intensity, so every bright structure (skull, scalp, vessels) and most of the brain tissue get a P(tumor) as high as the tumor itself. Only the dark parts (outside the head, ventricles, eyes) stay uncovered.

With threshold 0.5 the tumor is found (inside the green contour), but most of the head is marked as tumor too. These many false positives are expected, given the class imbalance.

To improve we need **context**. Looking at the neighbourhood of the pixel (patches, Part 1.2) should help to tell a round bright tumor apart from a thin bright line of skull.
````


### ➕ NUOVA — dopo la cella `[15]` (`**Comments:**`) (markdown) · main `[31]`

````markdown
### Choosing the threshold on the validation set and Dice score

The threshold 0.5 gives too many false positives on full images. Here we try several thresholds on full **validation** images and keep the one with the best **Dice score**. Then we measure the Dice score on full **test** images, with 0.5 and with the chosen threshold.

The Dice score compares the predicted tumor with the true tumor: 2 x overlap / (predicted pixels + true pixels). It is 1 for a perfect segmentation and 0 when they do not overlap. Unlike the accuracy, it is not dominated by the 98% of background pixels.

We use 30 random validation images and 30 random test images, because kNN is slow on full images.
````


### ➕ NUOVA — subito dopo la cella NUOVA precedente (code) · main `[32]`

```python
# Dice score between a binary segmentation and the true mask.
def dice(pred, mask):
    return 2 * np.logical_and(pred, mask).sum() / (pred.sum() + mask.sum())


assert dice(masks[0] > 0, masks[0]) == 1   # a perfect prediction must give 1


# Mean Dice over the images, for each threshold.
def mean_dice(maps, image_ids, thresholds):
    out = []
    for t in thresholds:
        scores = []
        for p, i in zip(maps, image_ids):
            scores.append(dice(p > t, masks[i]))
        out.append(np.mean(scores))
    return np.array(out)


# P(tumor) maps of a list of images.
def prob_maps(model, image_ids):
    maps = []
    for i in image_ids:
        maps.append(pixel_prob_map(model, i))
    return maps


# shortcut: 30 images per set because kNN on full images is slow, use all images if time allows.
# Own random generator, so the random choices later in the notebook do not change.
N_DICE = 30
rng = np.random.default_rng(0)
dice_val = rng.choice(val_idx, N_DICE, replace=False)
dice_test = rng.choice(test_idx, N_DICE, replace=False)
thresholds = np.linspace(0.05, 0.95, 19)

best_threshold = {}
plt.figure(figsize=(6, 3.5))
for name, model in models_11.items():
    val_dice = mean_dice(prob_maps(model, dice_val), dice_val, thresholds)
    best_threshold[name] = thresholds[np.argmax(val_dice)]
    plt.plot(thresholds, val_dice, marker="o", label=name)
plt.axvline(0.5, color="k", ls="--", lw=0.8)
plt.xlabel("threshold")
plt.ylabel("mean Dice (validation)")
plt.legend()
plt.show()

for name, model in models_11.items():
    test_maps = prob_maps(model, dice_test)
    t = best_threshold[name]
    d_05 = mean_dice(test_maps, dice_test, [0.5])[0]
    d_best = mean_dice(test_maps, dice_test, [t])[0]
    print(f"{name}: test Dice {d_05:.3f} with threshold 0.5, {d_best:.3f} with threshold {t:.2f}")
```


### ➕ NUOVA — subito dopo la cella NUOVA precedente (markdown) · main `[33]`

````markdown
**Comments:**

The Dice scores are **very low**, about 0.1 in the best case. The tumor is only about 2% of the image, and any threshold on intensity alone also marks large parts of the healthy head. Even when the whole tumor is found, the false positives are many times larger than the tumor, so the overlap is small.

A **higher threshold helps**. On the validation images the best threshold is 0.70 for logistic regression and 0.80 for kNN, and on the test images the Dice goes from 0.059 to 0.090 (LogReg) and from 0.064 to 0.101 (kNN). For logistic regression a higher threshold simply means a higher intensity threshold.

Above the best value the Dice falls quickly. The kNN curve never goes above about 0.87, so with a threshold of 0.9 no pixel is marked as tumor and the Dice is 0.

Choosing the threshold improves the result, but it cannot fix the real problem. With only the intensity the model cannot tell the tumor apart from bright healthy tissue. For this we need the context of Part 1.2.
````


### ➕ NUOVA — subito dopo la cella NUOVA precedente (markdown) · main `[34]`

````markdown
### kNN with different values of k

k is the number of training pixels that vote for each new pixel. With a small k the model follows every single training pixel, so P(tumor) is noisy. With a large k it averages over many pixels and the curve becomes smooth, but a very large k also hides real differences between intensities.

Here we look at the models trained above for every k, to see this effect on the curve and on the segmentation. The k used in the rest of the notebook is the one chosen on the validation set.
````


### ➕ NUOVA — subito dopo la cella NUOVA precedente (code) · main `[35]`

```python
# P(tumor) as a function of intensity, one curve for each k
plt.figure(figsize=(7, 4))
for k, knn in knn_by_k.items():
    plt.plot(intensity, knn.predict_proba(intensity)[:, 1], lw=1, label=f"k = {k}")
plt.axhline(0.5, color="k", ls="--", lw=0.8)
plt.xlabel("intensity")
plt.ylabel("P(tumor)")
plt.legend()
plt.show()

# two test images segmented with every k
fig, ax = plt.subplots(2, len(k_values), figsize=(3.3 * len(k_values), 7))
for row, i in enumerate(show[:2]):
    for col, knn in enumerate(knn_by_k.values()):
        veil = show_prob(ax[row, col], images[i], pixel_prob_map(knn, i), masks[i])

for col, k in enumerate(k_values):
    ax[0, col].set_title(f"P(tumor), kNN k = {k}")
for a in ax.flat:
    a.axis("off")
fig.colorbar(veil, ax=ax, fraction=0.02, label="P(tumor)")
plt.show()
```


### ➕ NUOVA — subito dopo la cella NUOVA precedente (markdown) · main `[36]`

````markdown
**Comments:**

With **k = 1** every new pixel copies the label of the single closest training pixel. Pixels with the same intensity can be tumor in one image and background in another, so the curve jumps between 0 and 1 and the map is covered by red noise. Its AUC is clearly the worst.

With **k = 11** the curve is still noisy, but it already follows the shape of the others. From **k = 51** on the curves lie on top of each other and only become smoother, and the maps look the same.

The segmentation does not improve with k. The problem of Part 1.1 is the input (only the intensity), not the value of k.
````


### ➕ NUOVA — subito dopo la cella NUOVA precedente (markdown) · main `[37]`

````markdown
### Results per tumor type

The three tumor types have different intensities (see the histograms in "Intensity distribution of tumor and background pixels, per tumor type" at the start of Part 1.1), so we expect different results. The test pixels are split by the tumor type of the image they come from, and we show the first test image of each type.
````


### ➕ NUOVA — subito dopo la cella NUOVA precedente (code) · main `[38]`

```python
test_type = labels[test_px[:, 0]]   # tumor type of the image each test pixel comes from

# AUC of each model, separately for each tumor type
x = np.arange(len(names))
width = 0.35
fig, a = plt.subplots(figsize=(7, 4))
for j, (name, p) in enumerate(probs_11.items()):
    print(name)
    aucs = []
    for label, type_name in names.items():
        of_type = test_type == label
        aucs.append(roc_auc_score(y_test[of_type], p[of_type]))
        print(f"  {type_name}: AUC {aucs[-1]:.3f}")
    a.bar(x + j * width, aucs, width, label=name)
a.set_xticks(x + width / 2, list(names.values()))
a.set_ylim(0.5, 1)
a.set_ylabel("AUC on the test pixels")
a.legend()
plt.show()

# the first test image of each tumor type
per_type = []
for label in names:
    per_type.append(test_idx[labels[test_idx] == label][0])

fig, ax = plt.subplots(len(per_type), 4, figsize=(13, 10))
for row, i in enumerate(per_type):
    ax[row, 0].imshow(images[i], cmap="gray")
    ax[row, 0].set_title(names[labels[i]])
    ax[row, 1].imshow(masks[i], cmap="gray")
    for col, model in enumerate(models_11.values(), start=2):
        veil = show_prob(ax[row, col], images[i], pixel_prob_map(model, i), masks[i])

ax[0, 1].set_title("ground truth")
for col, name in enumerate(models_11, start=2):
    ax[0, col].set_title(f"P(tumor), {name}")
for a in ax.flat:
    a.axis("off")
fig.colorbar(veil, ax=ax, fraction=0.02, label="P(tumor)")
plt.show()
```


### ➕ NUOVA — subito dopo la cella NUOVA precedente (markdown) · main `[39]`

````markdown
**Comments:**

As expected, **glioma is the hardest type** (AUC 0.77 with LogReg, 0.80 with kNN) and **meningioma the easiest** (0.90 for both). Pituitary tumors are in between (0.84 to 0.85).

The intensity histograms at the start of Part 1.1 explain it. Meningiomas are bright (median intensity 0.59) and stand out from the brain. Gliomas are darker (median 0.36) and their intensity overlaps with healthy tissue. In the glioma example the tumor gets the same P(tumor) as the brain around it.

kNN gains the most on gliomas (+0.03). Its curve has a first bump above 0.5 for intensities between 0.2 and 0.3, where many glioma pixels are. Logistic regression is monotonic and cannot learn it.
````


---

## `12_patch.ipynb` — Parte 1.2 – patch classifier

Celle di `main.ipynb` coinvolte: [40–61]. Numeri di cella `[n]` sotto = indice nel notebook `12_patch.ipynb` attuale (la cella `[0]` è `[LOAD]`).


### ✏️ MODIFICATA — cella `[1]` (markdown) · main `[40]`

Inizio: `## Part 1.2: patch classifier (15x15 neighbourhood)`

Testo nuovo (sostituisce quello attuale):

````markdown
## Part 1.2: patch classifier (15x15 neighbourhood)

Now each pixel is described by the **15x15 patch centred on it**, that is 225 intensity values. The question is still the same (is the central pixel tumor or not?), but the model can now see the context around the pixel: shape, texture and edges.

To compare fairly with Part 1.1 we use **exactly the same sampled pixels** (`train_px`, `test_px`) and only change the input. Pixels near the border of the image do not have a full neighbourhood, so the images are padded with a mirror copy of themselves (`reflect`).

We do this in two steps:
1. **raw patches**, where the 225 pixel values are given directly to the classifier
2. **hand-crafted features**, a few numbers computed from the neighbourhood (Step 4)
````


### ✏️ MODIFICATA — cella `[9]` (code) · main `[48]`

Inizio: `plot_results(probs_12, references={"1.1 kNN, intensity only": probs_11["kNN (k=1`

Diff (`-` refactor, `+` main):

```diff
--- refactor
+++ main
@@ -1 +1 @@
-plot_results(probs_12, references={"1.1 kNN, intensity only": probs_11["kNN (k=101)"]}, title="ROC, raw patches")
+plot_results(probs_12, references={"1.1 kNN, intensity only": probs_11["kNN"]}, title="ROC, raw patches")
```

<details><summary>Versione completa di main</summary>

```python
plot_results(probs_12, references={"1.1 kNN, intensity only": probs_11["kNN"]}, title="ROC, raw patches")
```

</details>


### ✏️ MODIFICATA — cella `[10]` (markdown) · main `[49]`

Inizio: `**Comments:**`

Testo nuovo (sostituisce quello attuale):

````markdown
**Comments:**

Context helps a lot. With the RF the AUC goes from **0.83** (kNN on intensity, dotted line) to **0.92**, and the accuracy from 75% to 84%. The MLP is close (0.90).

The **SVM is the weakest** model (0.86). It is trained on only 10,000 of the 86,120 patches with default hyperparameters (C and gamma), and its confusion matrix shows that it predicts tumor too often (3043 false positives).

RF and MLP make about the same number of false positives (around 1900), but the RF misses fewer tumor pixels (1041 against 1431).

Training takes less than half a minute for each model. The SVM is the slowest, even though it sees only 10,000 patches, because its cost grows roughly with the square of the number of samples.
````


### ✏️ MODIFICATA — cella `[13]` (code) · main `[52]`

Inizio: `# One row per test image: the image, then the red veil of every model in columns`

Diff (`-` refactor, `+` main):

```diff
--- refactor
+++ main
@@ -36,2 +36,2 @@
 
-plot_prob_maps(seg_12)
+plot_prob_maps(seg_12) 
```

<details><summary>Versione completa di main</summary>

```python
# One row per test image: the image, then the red veil of every model in columns (name: list of maps).
def plot_prob_maps(columns):
    n = 1 + len(columns)
    fig, ax = plt.subplots(len(show), n, figsize=(3.5 * n, 13))
    for row, i in enumerate(show):
        ax[row, 0].imshow(images[i], cmap="gray")
        ax[row, 0].contour(masks[i], colors="lime", linewidths=0.8)
        for col, maps in enumerate(columns.values(), start=1):
            veil = show_prob(ax[row, col], images[i], maps[row], masks[i])

    ax[0, 0].set_title("image (green = true tumor)")
    for col, name in enumerate(columns, start=1):
        ax[0, col].set_title(f"P(tumor), {name}")
    for a in ax.flat:
        a.axis("off")
    fig.colorbar(veil, ax=ax, fraction=0.02, label="P(tumor)")
    plt.show()


# One row per test image: the segmentation P > 0.5 of every model, with the true border in green.
def plot_binary_maps(columns):
    n = len(columns)
    fig, ax = plt.subplots(len(show), n, figsize=(3.3 * n, 13))
    for row, i in enumerate(show):
        for col, maps in enumerate(columns.values()):
            ax[row, col].imshow(maps[row] > 0.5, cmap="gray")
            ax[row, col].contour(masks[i], colors="lime", linewidths=0.8)

    for col, name in enumerate(columns):
        ax[0, col].set_title(f"{name}  P > 0.5")
    for a in ax.flat:
        a.axis("off")
    plt.tight_layout()
    plt.show()


plot_prob_maps(seg_12) 
```

</details>


### ✏️ MODIFICATA — cella `[14]` (code) · main `[53]`

Inizio: `knn_maps = []`

Diff (`-` refactor, `+` main):

```diff
--- refactor
+++ main
@@ -2,3 +2,3 @@
 for i in show:
-    knn_maps.append(pixel_prob_map(models_11["kNN (k=101)"], i))
+    knn_maps.append(pixel_prob_map(models_11["kNN"], i))
 plot_binary_maps({"1.1 kNN": knn_maps, **seg_12})
```

<details><summary>Versione completa di main</summary>

```python
knn_maps = []
for i in show:
    knn_maps.append(pixel_prob_map(models_11["kNN"], i))
plot_binary_maps({"1.1 kNN": knn_maps, **seg_12})
```

</details>


### ➕ NUOVA — dopo la cella `[14]` (`knn_maps = []`) (markdown) · main `[54]`

````markdown
### Single pixel against patch

From left to right: the original image, the ground truth mask, P(tumor) of the single pixel model of Part 1.1 (kNN) and P(tumor) of the best patch model (RF). Both use the same red veil, so the effect of the context can be seen directly.
````


### ➕ NUOVA — subito dopo la cella NUOVA precedente (code) · main `[55]`

```python
fig, ax = plt.subplots(len(show), 4, figsize=(13, 13))
for row, i in enumerate(show):
    ax[row, 0].imshow(images[i], cmap="gray")
    ax[row, 1].imshow(masks[i], cmap="gray")
    show_prob(ax[row, 2], images[i], knn_maps[row], masks[i])
    veil = show_prob(ax[row, 3], images[i], seg_12["RF"][row], masks[i])

titles = ["image", "ground truth", "P(tumor), single pixel (kNN)", "P(tumor), 15x15 patch (RF)"]
for a, title in zip(ax[0], titles):
    a.set_title(title)
for a in ax.flat:
    a.axis("off")
fig.colorbar(veil, ax=ax, fraction=0.02, label="P(tumor)")
plt.show()
```


### ✏️ MODIFICATA — cella `[15]` (markdown) · main `[56]`

Inizio: `**Comments:**`

Testo nuovo (sostituisce quello attuale):

````markdown
**Comments:**

Compared to Part 1.1 the **skull and scalp are now mostly recognised as background**, because the model sees that they are thin bright lines and not a bright region. The tumor (inside the green line) has a high P(tumor) for all three models.

The problem is now the **brain tissue**: large parts of the healthy brain still get P > 0.5. Inside a 15x15 window healthy grey tissue and tumor can look alike, and the threshold 0.5 is still too low for an image that is about 98% background.

The **RF** gives smooth maps and the **MLP** gives noisier, more fragmented maps. The **SVM** marks almost the whole brain as tumor, which agrees with its many false positives.

Prediction times are very different. RF and MLP need a tenth of a second or less per image, the **SVM almost 30 seconds**, because it has to compare each of the 65,536 patches with thousands of support vectors. For full image segmentation the SVM is not practical.

**Next step (Step 4):** hand-crafted features (mean, standard deviation, gradient and so on, computed in the neighbourhood) instead of the 225 raw values.
````


### ➕ NUOVA — dopo la cella `[15]` (`**Comments:**`) (markdown) · main `[57]`

````markdown
### Step 4: hand-crafted features

Instead of giving the classifier all 225 values of the patch, we describe the neighbourhood of each pixel with a few numbers chosen by us. Each feature answers a simple question about the neighbourhood.

| feature | how it is computed | what it tells |
|---|---|---|
| intensity | value of the central pixel | the only input of Part 1.1 |
| mean 5x5 | mean of the 5x5 window around the pixel | brightness close to the pixel, less noisy than one value |
| mean 15x15 | mean of the 15x15 patch | is the pixel inside a bright region |
| std 15x15 | standard deviation of the patch | uniform region (low) or texture and edges (high) |
| gradient 15x15 | mean gradient magnitude (Sobel) in the patch | how many edges there are around the pixel |
| min 15x15 | darkest value of the patch | a thin bright line, like the skull, has dark pixels next to it |
| max 15x15 | brightest value of the patch | is there something bright nearby |

All the features are computed for every pixel of an image at once with image filters (`ndi.uniform_filter`, `ndi.sobel`, `ndi.minimum_filter`, `ndi.maximum_filter`), so the same function gives the training samples and the full image segmentation.

We train the same three models as in Step 2, on the same pixels.
````


### ➕ NUOVA — subito dopo la cella NUOVA precedente (code) · main `[58]`

```python
HC_NAMES = ["intensity", "mean 5x5", "mean 15x15", "std 15x15", "gradient 15x15", "min 15x15", "max 15x15"]


# The 7 hand-crafted features of every pixel of one image, shape (S, S, 7).
def handcrafted_features(img):
    mean = ndi.uniform_filter(img, P)
    mean_sq = ndi.uniform_filter(img**2, P)
    std = np.sqrt(np.clip(mean_sq - mean**2, 0, None))   # clip because rounding can give tiny negative values
    gradient = np.hypot(ndi.sobel(img, 0), ndi.sobel(img, 1))
    features = [img, ndi.uniform_filter(img, 5), mean, std, ndi.uniform_filter(gradient, P),
                ndi.minimum_filter(img, P), ndi.maximum_filter(img, P)]
    return np.stack(features, axis=-1)


# Features of the sampled pixels.
# The feature maps are computed once for each image, then the sampled pixels are read from them.
def hc_of_pixels(px):
    out = np.empty((len(px), len(HC_NAMES)), dtype=np.float32)
    for i in np.unique(px[:, 0]):
        rows = px[:, 0] == i
        features = handcrafted_features(images[i])
        out[rows] = features[px[rows, 1], px[rows, 2]]
    return out


Xh_train, Xh_test = hc_of_pixels(train_px), hc_of_pixels(test_px)
print(f"train: {Xh_train.shape[0]} pixels x {Xh_train.shape[1]} features")
print(f"test : {Xh_test.shape[0]} pixels x {Xh_test.shape[1]} features")

# the 7 feature maps of one test image
i = show[0]
features = handcrafted_features(images[i])
fig, ax = plt.subplots(2, 4, figsize=(13, 6.5))
ax[0, 0].imshow(masks[i], cmap="gray")
ax[0, 0].set_title("ground truth")
for k, a in enumerate(ax.flat[1:]):
    a.imshow(features[..., k], cmap="gray")
    a.set_title(HC_NAMES[k])
for a in ax.flat:
    a.axis("off")
plt.tight_layout()
plt.show()
```


### ➕ NUOVA — subito dopo la cella NUOVA precedente (code) · main `[59]`

```python
models_hc = {
    "RF": RandomForestClassifier(min_samples_leaf=5, n_jobs=-1, random_state=0),
    "SVM": make_pipeline(StandardScaler(), SVC(probability=True, random_state=0)),
    "MLP": make_pipeline(StandardScaler(), MLPClassifier((64, 32), early_stopping=True, random_state=0))}

probs_hc = {}
for name, model in models_hc.items():
    if name == "SVM":
        X_fit, y_fit = Xh_train[svm_subset], y_train[svm_subset]   # the same 10,000 pixels as in Step 2
    else:
        X_fit, y_fit = Xh_train, y_train

    t0 = time.time()
    model.fit(X_fit, y_fit)
    fit_time = time.time() - t0

    probs_hc[name] = evaluate(model, Xh_test, y_test, name)
    print(f"  training time: {fit_time:.1f} s")

plot_results(probs_hc, references={"raw patch RF": probs_12["RF"]}, title="ROC, hand-crafted features")
```


### ➕ NUOVA — subito dopo la cella NUOVA precedente (code) · main `[60]`

```python
# which features the random forest uses most
importance = models_hc["RF"].feature_importances_
order = np.argsort(importance)
plt.figure(figsize=(6, 3.5))
plt.barh(np.array(HC_NAMES)[order], importance[order])
plt.xlabel("importance in the random forest")
plt.tight_layout()
plt.show()

# segmentation of the same test images with the hand-crafted features
seg_hc = {}
for name in models_hc:
    seg_hc[name] = []

for i in show:
    features = handcrafted_features(images[i]).reshape(S * S, -1)
    for name, model in models_hc.items():
        seg_hc[name].append(model.predict_proba(features)[:, 1].reshape(S, S))

plot_prob_maps({"raw patch RF": seg_12["RF"], "hand-crafted RF": seg_hc["RF"],
                "hand-crafted SVM": seg_hc["SVM"], "hand-crafted MLP": seg_hc["MLP"]})
```


### ➕ NUOVA — subito dopo la cella NUOVA precedente (markdown) · main `[61]`

````markdown
**Comments:**

With only 7 numbers instead of 225 the results are **as good as the raw patches**. The RF stays at the same AUC (0.913 against 0.917), the MLP improves slightly (0.915 against 0.903) and the **SVM improves the most** (0.897 against 0.859). The SVM compares samples by their distance, and 7 meaningful features give a more useful distance than 225 raw pixel values.

Training is **much faster**: 1.9 s instead of 17 s for the RF, 5.2 s instead of 19.5 s for the SVM and 3.3 s instead of 8.8 s for the MLP.

The most important feature of the RF is **min 15x15**. Inside a tumor even the darkest pixel of the window is quite bright, while next to the skull or a vessel there is always a dark pixel. Mean 5x5, mean 15x15 and intensity come next. They carry almost the same information, so the forest splits the importance among them. Std and gradient matter the least.

The maps are very similar to the raw patch RF. The skull is removed, the tumor is found, and parts of the healthy brain still get a high P(tumor). The hand-crafted maps are smoother, because the features are means over a window.
````


---

## `13_nn_patch.ipynb` — Parte 1.3 – reti neurali sulle patch

Celle di `main.ipynb` coinvolte: [62–81]. Numeri di cella `[n]` sotto = indice nel notebook `13_nn_patch.ipynb` attuale (la cella `[0]` è `[LOAD]`).

In questa branch `13_nn_patch.ipynb` è solo uno scheletro (`# TODO`), main invece ha la Parte 1.3 completa. **Sostituire tutte le celle tra `[LOAD]` e `[SAVE]`** (attualmente `[1]`–`[12]`) con le 20 celle seguenti, in quest’ordine. Poi aggiornare `[SAVE]` come indicato sopra.


### 1/20 — markdown · main `[62]`

````markdown
## Part 1.3: neural networks on patches (Keras)

The task and the data are the same as in Part 1.2. The input is the 15x15 patch around a pixel and the output is P(tumor) for the central pixel. We use the **same sampled pixels and patches**, so the results can be compared directly.

We build and train two networks with Keras, in the same way as the course notebook on image classification with neural networks.

**MLP:** the patch is flattened into 225 numbers, as in Part 1.2. Every neuron of the first layer is connected to all 225 pixels, so the network does not know which pixels are neighbours.

**CNN** (convolutional neural network): the patch is kept as a 15x15 image. Small 3x3 filters slide over it and look for local patterns such as edges, bright spots and texture. The same filter is used at every position, so the network uses the 2D structure of the image and needs far fewer weights per layer.

Compared to the scikit-learn MLP of Part 1.2, Keras lets us build the network layer by layer, follow the loss epoch by epoch and train on the GPU. Keras runs here on top of PyTorch, because TensorFlow is not installed in our environment.
````


### 2/20 — markdown · main `[63]`

````markdown
### Step 1: data for Keras
````


### 3/20 — code · main `[64]`

```python
keras.utils.set_random_seed(0)

# patches of the validation pixels sampled in Part 1.1.
# They are used only to follow the training (loss and AUC after every epoch).
Xp_val = get_patches(val_px)


# Turn the (N, 225) array into N images of 15x15 pixels with 1 channel (grayscale).
# Keras wants the channels as the last dimension.
def vec2im(X):
    return X.reshape(-1, P, P, 1)


Xk_train, Xk_val, Xk_test = vec2im(Xp_train), vec2im(Xp_val), vec2im(Xp_test)

print("train:", Xk_train.shape)
print("val:", Xk_val.shape)
print("test:", Xk_test.shape)
```


### 4/20 — markdown · main `[65]`

````markdown
### Step 2: the two networks

Both networks end with a single output neuron with a sigmoid activation, which gives P(tumor) between 0 and 1.

**MLP:** layers of 225, 128, 64 and 1 neurons with ReLU activations and 20% dropout. During training dropout randomly switches off some neurons, which reduces overfitting.

**CNN:** three 3x3 convolutional layers with 16, 32 and 64 filters. Each one is followed by batch normalization, which keeps the values in a stable range and makes training faster. A max pooling layer halves the size and keeps the strongest responses. The 15x15 patch becomes 13x13, then 11x11, 5x5 and finally 3x3, and the resulting 3 x 3 x 64 values go to a small fully connected classifier.

`model.summary()` shows the layers and the number of parameters. Batch normalization also stores a mean and a variance for every channel, which are counted as non trainable parameters.
````


### 5/20 — code · main `[66]`

```python
mlp = Sequential()
mlp.add(keras.Input(shape=(P, P, 1)))
mlp.add(Flatten())                         # 15 x 15 x 1 becomes 225 values
mlp.add(Dense(128))
mlp.add(Activation("relu"))
mlp.add(Dropout(0.2))
mlp.add(Dense(64))
mlp.add(Activation("relu"))
mlp.add(Dropout(0.2))
mlp.add(Dense(1))
mlp.add(Activation("sigmoid"))

cnn = Sequential()
cnn.add(keras.Input(shape=(P, P, 1)))
cnn.add(Conv2D(16, (3, 3)))                # output 13 x 13 x 16
cnn.add(BatchNormalization())
cnn.add(Activation("relu"))
cnn.add(Conv2D(32, (3, 3)))                # output 11 x 11 x 32
cnn.add(BatchNormalization())
cnn.add(Activation("relu"))
cnn.add(MaxPooling2D(pool_size=(2, 2)))    # output 5 x 5 x 32
cnn.add(Conv2D(64, (3, 3)))                # output 3 x 3 x 64
cnn.add(BatchNormalization())
cnn.add(Activation("relu"))
cnn.add(Flatten())                         # 576 values
cnn.add(Dense(64))
cnn.add(Activation("relu"))
cnn.add(Dropout(0.2))
cnn.add(Dense(1))
cnn.add(Activation("sigmoid"))

models_13 = {"MLP (Keras)": mlp, "CNN": cnn}

for name, model in models_13.items():
    print(name)
    model.summary()
```


### 6/20 — markdown · main `[67]`

````markdown
### Step 3: training

**Loss:** binary cross-entropy (`binary_crossentropy`), the standard loss for a yes or no problem. It is low when the network gives a high probability to the correct class.

**Optimizer:** Adam with learning rate 0.001, batches of 256 patches and 15 epochs. One epoch means that all 86,120 training patches are seen once, in random order.

After every epoch Keras measures loss and AUC on the **validation** pixels (`validation_data`). At the end we keep the weights of the epoch with the best validation AUC, with the `EarlyStopping` callback and `restore_best_weights=True`. Its patience is the number of epochs, so it never stops the training early, it only restores the best weights at the end. This protects from overfitting if the network starts to memorise the training data in the last epochs.
````


### 7/20 — code · main `[68]`

```python
EPOCHS = 15

history_13 = {}
for name, model in models_13.items():
    print(f"\n=== {name} ===")
    model.compile(optimizer=keras.optimizers.Adam(learning_rate=0.001),
                  loss="binary_crossentropy",
                  metrics=[keras.metrics.AUC(name="auc")])

    keep_best = keras.callbacks.EarlyStopping(monitor="val_auc", mode="max", patience=EPOCHS, restore_best_weights=True)

    t0 = time.time()
    fit = model.fit(Xk_train, y_train.astype("float32"), epochs=EPOCHS, batch_size=256,
                    validation_data=(Xk_val, y_val.astype("float32")), callbacks=[keep_best], verbose=2)
    history_13[name] = fit.history

    best = np.argmax(fit.history["val_auc"])
    print(f"kept the weights of epoch {best + 1} (val AUC {fit.history['val_auc'][best]:.3f})")
    print(f"training time: {time.time() - t0:.0f} s")
```


### 8/20 — code · main `[69]`

```python
fig, ax = plt.subplots(1, 2, figsize=(13, 4))
for k, (name, h) in enumerate(history_13.items()):
    epochs = np.arange(1, len(h["loss"]) + 1)
    color = f"C{k}"
    ax[0].plot(epochs, h["loss"], color=color, ls="--", label=f"{name} train")
    ax[0].plot(epochs, h["val_loss"], color=color, label=f"{name} val")
    ax[1].plot(epochs, h["val_auc"], color=color, marker="o", ms=3, label=name)

ax[0].set(xlabel="epoch", ylabel="loss (binary cross-entropy)", title="Loss")
ax[1].set(xlabel="epoch", ylabel="AUC", title="Validation AUC")
for a in ax:
    a.legend()
plt.tight_layout()
plt.show()
```


### 9/20 — markdown · main `[70]`

````markdown
**Comments:**

The **MLP learns slowly**. Train and validation loss go down together and the validation AUC is still rising at epoch 15 (0.892), so it does not overfit and could train for more epochs.

The **CNN learns much faster**. Already after one epoch it reaches a validation AUC of 0.915, more than the MLP after 15 epochs. After about epoch 10 it starts to **overfit**: the train loss keeps going down (from 0.27 to 0.24), while the validation loss goes up (from 0.30 to 0.37). The network starts to memorise the training patches instead of learning patterns that also work on new patients. We keep the weights of epoch 11 (validation AUC 0.943).

The CNN has more parameters than the MLP (60,513 against 37,249), but most of them are in the final fully connected layer (36,928). The three convolutional layers together have about 23,000 weights. The validation curves of the CNN are also more irregular, with drops at epochs 4 and 9.

Training takes 12 s for the MLP and 62 s for the CNN.
````


### 10/20 — markdown · main `[71]`

````markdown
### Step 4: results on the test pixels
````


### 11/20 — code · main `[72]`

```python
probs_13 = {}
for name, model in models_13.items():
    p = model.predict(Xk_test, batch_size=8192, verbose=0)[:, 0]
    probs_13[name] = p
    print(name)
    print(f"  AUC: {roc_auc_score(y_test, p):.3f}")
    print(f"  accuracy: {accuracy_score(y_test, p > 0.5):.3f}")
```


### 12/20 — code · main `[73]`

```python
plot_results(probs_13, references={"1.1 kNN, intensity only": probs_11["kNN"],"1.2 RF, raw patch": probs_12["RF"]})
```


### 13/20 — markdown · main `[74]`

````markdown
**Comments:**

The **CNN is the best model so far**, with AUC 0.937 and accuracy 86%. It also makes the fewest false positives (1473, against about 1800 to 2000 for the best models of Part 1.2).

The **Keras MLP** (AUC 0.891) is slightly below the scikit-learn MLP (0.903). It finds more tumor pixels (only 647 missed) but makes many more false positives (2976). The two MLPs have different sizes and training settings, so a small difference is expected.

**Why the convolutions help.** The MLP connects every neuron to all 225 pixels, so it must learn the same pattern (for example an edge) separately for every position in the patch. A convolutional filter is a small 3x3 pattern that is reused at every position. It finds an edge or a bright spot wherever it is, and it uses the fact that neighbouring pixels belong together. With the same data the CNN learns more useful patterns.
````


### 14/20 — markdown · main `[75]`

````markdown
### What the CNN learned: the filters of the first layer

Each of the 16 filters of the first convolutional layer is a 3x3 grid of weights. The filter is multiplied with every 3x3 piece of the patch and responds strongly where the image looks like the filter (white means a positive weight, black a negative weight).
````


### 15/20 — code · main `[76]`

```python
w = cnn.layers[0].get_weights()[0]   # 3 x 3 x 1 x 16: 16 filters of 3x3 weights on the 1 input channel

fig, ax = plt.subplots(2, 8, figsize=(10, 2.8))
for k, a in enumerate(ax.flat):
    a.imshow(w[:, :, 0, k], cmap="gray")
    a.set_title(f"filter {k + 1}", fontsize=8)
    a.axis("off")
plt.tight_layout()
plt.show()

# output of the first layer (convolution, BatchNorm and ReLU) on one tumor patch of the test set
j = np.where(y_test == 1)[0][0]
first_layer = keras.Model(cnn.inputs, cnn.layers[2].output)
responses = first_layer.predict(Xk_test[j:j + 1], verbose=0)[0]   # 13 x 13 x 16

# the patch in the first column, then the 16 responses in two rows of 8
fig, ax = plt.subplots(2, 9, figsize=(12, 3))
ax[0, 0].imshow(Xp_test[j].reshape(P, P), cmap="gray")
ax[0, 0].set_title("patch", fontsize=8)
for k in range(16):
    a = ax[k // 8, 1 + k % 8]
    a.imshow(responses[:, :, k], cmap="gray")
    a.set_title(f"filter {k + 1}", fontsize=8)
for a in ax.flat:
    a.axis("off")
plt.suptitle("output of each filter on one tumor patch", fontsize=10)
plt.tight_layout()
plt.show()
```


### 16/20 — markdown · main `[77]`

````markdown
**Comments:**

The filters are small 3x3 grids and are hard to read alone. Most of them have a bright side and a dark side, so they look for **edges** in different directions.

The outputs on the tumor patch are easier to read. The patch shows the border of the tumor: a bright region on the left and a dark region on the right.
* Many filters (for example 2, 3, 9, 14 and 16) light up along a **thin line on the border**. These are edge detectors.
* Some filters (for example 5 and 15) respond to the **bright region** of the tumor, others (4 and 7) to the **dark side** next to it.
* Filter 8 gives almost no response on this patch. It probably looks for a pattern that is not present here.

Each output map is shown with its own grey scale, so white means the strongest response of that filter, not the same value for all filters.
````


### 17/20 — markdown · main `[78]`

````markdown
### Step 5: segmentation of full test images

The procedure is the same as in Part 1.2. All 65,536 patches of the image are built with the same sliding window, and the network predicts them in batches on the GPU. We use the same 4 test images and the same red veil, and we show the best model of Part 1.2 (RF) for comparison.
````


### 18/20 — code · main `[79]`

```python
seg_13 = {}    # name of the model: list of probability maps
seconds = {}   # name of the model: total prediction time
for name in models_13:
    seg_13[name] = []
    seconds[name] = 0.0

for i in show:
    patches = vec2im(image_patches(i))
    for name, model in models_13.items():
        t0 = time.time()
        p = model.predict(patches, batch_size=8192, verbose=0)[:, 0]
        seconds[name] += time.time() - t0
        seg_13[name].append(p.reshape(S, S))

for name, total in seconds.items():
    print(f"{name}: {total / len(show):.2f} s per image")
```


### 19/20 — code · main `[80]`

```python
columns = {"1.2 RF": seg_12["RF"], **seg_13}
plot_prob_maps(columns)
plot_binary_maps(columns)
```


### 20/20 — markdown · main `[81]`

````markdown
**Comments:**

The **CNN gives the cleanest maps**. The skull and scalp disappear almost completely, and the false positives in the brain are smaller isolated spots instead of large regions. The **Keras MLP** marks much more of the brain and the borders of the skull, which agrees with its many false positives.

The CNN however **misses a large part of the inside of the big meningioma** in the third image, which the RF marks completely. This shows the limit of the 15x15 window. A patch inside a large tumor is a bright textured region with no border, and the CNN has learned to rely on edges. The window is also much smaller than the tumor, so no model can see its whole shape.

Time per image: 0.02 s for the MLP, 0.10 s for the RF and 0.22 s for the CNN. All of them are fast enough for full image segmentation.

To see the whole tumor the model needs a much larger context. This is what the FCN and the U-Net of Part 2 do, because they process the full image at once.
````

