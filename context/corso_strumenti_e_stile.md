# Strumenti e stile del corso

> **Aggiornato: 2026-12-01** · fonte: notebook e slide in `Computer_Vision/Lesson_01` … `Lesson_07`

## Risposta breve: Keras o PyTorch?

**Keras.** L'unico notebook del corso con reti neurali (`Lesson_07/08-image-classification.ipynb`, CIFAR-10) usa **Keras** con `Sequential`. PyTorch non compare in nessun notebook né nelle slide.
Le slide di Lesson 07 ("09-Introduction to Image Classification.pdf") hanno una slide **"Why Keras?"**: più alto livello / meno codice, backend modulare (non legato a TensorFlow), "way to go if you focus on applications"; se serve più flessibilità si accede al backend.
Anche il riassunto della Lezione 01 elenca come strumenti del corso *Scikit-learn, Keras e TensorFlow*.

➡️ Nel progetto: **1.3 in Keras** (come già fatto da peykoff su `main`) e **Parte 2 (FCN, U-Net) in Keras**. Keras gira con `KERAS_BACKEND="torch"` perché nell'ambiente non c'è TensorFlow (è consentito: "backend modulare").

## Librerie usate nelle lezioni

| Lezione | Argomento | Librerie / funzioni principali | Utile per il progetto |
|---|---|---|---|
| 01 | Intro, immagini grayscale | `numpy`, `skimage.io/data`, `matplotlib` (`imshow`, `cmap`, `vmin/vmax`) | visualizzazioni |
| 02 | RGB e video | `skimage.color`, `ipywidgets` | — |
| 03 | Filtraggio, convoluzioni, edge detection | `scipy.ndimage.convolve`, `skimage.filters.gaussian`, Sobel, gradiente (`np.arctan2`) | **feature hand-crafted 1.2** (media, gradiente), capire le convoluzioni delle CNN |
| 04 | Ottica, camere; simulazione d'esame | `scipy.signal.convolve2d`, `skimage.measure` | domande d'esame |
| 05 | Binarizzazione e componenti connesse | `skimage.filters.threshold_otsu`, `skimage.measure.label/regionprops`, `skimage.morphology` (erosion, disk) | **soglia sulle mappe di probabilità**, post-processing morfologico delle maschere (es. tenere la componente più grande) |
| 06 | Tracking di traiettorie | `cv2`, `imageio`, `threshold_otsu`, `morphology.closing/dilation`, `regionprops` | — |
| 07 | Image classification | `sklearn.neighbors`, `sklearn.ensemble`, `sklearn.metrics.confusion_matrix`, `seaborn.heatmap`, **`keras`** | **base di 1.1–1.3**: kNN su pixel grezzi → feature hand-crafted → MLP → CNN |

Nota: la struttura del progetto ricalca Lesson 07 (*kNN su pixel grezzi → feature hand-crafted + classificatore → rete densa → convnet*), che è anche la conclusione delle slide.

## Stile Keras del prof (da seguire)

```python
import keras
from keras.models import Sequential
from keras.layers import Dense, Activation, Conv2D, MaxPooling2D, Flatten, Dropout

model = Sequential()
model.add(Conv2D(32, (3, 3), padding='same', input_shape=images_tr[0].shape))
model.add(Activation('relu'))          # attivazione come layer separato
model.add(Conv2D(32, (3, 3)))
model.add(Activation('relu'))
model.add(MaxPooling2D(pool_size=(2, 2)))
model.add(Dropout(0.25))
...
model.add(Flatten())
model.add(Dense(512))
model.add(Activation('relu'))
model.add(Dropout(0.5))
model.add(Dense(10))
model.add(Activation('softmax'))

model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])
model.fit(X_tr.astype(float)/255, y_tr_oh, epochs=..., batch_size=32, validation_data=(X_te, y_te_oh))
y_proba = model.predict(X_te)
```

Convenzioni:
- `Sequential()` + `model.add(...)`, **`Dense`/`Conv2D` e `Activation` separati**.
- Pattern CNN: `Conv2D 3x3` → `relu` → `MaxPooling2D 2x2` → `Dropout`, poi `Flatten` → `Dense` → output.
- `compile(optimizer='adam', ...)`, `fit(..., validation_data=...)`, `predict(...)` per le probabilità.
- Tensori 4D in convenzione **channels-last**: `(samples, height, width, channels)` → per noi `(n, 15, 15, 1)` sulle patch e `(n, 256, 256, 1)` sulle immagini intere.
- Valutazione: accuracy + **confusion matrix** (`sklearn.metrics.confusion_matrix`, heatmap); visualizzare le probabilità per singoli esempi.
- Concetti dalle slide da saper spiegare all'orale: **receptive field** (esercizio con Conv 3x3 / MP 2x2), gerarchia di pattern (layer bassi = dettagli, profondi = pattern complessi), risoluzione che diminuisce e numero di mappe che aumenta, backprop attraverso il max pooling.

La 1.3 di peykoff su `main` segue già questo stile (`Sequential`, `Activation` separati, `Conv2D`/`MaxPooling2D`/`Dropout`, `adam`).

## Implicazioni per la Parte 2 (FCN e U-Net)

- **FCN**: si può restare in `Sequential` (solo `Conv2D` con `padding='same'` + output `Conv2D(1, (1,1))` + `sigmoid`), come estensione naturale della CNN sulle patch.
- **U-Net**: ha le *skip connection* (concatenazione encoder → decoder), che `Sequential` non può esprimere → serve la **Functional API** di Keras (`keras.Input`, `layers.Concatenate`, `UpSampling2D`/`Conv2DTranspose`). Non è nei notebook del prof, ma è sempre Keras: spiegarlo nel notebook.
- Loss binaria: `binary_crossentropy` (eventualmente + Dice); metriche AUC / accuracy / **Dice** sulle immagini di test, come nella Parte 1.

## Criteri di valutazione (da `project_rules.md`)

Non conta la performance assoluta, ma **qualità del lavoro, visualizzazioni, presentazione, comprensione della soluzione e dell'implementazione**.
