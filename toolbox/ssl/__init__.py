"""
toolbox.ssl
===========

Self-supervised pretraining helpers for EdgeMed-X (Phase 5).

Provides:
    - SimCLR / MoCo-v3 / BYOL trainer classes
    - Standard 2-view / multi-crop augmentation pipelines
    - Linear-probe evaluation utility
    - Pretrained checkpoint registry (kept under checkpoints/, gitignored)

Phase -1 deliverable: package skeleton only.
"""
from __future__ import annotations

__version__ = "0.1.0-phase_-1"
__all__: list[str] = []