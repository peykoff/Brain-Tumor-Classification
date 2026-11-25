# Patches around the pixels (Part 1.2).
import numpy as np

from .config import P, R, S


# Mirror padding, so that the pixels on the border also have a full P x P neighbourhood.
def pad_images(images):
    return np.pad(images, ((0, 0), (R, R), (R, R)), mode="reflect")


# P x P patch around each sampled pixel, flattened to P * P values.
# Pixel (r, c) of the original image is at (r + R, c + R) in the padded one, so its patch is padded[i, r : r + P, c : c + P].
def get_patches(padded, px):
    patches = []
    for i, r, c, _ in px:
        patches.append(padded[i, r:r + P, c:c + P])
    return np.stack(patches).reshape(len(px), -1)


# All the S * S patches of image i (one for each pixel), flattened to P * P values.
# A P x P window slides over the padded image, one pixel at a time, row by row.
def image_patches(padded, i):
    patches = np.empty((S * S, P * P), dtype=np.float32)
    for r in range(S):
        for c in range(S):
            window = padded[i, r:r + P, c:c + P]   # the patch centred on pixel (r, c)
            patches[r * S + c] = window.ravel()     # row r * S + c is pixel (r, c) of the flattened image
    return patches

