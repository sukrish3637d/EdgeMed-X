# Emerging Properties in Self-Supervised Vision Transformers

**Authors:** Caron, Mathilde and Touvron, Hugo and Misra, Ishan and Jegou, Herve and Mairal, Julien and Bojanowski, Piotr and Joulin, Armand
**Year:** 2021
**Venue:** ICCV (International Conference on Computer Vision)
**Topic folder:** `ssl`
**Subtopic:** `dino_self_distillation`
**BibTeX key:** `caron2021dino`
**Date you read it:** 2026-07-28
**Time spent:** ~ 25 minutes
**Reading depth:** standard

**One-line TL;DR:**
> A self-distillation SSL method with no negatives and no momentum encoder: a student ViT predicts the softmax of a teacher ViT (EMA of student weights); ViT features self-organise into clean semantic segmentations of the input without any supervised labels.

---

## 1. Problem & motivation *(why this paper exists)*
- BYOL (paper-note `[14]`) shows that negative-free SSL works for CNNs but its collapse-avoidance is not theoretically rigorous; the community wants a simpler, more general recipe that also works with ViTs.
- ViTs are notoriously hard to train from scratch on small labelled data (paper-note `[4]`); if SSL can produce strong ViT features, fine-tuning them on small labelled sets becomes cheap.
- The paper also reports an *emerging property*: ViT attention maps self-organise into scene-segmentation-like masks without ever being trained to segment — interesting for medical XAI.

## 2. Method *(what they actually do)*
- **Two networks:** a student `g_s` and a teacher `g_t`, both ViT (or ResNet); same architecture with different weights.
- **Different views:** two multi-crop strategy — 2 global views (≥ 224²) passed through student + teacher, plus several local views (96²) passed only through student. Asymmetric so teacher sees only "summary" crops.
- **Loss:** cross-entropy between student softmax (with temperature τ_s) and teacher softmax (with temperature τ_t). Centring prevents collapse (subtract mean over batch), sharpening via low τ_t prevents uniform output.
- **Teacher update:** teacher weights are an EMA of student weights — no backprop through teacher; momentum updated with cosine schedule from 0.996 → 1.0.
- **Multi-crop:** local crops encourage local-to-global correspondence learning.
- Trained on ImageNet-1k (no labels) for 300–800 epochs depending on ViT size.

## 3. Data
- **ImageNet-1k** (1.28 M unlabelled images). No labels used for pretraining.
- **k-NN / linear-probe / fine-tune** evaluation on ImageNet val.
- Downstream transfer: COCO detection (47.9 AP), ADE-20k segmentation.

## 4. Results *(only what they actually report)*
| Metric (their number) | Value | on dataset | notes |
|---|---|---|---|
| ViT-B/8 linear-eval Top-1 | 78.3% | ImageNet val | with 300 epochs pretraining |
| ViT-B/8 k-NN classification | 82.8% | ImageNet val | k-NN on features, no fine-tuning |
| ViT-S/16 linear-eval Top-1 | 74.5% | ImageNet val | |
| ViT-B/8 attention-map mIoU | ~ 0.45 | ImageNet val (unsupervised seg) | without ever training on seg labels |
| ResNet-50 linear-eval Top-1 | 75.3% | ImageNet val | comparable to BYOL / SimCLR |

## 5. Strengths *(what I should borrow)*
1. **No negatives, no momentum encoder in the BN sense** — easy to implement on a single 16 GB GPU; toolbox/ssl already has a momentum-encoder wrapper.
2. **ViT-friendly** — the centring + sharpening trick handles ViT's patch-token training instability that broke MoCo-v3 without the patch-projection freeze hack.
3. **k-NN evaluation** is a near-zero-cost sanity check during pretraining; we can monitor representation quality every epoch without fine-tuning.

## 6. Weaknesses / failure modes *(what they admit, and what they don't admit but I see)*
1. **Teacher EMA momentum schedule** is a sensitive hyperparameter — too high → teacher too stale, too low → collapse. Cosine schedule masks the brittleness.
2. **Multi-crop** needs careful view-size matching — naive local crops below 64² collapse.
3. **Small-data regime is untested** (paper trains on ImageNet-1k); we do not know how DINO performs on ~ 2 500 ISIC training images. They flag this as future work.
4. Centring is a per-batch operation — small batch (≤ 32) makes the centring noise dominate and may cause collapse; needs running-mean version for small-batch ISIC pretraining.

## 7. Reproduction feasibility *(can I run this in < 24 GPU-h?)*
- Public code: **Yes** — original `facebookresearch/dino` repo (in our `repositories/dino/`), plus a timm port (`timm.utils.ModelEmaV2`).
- For us: pretrained ViT-S/16 weights are available via timm; pretraining from scratch on ISIC 2018 (~ 2.5 k images) in ~ 6 GPU-h on a single 16 GB GPU (300 epochs, batch 256 with mixed-precision).
- For our purposes we will **not** pretrain from scratch; we will use ImageNet-pretrained DINO checkpoints and fine-tune on ISIC 2018.

## 8. Direct quotes worth keeping
> "We show that the SSL recipe we propose, when applied to a ViT, *automatically* segments the background of images, without using any segmentation supervision." — §1

> "We argue that there is a *rich structure* in the feature space learned by DINO that can be leveraged for free." — §5

## 9. Idea(s) for EdgeMed-X *(be concrete)*
1. **Phase 5 SSL sweep candidate:** add DINO as a *fourth* SSL method alongside SimCLR / MoCo-v3 / BYOL on the ISIC labelled-size sweep (RQ2 1% / 10% / 50% / 100% labels).
2. **Visual explanation hook (RQ4 XAI):** even without supervised fine-tuning, DINO ViT attention maps segment lesions — we can use this as a *pre-trained* explainer for the ISIC classifier in Phase 11, complementary to Grad-CAM.
3. **Small-batch adaptation:** wrap DINO's centring in a running-mean buffer (instead of per-batch mean) so it works at batch 32 on ISIC; add the wrapper to `toolbox/ssl/contrastive.py`.
4. Cite this paper as **[31]** in the literature review (Section 5 — Transformers and SSL for medical imaging).

## 10. Cross-references
- Connects to paper(s) in our spreadsheet: `[6]` SimCLR (the contrastive baseline), `[7]` MoCo-v2 (queue mechanism), `[14]` BYOL (no-negatives precedent), `[32]` MoCo-v3 (ViT-specific SSL), `[4]` ViT (the architecture), `[15]` MAE (masked-token alternative).
- Topic folders related: `transformers/` (uses ViT), `xai/` (attention maps).
- Affects RQ: **RQ2** (SSL sweep — adds non-contrastive + ViT-friendly axis), **RQ4** (XAI artefact — emergent attention map).

---

## After writing this note, append one row to `docs/phase_0/papers.csv`
- Done in Commit 13 (2026-07-28).
