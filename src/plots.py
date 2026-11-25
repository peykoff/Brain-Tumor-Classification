# Figures shared by all the parts.
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap
from sklearn.metrics import ConfusionMatrixDisplay, confusion_matrix, roc_auc_score, roc_curve

from .config import S


# ROC curves of the models in probs (y: true labels of the test pixels).
# The references (older models) are drawn in black.
def plot_roc(a, probs, y, references=None, title="ROC"):
    references = references or {}
    for (name, p), style in zip(references.items(), [":", "--", "-."]):
        fpr, tpr, _ = roc_curve(y, p)
        a.plot(fpr, tpr, "k" + style, lw=1, label=f"{name} (AUC {roc_auc_score(y, p):.3f})")
    for name, p in probs.items():
        fpr, tpr, _ = roc_curve(y, p)
        a.plot(fpr, tpr, label=f"{name} (AUC {roc_auc_score(y, p):.3f})")
    a.plot([0, 1], [0, 1], color="gray", lw=0.8)   # random classifier
    a.set_xlabel("false positive rate")
    a.set_ylabel("true positive rate")
    a.set_title(title)
    a.legend(fontsize=8)


# Confusion matrix of the test pixels with threshold 0.5.
def plot_confusion(a, p, y, name):
    cm = confusion_matrix(y, p > 0.5)
    ConfusionMatrixDisplay(cm, display_labels=["bg", "tumor"]).plot(ax=a, colorbar=False)
    a.set_title(f"{name} (threshold 0.5)")


# ROC curves and one confusion matrix per model, side by side.
def plot_results(probs, y, references=None, title="ROC"):
    n = 1 + len(probs)
    fig, ax = plt.subplots(1, n, figsize=(4.3 * n, 4.3))
    plot_roc(ax[0], probs, y, references, title)
    for a, (name, p) in zip(ax[1:], probs.items()):
        plot_confusion(a, p, y, name)
    plt.tight_layout()
    plt.show()


# Red veil: transparent where P = 0, intense red where P = 1.
# The opacity grows like P^2.5 instead of linearly, so pixels with P around 0.6 get only a light veil
# and the pixels the model is really sure about (P > 0.9) stand out.
veil_colors = []
for x in np.linspace(0, 1, 20):
    veil_colors.append((1, 0, 0, 0.9 * x**2.5))
RED_VEIL = LinearSegmentedColormap.from_list("red_veil", veil_colors)


# Grayscale image with P(tumor) on top as a red veil, and the true tumor border in green.
def show_prob(a, img, p, mask=None):
    a.imshow(img, cmap="gray")
    veil = a.imshow(p, cmap=RED_VEIL, vmin=0, vmax=1)
    if mask is not None:
        a.contour(mask, colors="lime", linewidths=0.8)
    return veil


# One row per test image in show: the image, then the red veil of every model in columns (name: list of maps).
def plot_prob_maps(columns, images, masks, show):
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


# One row per test image in show: the segmentation P > 0.5 of every model, with the true border in green.
def plot_binary_maps(columns, masks, show):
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
