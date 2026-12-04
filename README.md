# Brain tumor segmentation on MRI

SUPSI Computer Vision project: pixel-level segmentation of brain tumors (tumor vs. background) on T1-weighted contrast-enhanced MRI slices, going from single-pixel classifiers to a U-Net.

Everything is in one notebook, [`brain_tumor_segmentation.ipynb`](brain_tumor_segmentation.ipynb), saved with its outputs. The figures it produces are in [`figures/`](figures/).

## Dataset

[Figshare Brain Tumor Dataset](https://figshare.com/articles/dataset/brain_tumor_dataset/1512427) (Cheng et al., 2015): 3064 slices from 233 patients with meningioma, glioma or pituitary tumor, each with a hand-drawn tumor mask.

The dataset is not in the repository. To run the notebook, download it and unzip the four archives so the `.mat` files end up in `dataset/data/` (`dataset/data/1.mat` … `dataset/data/3064.mat`).

Images are resized to 256×256, and the split is done by patient (70 / 15 / 15), so no patient appears in more than one set.

## Contents

| Part | Method |
|---|---|
| 1.1 | Pixel classifier on intensity only (logistic regression, kNN) |
| 1.2 | 15×15 patches, raw pixels and hand-crafted features (logistic regression, random forest, MLP) |
| 1.3 | MLP and CNN on patches (PyTorch) |
| 2.1 | Fully convolutional network: the patch CNN applied to the whole image in one pass |
| 2.2 | U-Net trained on whole images with BCE + Dice loss |

## Results

Dice on test images (threshold tuned on validation):

| Single pixel | Patch features | CNN 31×31 | FCN | U-Net |
|---|---|---|---|---|
| 0.08 | 0.21 | 0.45 | 0.48 | **0.72** |

The full table is in [`figures/results.csv`](figures/results.csv).

## Running it

```bash
pip install -r requirements.txt
jupyter notebook brain_tumor_segmentation.ipynb
```

The first run reads the `.mat` files and caches the preprocessed images in `cache/`. A full run takes about 50 minutes on an Apple M-series GPU (MPS); it also runs on CUDA or CPU.

To skip training the Keras networks, copy the trained weights into the cache first (see [`trained_models/README.md`](trained_models/README.md)):

```bash
mkdir -p cache/memory && cp trained_models/keras-* cache/memory/
```

## Working on separate notebooks (temporary)

While working, the single notebook is split into one notebook per part, to be run in order:

| Notebook | Part |
|---|---|
| `00_data.ipynb` | dataset, visualization, split |
| `11_pixel.ipynb` | 1.1 pixel classifier |
| `12_patch.ipynb` | 1.2 patch classifier |
| `13_nn_patch.ipynb` | 1.3 MLP and CNN on patches |
| `21_fcn.ipynb` | 2.1 FCN |
| `22_unet.ipynb` | 2.2 U-Net |
| `23_unet_deep.ipynb` | 2.3 deeper U-Net, receptive field and tumor size |

In every notebook the **first cell** (`[LOAD]`) reloads the variables of the previous notebooks from `cache/` and reads their functions from their `.ipynb` files, and the **last cell** (`[SAVE]`) saves the variables for the next ones. All the other cells are written exactly as in the single notebook.

To merge them back: put the notebooks one after the other and delete the first and the last cell of each one.
