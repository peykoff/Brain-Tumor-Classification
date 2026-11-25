# Notebooks

One notebook per part of `project_rules.md`. Run them **in order**: each one saves its results in `cache/` (not in the repository) and the next ones load them.

| Notebook | Part | Uses | Passes on (in `cache/`) |
|---|---|---|---|
| `00_data.ipynb` | dataset, examples, split, pixel sampling | the dataset in `dataset/data/` | `data.npz`: `images`, `masks`, `labels`, `pids`<br>`splits.npz`: `train_idx`, `val_idx`, `test_idx`, `train_px`, `test_px`, `show` |
| `11_pixel.ipynb` | 1.1 single pixel | 00 | `results/probs_11.npz`, `results/seg_11.npz`, `models/models_11.joblib` |
| `12_patch.ipynb` | 1.2 patches (raw, hand-crafted features) | 00, 11 | `results/probs_12.npz`, `results/seg_12.npz`, `models/models_12.joblib` |
| `13_nn_patch.ipynb` | 1.3 MLP and CNN on patches | 00, 11, 12 | `results/probs_13.npz`, `results/seg_13.npz`, `models/cnn_13.pt` |
| `21_fcn.ipynb` | 2 fully convolutional network | 00, (13) | `results/seg_21.npz` |
| `22_unet.ipynb` | 2 U-Net | 00 | `results/seg_22.npz`, `models/unet_22.pt` |

## What is passed

| Variable | Shape | Meaning |
|---|---|---|
| `images` | (N, 256, 256) float32 | MRI slices, intensity in [0, 1] |
| `masks` | (N, 256, 256) uint8 | 1 = tumor, 0 = background |
| `labels` | (N,) | tumor type: 1 meningioma, 2 glioma, 3 pituitary |
| `pids` | (N,) | patient id |
| `train_idx`, `val_idx`, `test_idx` | (n,) | indices of the images in each set (split by patient) |
| `train_px`, `test_px` | (n, 4) | sampled pixels: (image index, row, column, label), the same for all of Part 1 |
| `show` | (4,) | the 4 test images used in all the segmentation figures |
| `probs_XX` | {model name: (n_test_pixels,)} | P(tumor) of the test pixels |
| `seg_XX` | {model name: (4, 256, 256)} | P(tumor) maps of the `show` images |
| `models_XX` | {model name: fitted model} | trained scikit-learn models |

## Cell tags

| Tag | What it is | When merging into one notebook |
|---|---|---|
| `# [IMPORTS]` | imports of the notebook | move them into the first cell, drop the duplicates |
| `# [LOAD]` | reloads from `cache/` what the previous notebooks computed | **delete** (the variables are already in memory, same names) |
| `# [SAVE]` | saves in `cache/` what the next notebooks need | **delete** (the next parts find the variables in memory) |

Every other cell is the content of the part and stays as it is.

## Merging back into one notebook

1. Copy the notebooks one after the other, in the order of the table above.
2. Delete the cells marked `[LOAD]` and `[SAVE]`, together with the markdown cell above each of them.
3. Move the `[IMPORTS]` cells into a single first cell, without duplicates.
4. Run the merged notebook from the top and check that the results are the same.

Two details:
- In the merged notebook `seg_12` is a dict of lists of maps, not of arrays, but the plot functions accept both.
- `nbmerge` (from the `nbmerge` package) can do step 1 from the command line: `nbmerge 00_data.ipynb 11_pixel.ipynb ... > merged.ipynb`.
