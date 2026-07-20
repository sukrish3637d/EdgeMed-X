# Training data-efficient image transformers & distillation through attention

**Authors:** Hugo Touvron, Matthieu Cord, Matthijs Douze, Francisco Massa, Alexandre Sablayrolles, Hervé Jégou
**Year:** 2021 (appeared at ICML 2021; arXiv:2012.12877 Dec 2020)
**Venue:** ICML 2021
**Topic folder:** `transformers`
**Subtopic:** `data_efficient_transformer_distillation`
**BibTeX key:** `touvron2021deit`
**Date you read it:** 2026-07-20
**Time spent:** ~30 min (skim; previously read carefully)
**Reading depth:** standard

**One-line TL;DR:**
> Adds a *distillation token* to ViT so a strong CNN teacher (RegNet) can supervise a pure-transformer student, making ImageNet-1k training competitive without JFT-scale pretraining — DeiT-S 79.8 %, DeiT-B 81.8 % (single 224² crop, no extra data).

---

## 1. Problem & motivation
- ViT only works at scale; on ImageNet-1k alone it underperforms CNNs.
- Question: can a transformer learn ImageNet from scratch on a single GPU in a few days?
- Goal: a *training recipe* (not a new architecture) that makes transformers practical on data sets the size of ImageNet-1k.

## 2. Method
- Same backbone as ViT (patchify → L transformer layers → `[CLS]` head).
- Add a second learned token, the **distillation token**, that interacts with patch tokens via attention and is supervised by a teacher.
- Two distillation modes:
  - **Hard-label distillation** (default): CE loss on teacher's *argmax*; student mimics the *decision*, not the soft distribution.
  - **Soft-label distillation**: KL divergence on teacher's softmax logits.
- Strong default teacher: **RegNetY-16GF** (84 M params, 82.6 % ImageNet top-1) — outperforms distillation from a larger ViT-B teacher.
- Augmentation: RandAugment, Mixup, CutMix, random erasing, stochastic depth.
- Variants reported: DeiT-Ti (5 M), DeiT-S (22 M), DeiT-B (86 M).

## 3. Data
- Pretraining: ImageNet-1k only (no JFT).
- Optional transfer: ImageNet-Real, CIFAR-10/100, Flowers, Cars.
- Distillation teacher: RegNetY-16GF pretrained on ImageNet-1k.

## 4. Results
| Metric (their number) | Value | on dataset | notes |
|---|---|---|---|
| DeiT-Ti | 72.2 % Top-1 | ImageNet-1k | 5 M params, comparable to ResNet-18 |
| DeiT-S | 79.8 % Top-1 | ImageNet-1k | 22 M params, beats EfficientNet-B0 at same size |
| DeiT-B | 81.8 % Top-1 | ImageNet-1k | 86 M params, ~ ViT-B/16 with IN-21k pretrain |
| DeiT-B ↑ 384² (fine-tune) | 83.1 % Top-1 | ImageNet-1k | 384² fine-tune, single crop |
| DeiT-B distilled (Conv teacher) | 82.8 % / 84.5 % (hard/soft) | ImageNet-1k | +1.0 / +2.7 over baseline DeiT-B |
| DeiT-B distilled (RegNetY-16GF) | 83.0 % / 84.4 % | ImageNet-1k | best distillation teacher in their ablations |

## 5. Strengths *(what I should borrow)*
1. **No JFT needed.** DeiT makes a transformer backbone *practical* on the data scale we actually have (ISIC, CP-AnemiC). The distillation token is a 1-line addition to standard ViT blocks — clean to implement in `toolbox/vit/blocks.py`.
2. **Distillation trick generalises.** A CNN teacher (RegNet) beats a transformer teacher (ViT-B), because the student "mimics the inductive bias of the teacher". This is a knob we can use in *any* future medical-imaging fine-tune.
3. **Strong augmentation recipe transfers.** RandAugment + Mixup + CutMix + random erasing is the same recipe we already use in `toolbox/cnn` and is now the canonical transformer recipe too — we don't need a separate augmentation pipeline.

## 6. Weaknesses / failure modes
1. **Distillation is a training-time crutch.** The distillation token exists only during training; at inference we drop it and recover a plain ViT-B (so model *size* is unchanged).
2. **Single-crop test numbers are slightly optimistic vs multi-crop.** DeiT-B 81.8 % is single-crop; multi-crop / 384² jumps to ~ 83.1 %.
3. **No native multi-scale features.** Like ViT, DeiT outputs a single 14×14 grid at 224² — for dense prediction (Phase 2 segmentation) we still need PVT or Swin. DeiT is a *classifier* recipe, not a backbone for U-Net-style decoders.
4. **Edge cost:** DeiT-B is ~ 86 M params × 4 B ≈ 344 MB FP32; same edge-budget problem as ViT-B. DeiT-S at 22 M is friendlier (≈ 88 MB FP32 → INT8 ≈ 22 MB).

## 7. Reproduction feasibility
- Public code (official Facebook AI Research), `timm` weights.
- DeiT-S scratch on ImageNet-1k (8 GPUs, 3 days) — matches paper.
- DeiT-B **distilled** scratch on ImageNet-1k (single 8-GPU node, ~ 3 days) — within reach if we need to pretrain later, but we'll fine-tune from `timm` weights for ISIC/CP-AnemiC.
- Fine-tune DeiT-S from IN-1k weights on ISIC-2018 (10 k imgs) ≈ 1 h. ✓ Within budget.

## 8. Direct quotes worth keeping
> "We show that … we can train a transformer on a single GPU in a few days, with no ImageNet-21k pretraining, that yields competitive results." — *Abstract*
> "A CNN teacher … outperforms a transformer teacher. This result is somewhat surprising." — *§5.2*
> "The distillation token is used in the same way as the class token, except that it is targeted by the distillation loss." — *§3.1*

## 9. Idea(s) for EdgeMed-X
1. **RQ1 backbone sweep:** add DeiT-S and DeiT-B as two of the small-data-feasible transformer baselines. Slot them next to Swin-T (which is the multi-scale option) and ViT-B (the JFT-pretrain option). Three transformer rows × three regimes gives a clean Pareto plot.
2. **RQ2 SSL + distillation:** DINO (note 14 to come) works on ViT/DeiT with no labels — combining DINO pretraining *with* distillation on ImageNet-1k might be a strong stack for medical fine-tunes.
3. **RQ3 graph branch:** DeiT uses the same patch-token interface as ViT, so the Phase 3 superpixel-graph idea transfers 1-to-1.
4. **RQ4 edge budget:** DeiT-S (22 M) is the *budget-feasible* transformer. Use it to demonstrate the lower-left corner of the accuracy-vs-MB Pareto front.

## 10. Cross-references
- Connects to paper(s) in our spreadsheet: `[4]` (ViT — same backbone), `[5]` (Swin — multi-scale alternative), `[6]` (SimCLR), `[7]` (MoCo-v2), `[3]` (EfficientNet — efficiency comparator), `[11]` (ConvNeXt — modernized CNN that matches DeiT-B at 224²)
- Topic folders related: `ssl`, `gnn`, `edge_ai`
- Affects RQ: **RQ1, RQ2, RQ3, RQ4**