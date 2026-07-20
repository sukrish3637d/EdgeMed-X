"""Vision Transformer building blocks.

Pure-PyTorch re-implementation of the canonical ViT blocks
(see `Dosovitskiy et al., "An Image is Worth 16x16 Words", ICLR 2021`).

The goal is to keep these blocks small, well-typed and importable on CPU
so they can be unit-tested without external dependencies.

What lives here:
    * PatchEmbed       - Conv2d-based patch projection (4D tensor -> 3D tokens).
    * MLP              - Transformer FFN with GELU.
    * Block            - Pre-norm attention + MLP residual stack.
    * sinusoidal_2d_pos_embed - 2D sin-cos positional embedding (used by MAE,
                                DINO, MoCo-v3; not the learned 1D positional
                                embedding used by vanilla ViT).

What does NOT live here:
    * The classification head (it's a single Linear layer; see timm).
    * The patch-recovery / decoder path (that's MAE in `toolbox/ssl/mae.py`).
"""

from __future__ import annotations

import math

import torch
from torch import Tensor, nn


class PatchEmbed(nn.Module):
    """Split an image into patches and embed them.

    Uses a single Conv2d with kernel_size == stride == patch_size.  This is
    the standard ViT patchifier and is mathematically equivalent to
    ``unfold + linear``.
    """

    def __init__(
        self,
        img_size: int = 224,
        patch_size: int = 16,
        in_chans: int = 3,
        embed_dim: int = 768,
    ) -> None:
        super().__init__()
        if img_size % patch_size != 0:
            raise ValueError(f"img_size={img_size} not divisible by patch_size={patch_size}")
        self.img_size = img_size
        self.patch_size = patch_size
        self.grid_size = img_size // patch_size
        self.num_patches = self.grid_size * self.grid_size
        self.proj = nn.Conv2d(in_chans, embed_dim, kernel_size=patch_size, stride=patch_size)

    def forward(self, x: Tensor) -> Tensor:
        """Return (B, N, D) tokens where N = (H/patch)*(W/patch)."""
        x = self.proj(x)  # (B, D, H/p, W/p)
        x = x.flatten(2).transpose(1, 2)  # (B, N, D)
        return x


class MLP(nn.Module):
    """Transformer FFN.  Two linear layers with GELU between them."""

    def __init__(self, dim: int, hidden_dim: int, drop: float = 0.0) -> None:
        super().__init__()
        self.fc1 = nn.Linear(dim, hidden_dim)
        self.act = nn.GELU()
        self.fc2 = nn.Linear(hidden_dim, dim)
        self.drop = nn.Dropout(drop)

    def forward(self, x: Tensor) -> Tensor:
        x = self.fc1(x)
        x = self.act(x)
        x = self.drop(x)
        x = self.fc2(x)
        x = self.drop(x)
        return x


class Block(nn.Module):
    """Pre-norm Transformer encoder block.

    MSA sub-layer uses a learned scaling factor (the "LayerScale" trick
    from Touvron et al., 2021) so the residual update at init is small.
    """

    def __init__(
        self,
        dim: int,
        num_heads: int,
        mlp_ratio: float = 4.0,
        qkv_bias: bool = True,
        drop: float = 0.0,
        attn_drop: float = 0.0,
        init_values: float | None = None,  # LayerScale gamma init
    ) -> None:
        super().__init__()
        self.norm1 = nn.LayerNorm(dim)
        self.attn = nn.MultiheadAttention(
            embed_dim=dim,
            num_heads=num_heads,
            bias=qkv_bias,
            dropout=attn_drop,
            batch_first=True,
        )
        self.ls1 = nn.Parameter(init_values * torch.ones(dim)) if init_values else None
        self.norm2 = nn.LayerNorm(dim)
        self.mlp = MLP(dim, int(dim * mlp_ratio), drop=drop)
        self.ls2 = nn.Parameter(init_values * torch.ones(dim)) if init_values else None

    def forward(self, x: Tensor) -> Tensor:
        # Self-attention with pre-norm residual.
        y, _ = self.attn(self.norm1(x), self.norm1(x), self.norm1(x), need_weights=False)
        if self.ls1 is not None:
            y = self.ls1 * y
        x = x + y
        # FFN with pre-norm residual.
        y = self.mlp(self.norm2(x))
        if self.ls2 is not None:
            y = self.ls2 * y
        x = x + y
        return x


def sinusoidal_2d_pos_embed(
    embed_dim: int,
    grid_size: int,
    cls_token: bool = False,
) -> Tensor:
    """Fixed 2D sin-cos positional embedding.

    Mirrors the helper used by MAE / DINO / MoCo-v3.  Returns a tensor of
    shape ``(grid_size**2 [+ 1], embed_dim)``.  When ``cls_token`` is True
    the first row is zeros (the cls token is appended at runtime).

    Reference:
        https://github.com/facebookresearch/dino/blob/main/utils.py#L68
    """
    grid_h = torch.arange(grid_size, dtype=torch.float32)
    grid_w = torch.arange(grid_size, dtype=torch.float32)
    grid = torch.meshgrid(grid_w, grid_h, indexing="xy")  # (2, gs, gs)
    grid = torch.stack(grid, dim=0)  # (2, gs, gs)
    grid = grid.reshape(2, 1, grid_size, grid_size)

    def _get_sincos_pos_embed_from_grid(embed_dim: int, grid_: Tensor) -> Tensor:
        assert embed_dim % 2 == 0, "embed_dim must be even for 2D sin-cos"
        emb_h = _get_1d_sincos_pos_embed_from_grid(embed_dim // 2, grid_[0])
        emb_w = _get_1d_sincos_pos_embed_from_grid(embed_dim // 2, grid_[1])
        return torch.cat([emb_h, emb_w], dim=1)  # (gs*gs, D)

    emb = _get_sincos_pos_embed_from_grid(embed_dim, grid)
    if cls_token:
        emb = torch.cat([torch.zeros(1, embed_dim), emb], dim=0)
    return emb


def _get_1d_sincos_pos_embed_from_grid(embed_dim: int, pos: Tensor) -> Tensor:
    """1D sin-cos positional embedding.  Half on sin, half on cos."""
    assert embed_dim % 2 == 0
    omega = torch.arange(embed_dim // 2, dtype=torch.float32)
    omega /= embed_dim / 2.0
    omega = 1.0 / (10000 ** omega)  # (D/2,)

    pos = pos.reshape(-1)  # (M,)
    out = torch.einsum("m,d->md", pos, omega)  # (M, D/2)

    emb_sin = torch.sin(out)
    emb_cos = torch.cos(out)
    emb = torch.cat([emb_sin, emb_cos], dim=1)  # (M, D)
    return emb


__all__ = ["PatchEmbed", "MLP", "Block", "sinusoidal_2d_pos_embed"]