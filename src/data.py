# Loading, preprocessing, split and pixel sampling.
import h5py
import numpy as np
from scipy import ndimage as ndi

from .config import CACHE, DATA_DIR, N_PER_CLASS, RESULTS, S


# Read one .mat file and return image, mask, tumor type and patient id.
def load_slice(path):
    with h5py.File(path) as h:
        img = np.array(h["cjdata/image"]).T.astype(np.float32)
        msk = np.array(h["cjdata/tumorMask"]).T.astype(np.uint8)
        label = int(h["cjdata/label"][0, 0])
        codes = np.array(h["cjdata/PID"]).flatten()   # the patient id is stored as character codes
        pid = ""
        for code in codes:
            pid += chr(code)
    return img, msk, label, pid


# Normalize the intensity to [0, 1] and resize image and mask to S x S.
def preprocess(img, msk):
    lo, hi = np.percentile(img, [0.5, 99.5])        # we use the percentile because each scan has a different scale
    img = np.clip((img - lo) / (hi - lo), 0, 1)

    # scale is 0.5 for the 512x512 images and 1 for the 256x256 ones.
    # grid_mode=True treats pixels as small squares (as image libraries do), so nothing is shifted by half a pixel.
    scale = S / img.shape[0]
    img = ndi.zoom(img, scale, order=1, grid_mode=True, mode="nearest")   # order=1: bilinear
    msk = ndi.zoom(msk, scale, order=0, grid_mode=True, mode="nearest")   # order=0: nearest, the mask stays 0/1
    return img.astype(np.float32), msk


# All the slices as arrays: images (N, S, S), masks (N, S, S), labels (N,), pids (N,).
# The first call reads the .mat files and saves cache/data.npz, the next calls only load that file.
def load_dataset():
    cache_file = CACHE / "data.npz"
    if cache_file.exists():
        d = np.load(cache_file)
        return d["images"], d["masks"], d["labels"], d["pids"]

    files = sorted(DATA_DIR.glob("*.mat"), key=lambda p: int(p.stem))
    if not files:
        raise FileNotFoundError(f"no .mat files in {DATA_DIR}: put the dataset there (dataset/data/1.mat ... 3064.mat), "
                                "or change DATA_DIR in src/config.py")

    images, masks, labels, pids = [], [], [], []
    for path in files:
        img, msk, label, pid = load_slice(path)
        img, msk = preprocess(img, msk)
        images.append(img)
        masks.append(msk)
        labels.append(label)
        pids.append(pid)

    images, masks = np.stack(images), np.stack(masks)
    labels, pids = np.array(labels), np.array(pids)
    np.savez(cache_file, images=images, masks=masks, labels=labels, pids=pids)
    return images, masks, labels, pids


# Pick n random tumor pixels and n random background pixels from every image.
# Returns one row per pixel: (image index, row, column, label).
def sample_pixels(masks, image_ids, n=N_PER_CLASS):
    out = []
    for i in image_ids:
        for label in [1, 0]:
            rows, cols = np.where(masks[i] == label)
            chosen = np.random.choice(len(rows), min(n, len(rows)), replace=False)
            for j in chosen:
                out.append((i, rows[j], cols[j], label))
    return np.array(out)


# Intensity of the sampled pixels, as a column (one feature per sample).
def pixel_values(images, px):
    return images[px[:, 0], px[:, 1], px[:, 2]].reshape(-1, 1)


# ---------------------------------------------------------------------------
# Passing data between notebooks
#
# The project is split into one notebook per part. Everything a later notebook needs from an
# earlier one goes through files in cache/ (not in the repository):
#
#   cache/data.npz            load_dataset()     images, masks, labels, pids        (00_data)
#   cache/splits.npz          save/load_splits   split indices, sampled pixels       (00_data)
#   cache/results/<name>.npz  save/load_result   P(tumor) and probability maps      (11, 12, ...)
#   cache/models/*.joblib     joblib.dump/load   trained scikit-learn models        (11, 12, ...)
#
# When the notebooks are merged back into one, these functions are not needed any more:
# the variables are already in memory. The cells that call them are marked [LOAD] and [SAVE]
# in the notebooks, so they can be found and removed.
# ---------------------------------------------------------------------------


# Save the split and the sampled pixels (called once, in 00_data).
# The arrays are passed by name, for example save_splits(train_idx=train_idx, train_px=train_px, ...),
# and load_splits() gives them back as a dict with the same names.
def save_splits(**arrays):
    np.savez(CACHE / "splits.npz", **arrays)


def load_splits():
    path = CACHE / "splits.npz"
    if not path.exists():
        raise FileNotFoundError("cache/splits.npz is missing: run 00_data.ipynb first")
    return dict(np.load(path))


# Save a dict {model name: numpy array} as cache/results/<name>.npz, for example
#   save_result("probs_11", probs_11)   P(tumor) of the test pixels, one array (n_test_pixels,) per model
#   save_result("seg_11", seg_11)       probability maps of the show images, one array (4, S, S) per model
# load_result(name) gives back the same dict.
def save_result(name, arrays):
    np.savez(RESULTS / f"{name}.npz", **arrays)


def load_result(name):
    path = RESULTS / f"{name}.npz"
    if not path.exists():
        raise FileNotFoundError(f"cache/results/{name}.npz is missing: run the notebook that creates it first")
    return dict(np.load(path))
