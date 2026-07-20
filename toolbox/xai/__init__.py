"""Explainability primitives used by EdgeMed-X Phase 7.

The heavy `pytorch-grad-cam` and `captum` packages stay as reference
clones; the actual runtime code lives here so we can unit-test on CPU
without dragging in OpenCV, matplotlib, or `ttach`.
"""

from __future__ import annotations

from .attribution import (
    gradcam,
    integrated_gradients,
)

__all__ = [
    "gradcam",
    "integrated_gradients",
]