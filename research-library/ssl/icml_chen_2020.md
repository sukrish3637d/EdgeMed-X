# A Simple Framework for Contrastive Learning of Visual Representations (SimCLR)

**Authors:** Ting Chen, Simon Kornblith, Mohammad Norouzi, Geoffrey Hinton
**Year:** 2020
**Venue:** ICML 2020 (also arXiv:2002.05709)
**Topic folder:** `ssl`
**Subtopic:** `contrastive_simclr`
**BibTeX key:** `chen2020simclr`
**Date you read it:** 2026-07-20
**Time spent:** ~25 min (skim; previously read carefully)
**Reading depth:** standard

**One-line TL;DR:**
> A minimal contrastive learning recipe: random crop + color jitter augmentation, a learnable projection head, NT-Xent loss, and *very large* batch sizes (4096–8192); matches supervised pretraining on ImageNet when fine-tuned with only 1 % of labels.

---

## 1. Problem & motivation
- Self-supervised pretraining has historically underperformed supervised pretraining for downstream transfer.
- Can we close the gap with a *simple* method (no memory bank, no clustering, no contrastive architecture tricks)?

## 2. Method
- For each image, draw **two random augmentations** → two views `x_i, x_j`. Pair is positive; everything else in the batch is negative.
- Encoder `f(.)` (ResNet-50) → representation `h_i`.
- Projection head `g(.)` (2-layer MLP) → projection `z_i`. **Only `h` is used at fine-tune; `g` is discarded.**
- Loss: NT-Xent (normalised temperature-scaled cross-entropy) — cosine similarity on `z`, scaled by temperature τ = 0.1.
- Batch size 4096 (across 128 TPUs) for 100 epochs.

## 3. Data
- Pretraining: ImageNet-1k (no labels used).
- Linear evaluation + fine-tune evaluation on ImageNet (1 %, 10 %, 100 % labels subsets), plus transfer to detection / segmentation.

## 4. Results
| Metric (their number) | Value | on dataset | notes |
|---|---|---|---|
| SimCLR (ResNet-50, linear eval) | 69.3 % Top-1 | ImageNet | matched AlexNet supervised baseline |
| SimCLR (ResNet-50, fine-tune, 100 % labels) | 85.5 % Top-1 | ImageNet | +0.6 over supervised ResNet-50 baseline (84.5 %) |
| SimCLR (ResNet-50, fine-tune, 1 % labels) | 63.0 % Top-1 | ImageNet | +10 over supervised 1 % labels (52.5 %) — this is the headline |
| Augmentation study | Color jitter + crop is best combo | ImageNet | +14 over no-aug baseline |
| Projection head ablation | 2-layer MLP head; remove → −4 Top-1 | ImageNet | shows projection head matters |

## 5. Strengths *(what I should borrow)*
1. **The "random crop + color jitter" combination is a free win** that we can immediately add to our Phase 2 supervised training (even without SSL — it improves supervised baselines too).
2. **Projection-head-then-discard is a clean engineering pattern** for any SSL method we implement ourselves.
3. **Released official TF code + a community PyTorch port.** Pretrained ResNet-50 weights available.
4. **Reproducible without exotic infra:** the original needed 128 TPUs; modern reproductions on 8×A100 with batch 1024 reach 67 % Top-1 linear eval (close enough).

## 6. Weaknesses / failure modes
1. **Batch-size hunger:** NT-Xent uses in-batch negatives. Without 4096+ batch, performance degrades sharply (see Fig 4). On a single GPU we're bottlenecked at ~ 512 per GPU.
2. **No memory bank / queue:** unlike MoCo, SimCLR can't reuse negatives across iterations. This is what motivated MoCo (next paper in our batch).
3. **Color-jitter + crop combination is *domain-specific*.** Medical images have less color variance than ImageNet; we should *ablate* which augmentations matter for ISIC histology (likely hue/saturation jitter → minimal effect; random crop / flip → high effect).
4. **Augmentation composition matters more than architecture:** changes in augmentation can move accuracy more than changing the encoder — non-obvious engineering cost.

## 7. Reproduction feasibility
- Public code (official TF), `sthalles/SimCLR` PyTorch port, `lightly` framework wrapper.
- Wall-clock on 4× A100-80GB: ResNet-50 SimCLR, batch 1024, 100 epochs ≈ 18 h. ✓ Within budget for one SSL run.
- Wall-clock for *linear eval* on ImageNet-1k after that ≈ 4 h. Plus fine-tune on ISIC ≈ 2 h.

## 8. Direct quotes worth keeping
> "A linear classifier trained on top of these features … shows that the contrastive task … learns useful representations." — *§3*
> "Composition of data augmentation operations plays a critical role in defining the predictive tasks." — *§4*

## 9. Idea(s) for EdgeMed-X
1. **RQ2 sweep:** include SimCLR + MoCo-v2 + DINO as the three core SSL methods we compare. Use ResNet-50 as the fixed backbone for this sweep (sweep backbones separately in RQ1).
2. **Phase 2 augmentation ablation:** apply SimCLR's aug recipe (color jitter + crop + flip) to supervised baseline *without* SSL — measure delta on ISIC. This de-risks the augmentation choice for all subsequent runs.
3. **Edge-AI angle:** SimCLR pretraining is GPU-heavy but only done once. The deployment cost (RQ4) is unaffected — the savings come at fine-tune time, not pretrain time.
4. **Anemia sub-phase (RQ1/B):** if we end up using ISIC + anemia + an auxiliary unlabelled set, SimCLR is the natural pretraining choice.

## 10. Cross-references
- Connects to paper(s) in our spreadsheet: `[4]` (MoCo-v2 — fixes batch-size problem), `[6]` (DINO — alternative SSL), `[1]`/`[2]` (backbones used here), `[3]` (ViT — shows SSL closes small-data gap)
- Topic folders related: `transformers`, `classification`
- Affects RQ: **RQ2** (primary); RQ1 (backbone choice), RQ4 (deployment cost analysis)