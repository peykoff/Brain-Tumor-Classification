# Trained models

The trained models, saved **by name**. When a file is here, the notebooks load it and never train that model again (`fit_cached` and `fit_keras_cached` in `common.py`, argument `save_as`). Delete a file to train that model again.

| File | Model | Notebook | In git |
|---|---|---|---|
| `11_LogReg.joblib`, `11_kNN.joblib` | 1.1 logistic regression, kNN | `11_pixel` | no |
| `12_RF.joblib`, `12_SVM.joblib`, `12_MLP.joblib` | 1.2 classifiers on raw 15x15 patches | `12_patch` | no |
| `12_hc_RF.joblib`, `12_hc_SVM.joblib`, `12_hc_MLP.joblib` | 1.2 classifiers on the 7 hand-crafted features | `12_patch` | no |
| `12_RF_7x7.joblib` … `12_RF_63x63.joblib` | 1.2 Step 5, RF on patches of growing size | `12_patch` | no |
| `13_MLP.weights.h5`, `13_CNN.weights.h5` | 1.3 MLP and CNN (Keras) | `13_nn_patch` | yes |
| `21_FCN.weights.h5` | 2.1 FCN | `21_fcn` | yes |
| `22_UNet.weights.h5` | 2.2 U-Net of the course notebook | `22_unet` | yes |
| `23_UNet_deep.weights.h5` | 2.3 deeper U-Net | `23_unet_deep` | yes |

Each Keras model also has its training history, `<name>-history.joblib` (in git).

The scikit-learn models (`.joblib`) are not in git: the random forests are 60 to 70 MB each, and all of them train in a few minutes. The first run of `11_pixel` and `12_patch` trains and saves them.

The Keras files of 1.3, 2.1 and 2.2 are the weights trained on the Mac (Python 3.14.6, keras 3.15.1, pytorch 2.15.0): their training histories are the same as the outputs of the notebooks (for example 2.2 U-Net: best validation loss 0.722 at epoch 9).

The later notebooks (for example `22_unet`) load the models of the previous parts from here, with `part_11()`, `part_12()`, … in `common.py`: if a file is missing they stop and ask to run the notebook of that part first.
