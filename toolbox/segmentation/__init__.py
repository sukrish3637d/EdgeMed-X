"""
toolbox.segmentation
====================

Reusable segmentation modules for EdgeMed-X (Phase 2 backbone).

Built on top of `segmentation_models.pytorch` (SMP). Provides:
    - get_unet, get_unetpp, get_attention_unet, get_deeplabv3p
    - dice_loss, focal_dice_loss, lovasz_hinge
    - augmentation pipelines for binary lesion masks
    - evaluator computing Dice / IoU / HD95 / ASSD

Phase -1 deliverable: package skeleton only.
"""
from __future__ import annotations

__version__ = "0.1.0-phase_-1"
__all__: list[str] = []