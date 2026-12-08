# Brain Tumor Segmentation on MRI

**From single-pixel classifiers to U-Nets: pixel-level segmentation of brain tumors on T1-weighted contrast-enhanced MRI.**

Computer Vision project · SUPSI, Bachelor in Data Science and Artificial Intelligence  
**Authors:** Petar Hristov Neykov, Mattia Loi · December 2026

---

## Table of contents

1. [Overview](#overview)
2. [Dataset](#dataset)
3. [Repository structure](#repository-structure)
4. [Methods](#methods)
5. [Results](#results)
6. [Receptive field: how much context each model sees](#receptive-field-how-much-context-each-model-sees)
7. [Getting started](#getting-started)
8. [Notes](#notes)

---

## Overview

The task is **binary semantic segmentation**: for every pixel of an MRI slice, predict whether it belongs to the tumor or to the background.

The project follows a progression of increasingly powerful approaches, each one adding something the previous one was missing:

```
 single pixel  ──►  image patch  ──►  CNN on patch  ──►  FCN  ──►  U-Net  ──►  deeper U-Net
   (1×1)            (7×7 … 63×63)       (15×15)         (15×15)    (34×34)       (142×142)
 intensity only     local context     learned filters   whole image  down/upsampling  large context
```

The main thread of the analysis is **context**: how large a window around each pixel the model can see (its *receptive field*), and how this affects the quality of the segmentation.

---

## Dataset

**[Figshare Brain Tumor Dataset](https://figshare.com/articles/dataset/brain_tumor_dataset/1512427)** (Cheng et al., 2015)

| Property | Value |
|---|---|
| Modality | T1-weighted contrast-enhanced MRI (after Gd-DTPA injection) |
| Slices | 3064 |
| Patients | 233 |
| Tumor types | meningioma (708 slices), glioma (1426), pituitary tumor (930) |
| Original resolution | 512×512 (15 slices are 256×256), pixel size 0.49×0.49 mm |
| Annotations | binary tumor mask drawn by radiologists, one per slice |
| Format | one MATLAB v7.3 `.mat` file per slice (HDF5), read with `h5py` |
| Size | ~885 MB |

Each `.mat` file contains a `cjdata` struct with `image`, `tumorMask`, `label` (1 meningioma, 2 glioma, 3 pituitary), `PID` (patient ID) and `tumorBorder` (not used).

### Preprocessing

1. Transpose image and mask (MATLAB stores arrays column by column).
2. Normalize the intensity of each image to [0, 1], clipping to its own 0.5 and 99.5 percentiles (every scan has a different raw scale, from ~800 to ~10,000).
3. Resize to **256×256**: bilinear interpolation for the image, nearest neighbour for the mask (so it stays binary).

### Train / validation / test split

The split is done **by patient** (70 / 15 / 15 %), so no patient appears in more than one set. Slices of the same patient are almost identical: mixing them would give over-optimistic test results.

| Set | Slices | Patients | Meningioma | Glioma | Pituitary | Tumor pixels |
|---|---:|---:|---:|---:|---:|---:|
| Train | 2153 | 163 | 514 | 980 | 659 | 1.77 % |
| Validation | 457 | 35 | 111 | 236 | 110 | 1.56 % |
| Test | 454 | 35 | 83 | 210 | 161 | 1.44 % |

> **Main difficulty:** the tumor covers only **1.69 %** of all pixels. A model that always predicts "background" already reaches 98 % pixel accuracy.

---

## Repository structure

```
Brain-Tumor-Classification-with-U-Net-and-CNN/
│
├── 00_data.ipynb          # dataset loading, visualization, patient-level split
├── 11_pixel.ipynb         # Part 1.1 · pixel classifier (intensity only)
├── 12_patch.ipynb         # Part 1.2 · patch classifiers, hand-crafted features, patch size study
├── 13_nn_patch.ipynb      # Part 1.3 · CNN on 15×15 patches (Keras)
├── 21_fcn.ipynb           # Part 2.1 · fully convolutional network on whole images
├── 22_unet.ipynb          # Part 2.2 · U-Net (course notebook architecture)
├── 23_unet_deep.ipynb     # Part 2.3 · deeper U-Net, receptive field vs tumor size
│
├── common.py              # all imports, constants, functions and model definitions
├── requirements.txt       # pinned package versions
├── project_rules.md       # course assignment
│
├── figures/               # architecture diagrams (CNN, FCN, U-Nets) and loss figure
│   └── draw_unet.py       # script that draws the network diagrams
├── trained_models/        # trained models saved by name (see its README)
│
├── dataset/               # NOT in git: download it yourself (see Getting started)
│   └── data/              # 1.mat … 3064.mat
└── cache/                 # NOT in git: generated on the first run
```

Every notebook starts with `from common import *`, which loads the dataset (from cache after the first run), performs the patient-level split and samples the pixels used in Part 1, so **all notebooks work on exactly the same data**. The results of earlier parts are reloaded from `trained_models/` with `part_11()`, `part_12()`, … without retraining anything.

---

## Methods

### Part 1 · Segmentation by classification

A classifier is trained on individual pixels, then applied to every pixel of a test image to build a probability map. From each image, **20 tumor and 20 background pixels** are sampled, giving balanced sets (86,120 train / 18,280 val / 18,160 test pixels). All Part 1 models use **the same pixels**, only the input changes.

| Part | Input | Models |
|---|---|---|
| **1.1** | intensity of the pixel (1 value) | Logistic regression, kNN (k chosen on validation: 101) |
| **1.2** | raw 15×15 patch (225 values) | Random forest, SVM (RBF), MLP (64-32) |
| **1.2** | 7 hand-crafted features (see below) | Random forest, SVM, MLP |
| **1.2** | raw patch of 7×7, 15×15, 31×31, 63×63 | Random forest |
| **1.3** | 15×15 patch as an image | CNN: 3 conv layers (16-32-64) + BatchNorm + MaxPool + Dense(64) + Dropout |

<details>
<summary><b>Hand-crafted features (Part 1.2)</b></summary>

| Feature | How it is computed | What it tells |
|---|---|---|
| intensity | value of the central pixel | the only input of Part 1.1 |
| mean 5×5 | mean of the 5×5 window | local brightness, less noisy than one value |
| mean 15×15 | mean of the 15×15 patch | is the pixel inside a bright region |
| std 15×15 | standard deviation of the patch | uniform region (low) vs texture/edges (high) |
| gradient 15×15 | mean Sobel gradient magnitude | how many edges are around the pixel |
| min 15×15 | darkest value of the patch | thin bright lines (skull) have dark pixels next to them |
| max 15×15 | brightest value of the patch | is there something bright nearby |

</details>

### Part 2 · Fully convolutional networks on whole images

The network takes the whole 256×256 image and returns the whole probability map in **one forward pass**, trained on all pixels of the training images.

| Part | Network | Key idea |
|---|---|---|
| **2.1** | FCN: 7 conv 3×3 + BatchNorm, no pooling, 1×1 convs as classifier | same 15×15 receptive field as the patch CNN, but trained on whole images |
| **2.2** | U-Net (course notebook): 2 poolings, skip connections, `SeparableConv2D`, 4→32 filters | downsampling enlarges the receptive field, skip connections keep borders sharp |
| **2.3** | Deeper U-Net: 4 poolings, 16→256 filters, 25 epochs | much larger receptive field |

**Common training setup (Part 2):** loss = binary cross-entropy + Dice loss (BCE alone is dominated by the 98 % background), Adam (lr 0.001), batches of 16 images, weights of the epoch with the lowest validation loss. The binarization **threshold is chosen on the validation set** (0.05 … 0.95, best mean Dice), never on the test set.

---

## Results

### Comparison of all models

All AUC and accuracy values are computed on the **same 18,160 balanced test pixels**, so every model is directly comparable. The Dice score is computed on the full **454 test images** (only for the Part 2 networks, which produce whole maps natively).

| Part | Model | Input | Receptive field | Trainable params ⁵ | AUC | Accuracy | Mean Dice (test) |
|:---:|---|---|:---:|---:|:---:|:---:|:---:|
| 1.1 | Logistic regression | pixel intensity | 1×1 | 2 | 0.811 | 0.712 | – |
| 1.1 | kNN (k = 101) | pixel intensity | 1×1 | non-param. ⁴ | 0.822 | 0.747 | – |
| 1.2 | Random forest | raw patch | 15×15 | non-param. ⁴ | 0.916 | 0.840 | – |
| 1.2 | SVM (RBF) ¹ | raw patch | 15×15 | non-param. ⁴ | 0.860 | 0.774 | – |
| 1.2 | MLP (64-32) | raw patch | 15×15 | 16,577 | 0.901 | 0.818 | – |
| 1.2 | Random forest | 7 hand-crafted features | 15×15 ² | non-param. ⁴ | 0.913 | 0.835 | – |
| 1.2 | SVM (RBF) ¹ | 7 hand-crafted features | 15×15 ² | non-param. ⁴ | 0.896 | 0.826 | – |
| 1.2 | MLP (64-32) | 7 hand-crafted features | 15×15 ² | 2,625 | 0.914 | 0.833 | – |
| 1.2 | Random forest | raw patch | 7×7 | non-param. ⁴ | 0.894 | 0.815 | – |
| 1.2 | Random forest | raw patch | 31×31 | non-param. ⁴ | 0.937 | 0.862 | – |
| 1.2 | Random forest | raw patch | 63×63 | non-param. ⁴ | 0.954 | **0.882** | – |
| 1.3 | CNN | 15×15 patch | 15×15 | 60,513 | 0.927 | 0.836 | – |
| 2.1 | FCN | whole image | 15×15 | 38,553 | 0.900 | 0.655 ³ | 0.224 |
| 2.2 | U-Net | whole image | 34×34 | 10,701 | 0.900 | 0.679 ³ | 0.296 |
| 2.3 | **Deeper U-Net** | whole image | **142×142** | 191,153 | **0.976** | 0.831 ³ | **0.594** |

¹ Trained on a random subset of 10,000 of the 86,120 training samples (its cost grows roughly with the square of the number of samples), so the comparison with RF and MLP is not perfectly fair.  
² The gradient feature uses a 3×3 Sobel filter averaged over 15×15, so strictly speaking it reaches 17×17.  
³ With the threshold chosen on validation (0.10, 0.10 and 0.05). The networks of Part 2 are trained on images with 98 % background, so they are conservative: their accuracy on *balanced* pixels is lower even when their AUC and Dice are good.  
⁴ **Non-parametric** models: their size is not fixed by an architecture but depends on the data. kNN stores all 86,120 training samples, the random forest grows 100 trees until the leaves have at least 5 samples, the SVM keeps the support vectors found by the optimization. Their size is not comparable with the weights of a network.  
⁵ Weights and biases learned by training. Keras `summary()` reports the **total**, which also counts the BatchNorm moving mean and variance (not trained by gradient descent): 60,737 (CNN), 38,865 (FCN), 11,013 (U-Net), 193,169 (deeper U-Net).

### Part 2 networks in detail

| | FCN (2.1) | U-Net (2.2) | Deeper U-Net (2.3) |
|---|:---:|:---:|:---:|
| Poolings | 0 | 2 | 4 |
| Filters | 4 → 32 | 4 → 32 | 16 → 256 |
| Epochs (best) | 10 (9) | 10 (9) | 25 (11) |
| Best validation loss | 0.824 | 0.722 | 0.407 |
| Threshold (from validation) | 0.10 | 0.10 | 0.05 |
| Dice, threshold 0.5 | 0.212 | 0.282 | 0.587 |
| Dice, chosen threshold | 0.224 | 0.296 | **0.594** |
| Tumor pixels found (of 9,080) | 3,004 (33 %) | 3,369 (37 %) | **6,062 (67 %)** |
| Background called tumor (of 9,080) | 190 | 118 | **49** |

### Key findings

- **Intensity alone is not enough** (AUC ≈ 0.82): skull, scalp fat and vessels are as bright as the tumor, and gliomas have the same intensity as healthy tissue (AUC 0.77–0.79 on gliomas vs 0.90 on meningiomas).
- **Context is the biggest single improvement**: a 15×15 patch raises the AUC from 0.82 to 0.92, and the skull is no longer confused with the tumor.
- **7 hand-crafted features ≈ 225 raw pixels**, with much faster training. The most important feature of the RF is *min 15×15*.
- **Convolutions beat a flat MLP** on the same patch (0.927 vs 0.901): filters are shared across positions and exploit the 2D structure.
- **Whole-image training changes the behaviour**: the FCN is more careful (fewer false positives) but finds less tumor than the patch CNN, because it learns from the real 98/2 class imbalance.
- **A larger receptive field is what makes the difference**: the deeper U-Net doubles the Dice of the U-Net (0.296 → 0.594) and reaches the best AUC of the project (0.976).

---

## Receptive field: how much context each model sees

The **receptive field** of a model is the window of the input image that can influence the prediction for a single output pixel. It is the common thread of the whole project: going from Part 1.1 to Part 2.3, the context available for each decision grows from 1 pixel to almost the whole brain.

With images at 256×256, one pixel corresponds to about **0.98 mm** (original 0.49 mm at 512×512), so the receptive field can also be read in physical units. The largest tumors in the dataset are about 90 pixels wide.

| Model | Receptive field (px) | ≈ Physical size | What the model can see | Effect observed |
|---|:---:|:---:|---|---|
| LogReg / kNN (1.1) | 1×1 | 1 mm | only the brightness of the pixel | the whole head is marked as tumor |
| RF 7×7 (1.2) | 7×7 | 7 mm | texture right around the pixel | AUC 0.894 |
| RF, SVM, MLP, CNN (1.2–1.3) | 15×15 | 1.5 cm | local texture and edges | skull removed, healthy brain still marked |
| FCN (2.1) | 15×15 | 1.5 cm | same as the patch CNN, but trained on whole images | big meningioma missed: its inside looks like normal tissue |
| RF 31×31 (1.2) | 31×31 | 3 cm | small tumors as a whole | AUC 0.937 |
| U-Net (2.2) | 34×34 | 3.3 cm | small/medium tumors, part of large ones | fewer, larger regions that follow the tumor shape |
| RF 63×63 (1.2) | 63×63 | 6 cm | most tumors and their surroundings | best patch model (AUC 0.954), smoother and less precise maps |
| **Deeper U-Net (2.3)** | **142×142** | **14 cm** | the tumor **and where it is** in the head | large tumors found, very few false regions |

### How the receptive field is computed (U-Nets)

After *n* poolings one pixel of the feature map covers 2ⁿ input pixels. A 3×3 convolution adds 2 × 2ⁿ input pixels, a 2×2 pooling adds 2ⁿ. Counting the layers on the longest path (encoder down, decoder up):

| Feature map | 1 px covers | 3×3 convs | U-Net 2.2 adds | Deeper U-Net 2.3 adds |
|---|:---:|:---:|:---:|:---:|
| 256×256 | 1 | 3 | 6 | 6 |
| 128×128 | 2 | 2 | 8 | 8 |
| 64×64 | 4 | 2 | 16 | 16 |
| 32×32 | 8 | 2 | – | 32 |
| 16×16 | 16 | 2 | – | 64 |
| poolings | | | 1 + 2 = 3 | 1 + 2 + 4 + 8 = 15 |
| **Total** (1 + …) | | | **34** | **142** |

The FCN has 7 convolutions 3×3 and no pooling: 1 + 7 × 2 = **15**. Skip connections do not enlarge the receptive field, only poolings do.

### Receptive field vs tumor size

Test images split into three equal groups by tumor area; mean Dice per group (threshold chosen on validation):

| Network | Receptive field | Small tumors | Medium tumors | Large tumors |
|---|:---:|:---:|:---:|:---:|
| FCN (2.1) | 15×15 | 0.167 | 0.274 | 0.230 |
| U-Net (2.2) | 34×34 | 0.205 | 0.363 | 0.320 |
| Deeper U-Net (2.3) | 142×142 | **0.555** | **0.642** | **0.584** |

**Hypothesis:** a larger context should help mostly on large tumors, which do not fit in a small window.  
**Result: not confirmed.** The deeper U-Net gains in every group, and **the most on small tumors** (0.205 → 0.555). A 142×142 window does not only show the whole tumor, it also shows *where* the pixel is (inside the brain, next to the skull, near the eyes or ventricles). This removes many false regions, and on a small tumor a single false region is enough to ruin the Dice.

> **Caveat:** the deeper U-Net changes three things at once (more poolings, more filters, more epochs), so this experiment mixes the effect of the receptive field with the effect of a larger network. The patch size study of Part 1.2 (same RF model, only the window changes: AUC 0.894 → 0.916 → 0.937 → 0.954) isolates the effect of context more cleanly.

---

## Getting started

### 1. Install the dependencies

```bash
pip install -r requirements.txt
```

Keras 3 runs with **PyTorch as backend** (`KERAS_BACKEND=torch`); TensorFlow is not needed. Tested with Python 3.14.

### 2. Download the dataset

Download the [Figshare Brain Tumor Dataset](https://figshare.com/articles/dataset/brain_tumor_dataset/1512427) and unzip the four archives so that the `.mat` files end up in `dataset/data/`:

```
dataset/data/1.mat
dataset/data/2.mat
...
dataset/data/3064.mat
```

The dataset is not part of the repository (see `.gitignore`).

### 3. Run the notebooks in order

```
00_data → 11_pixel → 12_patch → 13_nn_patch → 21_fcn → 22_unet → 23_unet_deep
```

- The first run reads the `.mat` files (~1 minute) and caches the preprocessed arrays in `cache/memory/`.
- The **Keras weights** (CNN, FCN, U-Net, deeper U-Net) are already in `trained_models/` and are loaded instead of retrained.
- The **scikit-learn models** are not in git (the random forests are 60–70 MB each): the first run of `11_pixel` and `12_patch` trains and saves them in a few minutes.
- Once the earlier notebooks have been run once, every notebook can be run on its own.

To retrain a model, delete its file in `trained_models/`.

---

## Notes

- **Colorblind-friendly figures:** the true tumor contour is drawn in cyan over a red probability veil, and plots use colorblind-safe palettes.
- **LLM-generated code:** two secondary features were generated with an LLM and are marked `#Generated by LLM` in `common.py`: the disk cache of slow steps (`fit_cached`, `fit_keras_cached`, `proba_cached`) and the scan animation in `00_data`. Only their interfaces are used.
- The goal of the project, as stated by the course, is not the best absolute performance but understanding and comparing the methods.

### Reference

Cheng, J. et al. *Enhanced Performance of Brain Tumor Classification via Tumor Region Augmentation and Partition.* PLoS ONE 10(10), 2015.
