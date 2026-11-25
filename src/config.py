# Paths and constants shared by all the notebooks.
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]   # root of the repository
DATA_DIR = ROOT / "dataset" / "data"         # the .mat files (not in the repository, see README)
CACHE = ROOT / "cache"                       # preprocessed data, results and weights (not in the repository)
RESULTS = CACHE / "results"                  # P(tumor) and probability maps of every part
MODELS = CACHE / "models"                    # trained models

S = 256        # every image is resized to S x S pixels
P = 15         # patch size
R = P // 2     # patch radius: 7 pixels on each side of the central pixel
N_PER_CLASS = 20   # pixels sampled for each class in each image
SEED = 0

names = {1: "meningioma", 2: "glioma", 3: "pituitary"}

for folder in (CACHE, RESULTS, MODELS):
    folder.mkdir(parents=True, exist_ok=True)
