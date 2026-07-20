"""Self-supervised contrastive losses used in Phase 5.

Two losses live here, both redesigned as **small, dependency-free
re-implementations** of the paper formulas so we can unit-test on CPU
without BoTorch / lightly / pandas.

* `SimCLRLoss`          — NT-Xent (Chen et al., 2020).
* `MoCoInfoNCEQueue`    — InfoNCE with a queue + momentum target encoder
                          (He et al., 2020; upgraded for MoCo-v3 by
                          Chen et al., 2021).

For the full training loops and augmentation pipelines, see Phase 5
notebooks.  This file is **only the loss + queue primitives**.
"""

from __future__ import annotations

import math
from collections import deque
from typing import Deque

import torch
import torch.nn as nn
import torch.nn.functional as F
from torch import Tensor


# ─────────────────────────── SimCLR (NT-Xent) ───────────────────────────


class SimCLRLoss(nn.Module):
    """NT-Xent (Normalized Temperature-scaled Cross Entropy).

    Given two batches ``z1`` and ``z2`` of shape ``(B, D)`` already
    L2-normalized along the feature dimension, returns the symmetric
    contrastive loss across the ``2B`` augmented views.

    Reference:
        Chen et al., "A Simple Framework for Contrastive Learning of
        Visual Representations", ICML 2020, Eq. (1).
    """

    def __init__(self, temperature: float = 0.5) -> None:
        super().__init__()
        if temperature <= 0:
            raise ValueError("temperature must be > 0")
        self.temperature = temperature

    def forward(self, z1: Tensor, z2: Tensor) -> Tensor:
        if z1.shape != z2.shape:
            raise ValueError(f"z1 {z1.shape} != z2 {z2.shape}")
        if z1.ndim != 2:
            raise ValueError(f"expected (B, D) tensors, got shape {z1.shape}")

        z1 = F.normalize(z1, dim=1)
        z2 = F.normalize(z2, dim=1)
        z = torch.cat([z1, z2], dim=0)            # (2B, D)
        B = z1.size(0)

        # Cosine similarity matrix (already on unit sphere).
        sim = (z @ z.t()) / self.temperature        # (2B, 2B)

        # Mask: remove self-similarity.
        mask_self = torch.eye(2 * B, dtype=torch.bool, device=z.device)
        sim = sim.masked_fill(mask_self, float("-inf"))

        # Positives live on the off-diagonal block anti-diagonal:
        #   i in [0, B)        <->   i + B
        #   i in [B, 2B)       <->   i - B
        targets = torch.arange(2 * B, device=z.device)
        targets = (targets + B) % (2 * B)

        return F.cross_entropy(sim, targets)


# ─────────────────────────── MoCo-v3 queue ───────────────────────────


class MoCoInfoNCEQueue(nn.Module):
    """MoCo-v1/v2 style queue.

    Holds a FIFO queue of negative keys with shape ``(K, D)``.  During
    ``forward`` the caller passes ``query`` (B, D) and ``positive_key``
    (B, D) — positive matches the query index-wise, negatives come from
    the queue.  Negative entries are detached, so the gradient only
    flows through ``query``.

    Usage sketch:

        queue = MoCoInfoNCEQueue(dim=128, K=4096, T=0.2)
        # inside training step:
        # positive: same image, different augmentation, fed through
        #          the target (momentum) encoder.
        # negative: K entries pulled from the queue.
        loss = queue(query=q, positive_key=k_pos)

    Reference:
        He et al., "Momentum Contrast for Unsupervised Visual
        Representation Learning", CVPR 2020, Eq. (1).
    """

    def __init__(
        self,
        dim: int,
        K: int = 4096,
        T: float = 0.2,
        use_predictor: bool = True,
        predictor_hidden: int = 512,
    ) -> None:
        super().__init__()
        self.K = K
        self.T = T
        self.dim = dim

        # FIFO queue: stored as a tensor for indexing speed; we wrap
        # it in a deque-like PyTorch tensor using a circular write ptr.
        self.register_buffer("queue", F.normalize(torch.randn(K, dim), dim=1))
        self.register_buffer("queue_ptr", torch.zeros(1, dtype=torch.long))

        if use_predictor:
            # MoCo-v3 style: predictor MLP on the query side only.
            # Default hidden dim follows Chen et al., 2021.
            self.predictor = nn.Sequential(
                nn.Linear(dim, predictor_hidden),
                nn.GELU(),
                nn.Linear(predictor_hidden, dim),
            )
        else:
            self.predictor = nn.Identity()

    @torch.no_grad()
    def _dequeue_and_enqueue(self, keys: Tensor) -> None:
        """Replace the oldest ``keys.size(0)`` queue entries with new keys."""
        keys = keys.detach()
        batch_size = keys.size(0)
        ptr = int(self.queue_ptr.item())
        if ptr + batch_size <= self.K:
            self.queue[ptr : ptr + batch_size] = keys
        else:
            # Wrap around.
            first = self.K - ptr
            self.queue[ptr:] = keys[:first]
            self.queue[: batch_size - first] = keys[first:]
        self.queue_ptr[0] = (ptr + batch_size) % self.K

    def forward(self, query: Tensor, positive_key: Tensor) -> Tensor:
        # MoCo-v3 predictor on the query side.
        q = F.normalize(self.predictor(query), dim=1)
        with torch.no_grad():
            k = F.normalize(positive_key, dim=1)

        # Logits: (B, 1) positives + (B, K) negatives.
        l_pos = (q * k).sum(dim=1, keepdim=True)              # (B, 1)
        l_neg = (q @ self.queue.t())                          # (B, K)
        logits = torch.cat([l_pos, l_neg], dim=1) / self.T    # (B, K+1)

        labels = torch.zeros(q.size(0), dtype=torch.long, device=q.device)
        loss = F.cross_entropy(logits, labels)

        # Refresh the queue with the new positive keys.
        self._dequeue_and_enqueue(k)
        return loss


__all__ = ["SimCLRLoss", "MoCoInfoNCEQueue"]