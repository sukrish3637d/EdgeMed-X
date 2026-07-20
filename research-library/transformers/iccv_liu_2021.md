# Swin Transformer: Hierarchical Vision Transformer using Shifted Windows

**Authors:** Ze Liu, Yutong Lin, Yue Cao, Han Hu, Yixuan Wei, Zheng Zhang, Stephen Lin, Baining Guo
**Year:** 2021
**Venue:** ICCV 2021 (Best Paper)
**Topic folder:** `transformers`
**Subtopic:** `hierarchical_window_attention`
**BibTeX key:** `liu2021swin`
**Date you read it:** 2026-07-20
**Time spent:** ~25 min (skim; previously read carefully)
**Reading depth:** standard

**One-line TL;DR:**
> ViT made *hierarchical* by computing self-attention inside small local windows (and shifting the window grid between layers), giving CNN-like multi-scale features + linear-complexity attention; became the new SOTA backbone for detection/segmentation at publication time.

---

## 1. Problem & motivation
- ViT uses global self-attention → quadratic in #patches, single-scale feature map.
- Detection/segmentation need *multi-scale* features (P2/P3/P4/P5 pyramid) — exactly what CNNs give for free.
- Can we keep transformer's representation power but regain multi-scale + linear cost?

## 2. Method
- **Patch merging** between stages halves resolution and doubles channels (like CNN strided conv + channel up) → produces 4×4 / 8×8 / 16×16 / 32×32 feature maps.
- **Windowed self-attention (W-MSA):** attention is computed inside non-overlapping 7×7 local windows — cost goes from `O(N²·C)` (global) to `O(N·C)` (linear in #tokens).
- **Shifted window (SW-MSA):** offsets the window grid by `⌊M/2⌋` pixels in alternate layers to allow cross-window information flow (no extra params, no extra cost).
- Variants: Swin-T (28 M), Swin-S (50 M), Swin-B (88 M), Swin-V2 (3 B).

## 3. Data
- ImageNet-1k (classification).
- COCO 2017 (detection), ADE-20k (segmentation) — for downstream task evaluation.

## 4. Results
| Metric (their number) | Value | on dataset | notes |
|---|---|---|---|
| Swin-T (ImageNet-1k) | 81.3 % Top-1 | ImageNet | +1.3 over DeiT-S at same FLOPs |
| Swin-B (ImageNet-22k → 1k) | 86.4 % Top-1 | ImageNet | matched ViT-L at ⅔ the params |
| Swin-T (UperNet seg head) | 44.5 mIoU | ADE-20k | +4 over DeiT-S |
| Swin-T (Mask R-CNN) | 46.0 APbox / 41.6 APmask | COCO | first transformer to clearly beat CNN detectors at this scale |

## 5. Strengths *(what I should borrow)*
1. **Hierarchical features are plug-in compatible with our existing U-Net / FPN segmentation head (RQ1, Phase 2).** The encoder-pretraining / decoder-attachment pattern we already use for ResNet + U-Net transfers 1-to-1 to Swin.
2. **Linear-cost attention makes 384² / 512² inputs practical** — matters when we feed full-resolution ISIC images (typically 1024×1024 native) into the backbone.
3. **Window shifting is a tiny engineering trick with huge downstream benefit.** Worth studying for any of our own custom architectures.
4. **Released weights via timm.** Swin-T + Swin-S are within our edge budget after INT8 quantisation (the windowed attention has regular memory access patterns that quantise cleanly).

## 6. Weaknesses / failure modes
1. **Window size M is fixed at 7×7 in their default configs** — at very large input resolutions the windows no longer cover diverse semantics. Swin-V2 paper introduces scaled cosine attention to mitigate.
2. **Relative-position bias** is a learned bias table per resolution. If we change input size, the table needs interpolating (annoying but doable).
3. **No free lunch on small data.** Swin-T still beats ResNet-50 cleanly only with ImageNet-1k pretraining. For ISIC fine-tune from ImageNet weights, expect a similar delta to ViT-B.
4. **Edge-budget notes:** Swin-T FP32 ≈ 110 MB; INT8 ≈ 28 MB. Right at the edge of our 25 MB FP32 / 12 MB INT8 budget. May need Swin-Nano or aggressive weight-pruning.

## 7. Reproduction feasibility
- Public code (Microsoft official), `timm` weights.
- Wall-clock on RTX-3090: Swin-T ImageNet-1k from-scratch ≈ 70 GPU-days (NOT what we'll do).
- Wall-clock for ImageNet-pretrained Swin-T fine-tune on ISIC-2018 (10 k imgs) ≈ 2 h. ✓ Within budget.

## 8. Direct quotes worth keeping
> "The key design element is the *shift of the window partition* between consecutive self-attention layers." — *§3.2*
> "Swin Transformer … produces hierarchical feature representations … its computation complexity is linear in input image size." — *§1*

## 9. Idea(s) for EdgeMed-X
1. **RQ1 backbone sweep:** include Swin-T (28 M) and Swin-S (50 M) as the "hierarchical-attention" baselines. Compare head-to-head with EfficientNet-B3 (which has similar FLOPs).
2. **RQ2 SSL:** Swin-T is the natural backbone for DINO/MoCo-v3 because the multi-scale features are useful for downstream segmentation. Run our SSL sweep with Swin-T.
3. **RQ3 graph branch:** the 4 hierarchical stages give us 4 natural scales at which to build superpixel graphs. Pick stage-3 (16×16) for our GNN branch (matches ConvNeXt design space).
4. **RQ4 edge budget:** measure INT8 drop of Swin-T vs Swin-S vs EfficientNet-B0 on a Raspberry Pi 4 / Pixel-7 emulator. Likely result: EffNet wins at < 25 MB, Swin wins at > 25 MB.

## 10. Cross-references
- Connects to paper(s) in our spreadsheet: `[3]` (ViT — what Swin improves on), `[2]` (EfficientNet — efficiency competitor), `[5]` (MoCo-v2 — pretraining for Swin), `[6]` (DINO — ViT/Swin-compatible SSL)
- Topic folders related: `ssl`, `segmentation`, `gnn`
- Affects RQ: **RQ1, RQ2, RQ3, RQ4**