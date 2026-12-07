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

While working, the single notebook is split into one notebook per part (run them in order the first time):

| Notebook | Part |
|---|---|
| `00_data.ipynb` | dataset, visualization, split |
| `11_pixel.ipynb` | 1.1 pixel classifier |
| `12_patch.ipynb` | 1.2 patch classifier |
| `13_nn_patch.ipynb` | 1.3 MLP and CNN on patches |
| `21_fcn.ipynb` | 2.1 FCN |
| `22_unet.ipynb` | 2.2 U-Net |
| `23_unet_deep.ipynb` | 2.3 deeper U-Net, receptive field and tumor size |

All the imports and functions are in [`common.py`](common.py), and every notebook starts with `from common import *`. Importing it also loads the dataset (from `cache/memory/` after the first time), splits it by patient and samples the pixels of Part 1.1, so every notebook works on the same data. There are no `[LOAD]`/`[SAVE]` cells.

The trained models are saved **by name** in [`trained_models/`](trained_models/) (see its README). When the file of a model exists it is loaded and never trained again. The first cell of each notebook gets the results of the previous parts that it uses (`part_11()`, `part_12()`, ... in `common.py`) from these saved models, without training anything, so a notebook can be run on its own once the notebooks before it have been run once.

The first run on a new computer trains only the models that are not in `trained_models/` yet: the scikit-learn models (a few minutes, in `11_pixel` and `12_patch`) and the deeper U-Net of `23_unet_deep` (about 2 hours on a Mac).

Every notebook starts with a header (title, authors, the list of the notebooks with the current one marked) and an index of its sections.

To merge them back into one notebook: put the notebooks one after the other, delete the header, the index and the *Setup* section at the beginning of each notebook after `00_data`, and paste the content of `common.py` in place of `from common import *`.
