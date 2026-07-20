# Pyramid Vision Transformer: A Versatile Backbone for Dense Prediction without Convolutions

**Authors:** Wenhai Wang, Enze Xie, Xiang Li, Deng-Ping Fan, Kaitao Song, Ding Liang, Tong Lu, Ping Luo, Ling Shao
**Year:** 2021 (appeared at ICCV 2021; arXiv:2102.12122 Feb 2021)
**Venue:** ICCV 2021
**Topic folder:** `transformers`
**Subtopic:** `pyramid_vision_transformer`
**BibTeX key:** `wang2021pvt`
**Date you read it:** 2026-07-20
**Time spent:** ~25 min (skim)
**Reading depth:** standard

**One-line TL;DR:**
> A transformer with **multi-scale (pyramidal) feature maps** and **spatial-reduction attention** — the first pure-attention backbone that plugs into FPN/U-Net decoders for detection and segmentation without convolutional feature pyramids.

---

## 1. Problem & motivation
- ViT outputs a *single* low-resolution feature map (14×14 at 224²) — fine for classification, useless for dense prediction (detection, segmentation).
- CNN backbones (ResNet, EffNet) produce a **pyramid** of feature maps (stride 4, 8, 16, 32) that FPN/U-Net decoders consume directly.
- Question: can a pure-transformer backbone emit the same multi-scale pyramid?

## 2. Method
- Patch size grows with stage: 4 → 2 → 2 → 2 (so spatial resolution halves each stage, channel count doubles).
- Four stages → feature maps at strides {4, 8, 16, 32} with channels {64, 128, 320, 512} — *exactly* the ResNet FPN shape.
- **Spatial-Reduction Attention (SRA):** in early stages, attention keys/values are pooled down by a factor R (default 8 → 4 → 2 → 1 across stages) before the dot-product. This is the engineering trick that makes PVT feasible: complexity is `O(R² · HW / R² · HW / R²)` ≈ linear in image area for large R, vs quadratic for vanilla ViT attention.
- Variants reported: PVT-Tiny (13 M), PVT-Small (24 M), PVT-Medium (44 M), PVT-Large (61 M).

## 3. Data
- Pretraining: ImageNet-1k.
- Downstream: COCO (object detection, instance segmentation), ADE20K (semantic segmentation), Pascal VOC, Cityscapes.
- Detection head: RetinaNet, Mask R-CNN, DETR-style.

## 4. Results
| Metric (their number) | Value | on dataset | notes |
|---|---|---|---|
| PVT-Tiny | 75.1 % Top-1 | ImageNet-1k | 13 M params — first transformer to match ResNet-50 at this size |
| PVT-Small | 79.8 % Top-1 | ImageNet-1k | 24 M params, ≈ DeiT-S |
| PVT-Medium | 81.2 % Top-1 | ImageNet-1k | 44 M params |
| PVT-Large | 81.7 % Top-1 | ImageNet-1k | 61 M params |
| PVT-Small + RetinaNet | 40.4 APbox | COCO val2017 | beats ResNet-50 RetinaNet (36.3) by +4.1 AP |
| PVT-Tiny + FPN | 35.7 APbox | COCO val2017 | first sub-20M transformer detector |
| PVT-Small + UPerNet | 42.0 mIoU | ADE20K | first transformer > ResNet-101 (38.0) on ADE20K |

## 5. Strengths *(what I should borrow)*
1. **Pyramidal features = drop-in CNN replacement.** The Phase 2 segmentation decoder (`toolbox/segmentation/unet.py`) expects a 4-stage FPN-like pyramid. PVT plugs in with a 5-line adapter. No decoder rewrite needed.
2. **Spatial-reduction attention is a clean, parameter-efficient trick.** Easy to add as a second attention variant in `toolbox/vit/blocks.py`.
3. **Detection-friendly.** If Phase 12/13 wants lesion *localisation* (not just classification), PVT + a lightweight head is the obvious backbone.
4. **Compatible with SSL.** Patch tokens are patch tokens — SimCLR / MoCo / DINO recipes all transfer (with the caveat that augmentation needs to be pyramid-aware, which most modern SSL libraries handle).

## 6. Weaknesses / failure modes
1. **Spatial-reduction attention is *not* equivalent to shifted windows (Swin).** SRA still attends globally (after pooling), so it loses some locality that Swin recovers. Swin-T beats PVT-S at similar FLOPs on COCO.
2. **No built-in shifted-window mechanism** → needs *positional encodings* learned per-resolution. Fine-tuning at non-standard resolutions requires interpolation of positional embeddings (same problem as ViT-B/16 at 384²).
3. **PVT-Tiny at 13 M is the only sub-20 M option.** Most variants (S/M/L) are larger than DeiT-S, which hurts our edge-budget argument.
4. **Edge cost:** PVT-S 24 M ≈ 96 MB FP32; PVT-T 13 M ≈ 52 MB FP32. Less friendly than EfficientNet-B0 but more friendly than ViT-B.

## 7. Reproduction feasibility
- Public code (official), `timm` weights, and SMP-compatible implementations.
- PVT-Tiny scratch on ImageNet-1k ≈ 2 GPU-days; PVT-Small ≈ 3 GPU-days.
- Fine-tune PVT-Tiny from IN-1k weights on ISIC-2018 (10 k imgs) ≈ 1.5 h. ✓ Within budget.
- For Phase 2 segmentation: SMP-style PVT-Tiny + U-Net head on ISIC ≈ 4–6 h. ✓ Within budget.

## 8. Direct quotes worth keeping
> "PVT produces multi-scale feature maps, like a CNN backbone, while keeping the advantages of transformers." — *Abstract*
> "Spatial-Reduction Attention (SRA) reduces the computational/memory cost to linear complexity with respect to the image size." — *§3.2*
> "We hope PVT will serve as a useful backbone for pixel-level prediction, not just image classification." — *§1*

## 9. Idea(s) for EdgeMed-X
1. **RQ1 backbone sweep:** add PVT-Tiny + PVT-Small as the *dense-prediction-friendly* transformer baselines. Pair PVT-Small with Swin-S for the "transformer with multi-scale features" axis.
2. **RQ2 SSL:** SimCLR / MoCo on PVT-Tiny should "just work" — patch tokens are patch tokens. Worth verifying in Phase 4.
3. **Phase 2 segmentation decoder:** PVT-Tiny + U-Net (or SMP) is our likely *backbone upgrade* from U-Net-on-PVC. Use this combo on ISIC 2018.
4. **RQ4 edge budget:** PVT-Tiny at 13 M is borderline for 25 MB / 12 MB INT8 targets; PVT-Small at 24 M is over budget after quantisation. Useful as a "transformer vs CNN at same MB" data point.

## 10. Cross-references
- Connects to paper(s) in our spreadsheet: `[4]` (ViT — non-pyramidal ancestor), `[5]` (Swin — alternative pyramid via shifted windows), `[12]` (DeiT — non-pyramidal classifier recipe), `[3]` (EfficientNet — CNN pyramid comparator), `[11]` (ConvNeXt — modernized CNN pyramid that matches PVT-S at same FLOPs)
- Topic folders related: `segmentation`, `ssl`, `edge_ai`
- Affects RQ: **RQ1, RQ4, plus Phase 2 (segmentation)** — first transformer that affects a non-RQ-decision