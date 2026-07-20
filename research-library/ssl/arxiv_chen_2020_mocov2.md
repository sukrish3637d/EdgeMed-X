# Improved Baselines with Momentum Contrastive Learning (MoCo-v2)

**Authors:** Xinlei Chen, Haoqi Fan, Ross Girshick, Kaiming He
**Year:** 2020 (arXiv:2003.04297)
**Venue:** arXiv preprint (companion to MoCo-v1 ICCV 2021? — actually arXiv only; *not* a conference paper)
**Topic folder:** `ssl`
**Subtopic:** `contrastive_moco`
**BibTeX key:** `chen2020mocov2`
**Date you read it:** 2026-07-20
**Time spent:** ~20 min (skim; previously read carefully)
**Reading depth:** standard

**One-line TL;DR:**
> Takes MoCo-v1's dictionary + momentum-encoder idea and **adopts two SimCLR tricks** (MLP projection head + stronger color augmentation), reaching 71.1 % linear-eval Top-1 on ImageNet — better than SimCLR (69.3 %) *and* without needing 4 096-sample batches.

---

## 1. Problem & motivation
- MoCo-v1 introduced a *queue* (FIFO dictionary) and a *momentum encoder* so that contrastive negatives could be reused across iterations — decoupling batch size from negative count.
- SimCLR beat MoCo-v1 by ~ 6 points (69.3 vs 60.6 linear eval) using a projection head + color jitter — but at the cost of needing 4 096+ batch.
- **Question:** can we combine MoCo's mechanism with SimCLR's tricks and get the best of both?

## 2. Method (deliberately a "just add these 2 tricks" paper)
1. **MLP projection head** (2-layer, 2048-d hidden) — same as SimCLR.
2. **Stronger color augmentation** (Gaussian blur added).
- Queue size K = 65 536 (was 65 536 in v1 already).
- Momentum coefficient m = 0.999.
- Temperature τ = 0.2.
- Batch size 256 — *much* smaller than SimCLR's 4096.
- 200 epochs pretraining on ImageNet-1k.

## 3. Data
- ImageNet-1k pretraining (no labels).
- Linear eval + fine-tune on ImageNet, plus transfer (detection, segmentation).

## 4. Results
| Metric (their number) | Value | on dataset | notes |
|---|---|---|---|
| MoCo-v2 (ResNet-50, linear eval) | 71.1 % Top-1 | ImageNet | +1.9 over SimCLR (69.3 %) with batch 256 not 4096 |
| MoCo-v2 (ResNet-50, fine-tune, 100 % labels) | 87.2 % Top-1 | ImageNet | matches supervised baseline |
| MoCo-v1 + MLP head only | 65.4 % Top-1 | ImageNet | +4.9 over v1 baseline (60.6) |
| MoCo-v1 + MLP + color jitter (blur) | 67.3 % Top-1 | ImageNet | +1.9 more |
| MoCo-v2 vs SimCLR at matched compute | MoCo-v2 better | ImageNet | important empirical claim |

## 5. Strengths *(what I should borrow)*
1. **Decouples batch size from negative count** via the queue — this is the single most important engineering decision for us. We can't afford 4 096-batch on a single workstation, but we *can* afford 256-batch + K = 65 536.
2. **Drop-in upgrade path:** every codebase that already runs SimCLR can be ported to MoCo-v2 in ~ 50 lines (the queue + momentum update are the only new components). Our `toolbox/ssl/contrastive.py` should support both.
3. **The MLP head + strong color aug are *recipe transfers*, not architecture changes.** This generalises: most SSL methods benefit from these two tricks.
4. **MoCo's momentum encoder concept is reusable for any "slow teacher" setup** — relevant to knowledge distillation (Phase 5–6) and to pseudo-labelling (Phase 4).

## 6. Weaknesses / failure modes
1. **Queue-as-dictionary has *consistency* issues:** negatives in the queue come from old encoders and may be stale. SimCLR (with fresh in-batch negatives) is mathematically cleaner.
2. **ResNet-50-centric.** The paper does not extensively test ViT/Swin backbones (those came in MoCo-v3).
3. **Color augmentation on medical images** — again, less color variance in histology/dermatoscopy vs ImageNet. Need to *ablate* color-jitter strength on ISIC.
4. **No ablation on queue size K.** Authors fix K = 65 536; unclear how performance scales with smaller K (matters for low-memory training).

## 7. Reproduction feasibility
- Public code (official Facebookresearch repo), `lightly` framework, our local `repositories/moco-v3/`.
- Wall-clock on 4× A100-80GB: ResNet-50 MoCo-v2, batch 256, 200 epochs ≈ 12 h. ✓ Within budget.
- Linear eval on ImageNet ≈ 4 h. Fine-tune on ISIC ≈ 2 h.

## 8. Direct quotes worth keeping
> "SimCLR requires a large batch size to provide many negatives … MoCo decouples the dictionary size from the mini-batch size." — *§1*
> "Adding these two designs … improves all the results in MoCo, establishing stronger baselines." — *Abstract*

## 9. Idea(s) for EdgeMed-X
1. **RQ2 sweep:** MoCo-v2 is our **default SSL method** because of the batch-size decoupling — we can run it on a single 16 GB GPU if needed.
2. **Tooling plan:** extend `toolbox/ssl/contrastive.py` (already has a stub) to support both SimCLR and MoCo-v2 in a unified trainer API.
3. **Augmentation ablation for RQ2:** re-use SimCLR's aug-recipe lessons — but **disable color jitter** when pretraining on ISIC histology (low color variance), keeping only geometric aug.
4. **RQ4 edge budget:** MoCo-v2 pretraining is heavier than SimCLR-per-step but lighter per-GPU. Net carbon cost of pretrain ~ similar; deployment cost unaffected.

## 10. Cross-references
- Connects to paper(s) in our spreadsheet: `[4]` (SimCLR — method MoCo-v2 builds on), `[3]` (ViT — MoCo-v3 brings this recipe to ViT), `[1]` (ResNet — default encoder)
- Topic folders related: `classification`, `transformers`
- Affects RQ: **RQ2** (primary), RQ1 (encoder choice for SSL sweep)