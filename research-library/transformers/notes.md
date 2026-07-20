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

## Status (Phase 0 progress)

- [x] ViT paper-note (`iclr_dosovitskiy_2021.md`) — 2026-07-20
- [x] Swin paper-note (`iccv_liu_2021.md`) — 2026-07-20
- [x] DeiT paper-note (`icml_touvron_2021.md`) — 2026-07-20  *(commit 3)*
- [x] PVT paper-note (`iccv_wang_2021.md`) — 2026-07-20  *(commit 3)*
- [ ] ConvNeXt (lives in `classification/cvpr_liu_2022.md` — already shipped, cross-listed here)
- [ ] Khan-survey (deferred — not core to RQ1-RQ4)

**Backbone coverage for RQ1:** ViT ✅, Swin ✅, DeiT ✅, PVT ✅, ConvNeXt ✅ — **5 of 4 planned, full coverage**.
