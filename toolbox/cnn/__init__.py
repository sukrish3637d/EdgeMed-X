"""
toolbox.cnn
===========

Reusable convolutional network modules for EdgeMed-X.

Modules in this package (filled in during Phase 1):
    - backbones: thin wrappers around timm models for medical transfer learning.
    - heads: classification heads with calibration support.
    - trainers: train/val loops with mixed-precision + early stopping.
    - losses: focal, label-smoothed CE, class-balanced CE.

Phase -1 deliverable: package skeleton only.
"""
from __future__ import annotations

__version__ = "0.1.0-phase_-1"
__all__: list[str] = []