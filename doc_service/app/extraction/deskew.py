"""Skew of a scanned page: estimated from the image, corrected before OCR.

A page scanned a few degrees off makes each text row drift vertically across the page (2.5°
over a 500 pt wide table is about 22 pt, more than the distance between two rows), so rows
can no longer be rebuilt from positions. The page image is straightened before OCR; the
straightened boxes are used to rebuild rows, and the boxes reported as evidence are mapped
back onto the page as scanned.

The skew is found by the projection-profile method: the ink is projected on the vertical axis
for candidate angles; text lines give the sharpest profile (largest sum of squares) at the
angle that makes them horizontal.
"""

from dataclasses import dataclass

import cv2
import numpy as np

MAX_SKEW = 5.0
"""Largest skew searched, in degrees (office scans: usually under 3°)."""
MIN_SKEW = 0.1
"""A smaller skew is not corrected."""
_WORK_WIDTH = 800
"""Width in pixels at which the skew is estimated."""
_INK = 128
"""Grey level under which a pixel is ink."""
_MIN_INK_PIXELS = 200
"""Fewer ink pixels than this (blank page): no skew is estimated."""

Box = tuple[float, float, float, float]


def estimate_skew(image: np.ndarray) -> float:
    """Angle in degrees by which the content of ``image`` (H x W x 3 or H x W) is rotated,
    counter-clockwise as displayed; 0.0 when no text is found."""
    gray = image.mean(axis=2) if image.ndim == 3 else image
    step = max(1, gray.shape[1] // _WORK_WIDTH)
    small = gray[::step, ::step]
    ys, xs = np.nonzero(small < _INK)
    if len(xs) < _MIN_INK_PIXELS:
        return 0.0
    xs = xs - small.shape[1] / 2
    ys = ys - small.shape[0] / 2

    def sharpness(angle: float) -> float:
        theta = np.deg2rad(angle)
        # Vertical position of each ink pixel once the page is rotated back by ``angle``.
        rows = ys * np.cos(theta) + xs * np.sin(theta)
        counts = np.bincount((rows - rows.min()).astype(np.int64))
        return float(np.square(counts, dtype=np.float64).sum())

    coarse = np.arange(-MAX_SKEW, MAX_SKEW + 1e-9, 0.25)
    best = max(coarse, key=sharpness)
    fine = np.arange(best - 0.25, best + 0.25 + 1e-9, 0.02)
    return round(float(max(fine, key=sharpness)), 2)


@dataclass(frozen=True)
class Straightened:
    """An image rotated back by its skew, and how to map its boxes onto the original image."""

    image: np.ndarray
    skew: float
    _back: np.ndarray | None  # affine map from the straightened image to the original one

    def to_original(self, box: Box) -> Box:
        """Box of the straightened image as an axis-aligned box of the original image."""
        if self._back is None:
            return box
        x0, y0, x1, y1 = box
        corners = np.array([[x0, y0, 1], [x1, y0, 1], [x1, y1, 1], [x0, y1, 1]], dtype=float)
        mapped = corners @ self._back.T
        height, width = self.image.shape[:2]
        xs = np.clip(mapped[:, 0], 0, width)
        ys = np.clip(mapped[:, 1], 0, height)
        return (float(xs.min()), float(ys.min()), float(xs.max()), float(ys.max()))


def straighten(image: np.ndarray) -> Straightened:
    """``image`` rotated back by its estimated skew (unchanged under ``MIN_SKEW``)."""
    skew = estimate_skew(image)
    if abs(skew) < MIN_SKEW:
        return Straightened(image, 0.0, None)
    height, width = image.shape[:2]
    # OpenCV: a positive angle rotates counter-clockwise; -skew undoes the skew.
    matrix = cv2.getRotationMatrix2D((width / 2, height / 2), -skew, 1.0)
    white = (255,) * image.shape[2] if image.ndim == 3 else 255
    rotated = cv2.warpAffine(
        image, matrix, (width, height), flags=cv2.INTER_LINEAR, borderValue=white
    )
    return Straightened(rotated, skew, cv2.invertAffineTransform(matrix))
