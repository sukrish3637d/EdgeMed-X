# An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale

**Authors:** Alexey Dosovitskiy, Lucas Beyer, Alexander Kolesnikov, Dirk Weissenborn, Xiaohua Zhai, Thomas Unterthiner, Mostafa Dehghani, Matthias Minderer, Georg Heigold, Sylvain Gelly, Jakob Uszkoreit, Neil Houlsby
**Year:** 2021 (paper appeared at ICLR 2021; arXiv:2010.11929 Oct 2020)
**Venue:** ICLR 2021
**Topic folder:** `transformers`
**Subtopic:** `vision_transformer_vit`
**BibTeX key:** `dosovitskiy2021vit`
**Date you read it:** 2026-07-20
**Time spent:** ~30 min (skim; previously read carefully)
**Reading depth:** standard

**One-line TL;DR:**
> Splits an image into 16×16 patches, treats each patch as a "token" (with positional embedding), and runs a *vanilla* transformer encoder; matches or beats CNN baselines only when pretrained on ≥ 14 M images (JFT-300M or ImageNet-21k).

---

## 1. Problem & motivation
- Show that a *pure* attention-based architecture (no convolutions) can match CNNs on image classification — provided enough pretraining data.
- Tested the hypothesis that CNN inductive biases (translation equivariance, locality) are *replaceable* by scale.

## 2. Method
- Patchify image: `H × W × 3 → (HW/16²) tokens × 768`.
- Add a learned `[CLS]` token + 1-D positional embeddings.
- Run a standard transformer encoder (L layers, hidden D, heads H) on the token sequence.
- MLP head on `[CLS]` for classification.
- Variants: ViT-B (86 M params), ViT-L (307 M), ViT-H (632 M).

## 3. Data
- Pretraining: ImageNet-1k, ImageNet-21k (14 M), JFT-300M (303 M).
- Fine-tuning: ImageNet-1k, CIFAR-10/100, VTAB (19 tasks).

## 4. Results
| Metric (their number) | Value | on dataset | notes |
|---|---|---|---|
| ViT-L/16 (JFT-300M pretrain) | 87.76 % Top-1 | ImageNet | matched BiT-L (ResNet152x4) |
| ViT-H/14 (JFT-300M pretrain) | 88.55 % Top-1 | ImageNet | +0.5 % over BiT, + 2.5× compute |
| ViT-B/16 (ImageNet-21k pretrain) | 84.15 % Top-1 | ImageNet | better than ResNet152x4 (83.5 %) at same pretrain |
| ViT-B/16 (ImageNet only, no large pretrain) | 77.9 % | ImageNet | *underperformed* ResNet50 (79.0 %) — they report this honestly |
| ViT-L (ImageNet-21k pretrain) | 94.55 % / 96.54 % | CIFAR-10 / CIFAR-100 | matches BiT |

## 5. Strengths *(what I should borrow)*
1. **Pretraining matters more than architecture.** Headline lesson: ViT is competitive *iff* we can pretrain on ≥ 14 M images. This is exactly why SSL (SimCLR/MoCo/DINO) matters for our RQ2 — those are the methods that unlock ViT on smaller labelled sets.
2. **Patch tokens interface cleanly with our superpixel-graph branch (RQ3):** superpixel graph nodes can be derived from patch embeddings directly. Reduces engineering to add GNN head.
3. **Released weights via timm and official Google repo.** Easy to drop in.

## 6. Weaknesses / failure modes
1. **Data-hungry.** Without huge pretraining, ViT-B underperforms ResNet-50 by ~ 1 pt. Medical datasets (10 k images for ISIC) are *vastly* smaller than ImageNet-21k, so a vanilla ViT trained from scratch will not match a CNN baseline in our setting.
2. **Quadratic attention in #patches** — at 224² with 16-px patches we have 196 tokens (fine), but at 384² we have 576 and 1024² → 4096 (becomes a problem; windowed attention fixes this — see Swin paper).
3. **No translation equivariance baked in.** On small datasets ViT can be brittle to shifts/rotations unless heavy augmentation is used.
4. **Edge deployment cost:** ViT-B is ~ 86 M params × 4 B = ~ 344 MB FP32 → must quantise to fit in our 25 MB / 12 MB targets.

## 7. Reproduction feasibility
- Public code (official Google), `timm` weights.
- Wall-clock on RTX-3090: ViT-B/16 from-scratch on ImageNet-1k ≈ 30 GPU-days (NOT what we'll do).
- Wall-clock for fine-tune from ImageNet-21k weights on ISIC-2018 (10 k imgs) ≈ 1.5–2 h. ✓ Within budget.

## 8. Direct quotes worth keeping
> "Transformers lack some of the inductive biases inherent to CNNs, such as translation equivariance and locality, and therefore do not generalize well when trained on insufficient amounts of data." — *§4.4*
> "The Vision Transformer … is the most direct application of the standard Transformer to images, with as few modifications as possible." — *Abstract*

## 9. Idea(s) for EdgeMed-X
1. **RQ1 backbone sweep:** include ViT-B/16 (pretrained on ImageNet-21k) alongside ResNet/EffNet/Swin — gives the "non-local" baseline.
2. **RQ2 SSL:** the ViT paper itself shows that SSL closes the small-data gap. Our RQ2 sweep (SimCLR/MoCo/DINO pretrain → ViT-B fine-tune on 1 k labelled subset) is *exactly* the testable follow-up.
3. **RQ3 graph branch:** superpixel-graph nodes can be built from intermediate ViT patch tokens — clean integration.
4. **RQ4 edge budget:** ViT-B is the *unfavorable* edge case; the slope of the size-vs-AUC curve will show where attention becomes prohibitive.

## 10. Cross-references
- Connects to paper(s) in our spreadsheet: `[3]` (Swin — local-window fix for quadratic attention), `[4]` (SimCLR — pretraining trick that makes ViT viable), `[5]` (MoCo-v2 — alternative pretraining), `[2]` (EfficientNet — efficiency comparison), `[6]` (DINO — ViT-compatible SSL)
- Topic folders related: `ssl`, `gnn`, `edge_ai`
- Affects RQ: **RQ1, RQ2, RQ3, RQ4** (i.e. the entire architecture axis of the project)