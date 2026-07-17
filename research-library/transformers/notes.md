# Transformers (Vision) — Research Library

> Phase -1 topic scaffold for **Phase 6 (ViT / Swin / DeiT)** literature.

## Reading order
1. Dosovitskiy 2020 — *An Image is Worth 16x16 Words* — the original ViT.
2. Liu 2021 — *Swin Transformer* — hierarchical shifted windows.
3. Touvron 2021 — *DeiT* — data-efficient image transformers.
4. Wang 2021 — *Pyramid Vision Transformer* — CNN-friendly variant.
5. Liu 2022 — *ConvNeXt* — "pure-conv that beats Swin" (counter-baseline).
6. Khan 2022 — *Transformers in Vision: A Survey*.

## Key ideas to internalise
- **Patchification** — split image into 16×16 tokens.
- **Position embedding** — learnable vs sinusoidal vs relative.
- **Windowed attention** — Swin's O(n) trick.
- **Class token vs global avg pool** — architectural choice.
- **Inductive bias** — ViT has very little; CNNs bake translation-equivariance in.

## Phase 6 deliverable
A 3-table comparison: ViT-S/16, Swin-T, DeiT-S on ISIC 2018. Same optimizer, same epochs, same aug.

## Status

_(filled by Phase 0)_