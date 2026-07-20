"""Re-usable Vision Transformer blocks for EdgeMed-X.

The goal of this package is to provide a small, well-typed, CPU-friendly
re-implementation of the canonical ViT building blocks so they can be
imported, unit-tested and re-used across Phase 4 (transformers),
Phase 5 (SSL pre-training) and Phase 7 (XAI) without dragging in the full
DINO / MoCo-v3 / DeiT repos.

For production-scale encoders we still rely on `timm` (see Phase 1
decision in `docs/REPOSITORY_NOTES/EVALUATION_FRAMEWORK.md`).
"""

from __future__ import annotations

from .blocks import (
    Block,
    MLP,
    PatchEmbed,
    sinusoidal_2d_pos_embed,
)

__all__ = [
    "Block",
    "MLP",
    "PatchEmbed",
    "sinusoidal_2d_pos_embed",
]