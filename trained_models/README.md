# Trained Keras models

Copies of the trained networks, so the notebooks load them instead of training again (about 70 minutes in total).

| File (without `.weights.h5` / `-history.joblib`) | Model | Training time |
|---|---|---|
| `keras-KerasMLP-dec515529ea5ab3de5f90113189ea221` | 1.3 MLP | 43 s |
| `keras-CNN-040c6e48b9fcd642262e41f023cff102` | 1.3 CNN | 121 s |
| `keras-CNN-8a11467f49b8af067d06b9fbfa2d7792` | 2.1 FCN | 1805 s |
| `keras-CNN-0860f4ecff79c061a5b29d9ccb2bebe4` | 2.2 U-Net | 2162 s |

## How to use them

Copy them into the cache folder before running the notebooks:

```bash
mkdir -p cache/memory && cp trained_models/keras-* cache/memory/
```

Then run the notebooks in order as usual. `fit_keras_cached` (in `00_data.ipynb`) finds the weights and loads them: the training cells finish in a moment and print no epochs.

The scikit-learn models are not here: together they train in about one minute, and the random forests are 60 to 70 MB each.

## When they are not used

The file name is a hash of the model, the compile settings, the training data and the fit settings. If any of them is different, the notebook trains again. This happens if the code of a model changes, or if the preprocessed data differ by even one value, for example with other library versions. The weights were trained with:

- Python 3.14.6, keras 3.15.1, pytorch 2.15.0, numpy 2.5.5, scipy 1.18.1, scikit-learn 1.9.1, h5py 3.16.0 (conda-forge)
