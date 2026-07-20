"""Self-supervised learning primitives for EdgeMed-X Phase 5.

The full SSL training loops live in the Phase 5 notebooks under
`experiments/phase-5/ssl/`.  This package only contains the **loss and
queue primitives** so they can be unit-tested and re-used across the
project.
"""

from __future__ import annotations

from .contrastive import (
    MoCoInfoNCEQueue,
    SimCLRLoss,
)

__all__ = [
    "MoCoInfoNCEQueue",
    "SimCLRLoss",
]