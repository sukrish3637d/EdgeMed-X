# Bootstrap Your Own Latent (BYOL)

**Authors:** Jean-Bastien Grill, Florian Strub, Florent Altché, Corentin Tallec, Pierre H. Richemond, Elena Buchatskaya, Carl Doersch, Bernardo Avila Pires, Zhaohan Daniel Guo, Mohammad Gheshlaghi Azar, Bilal Piot, Koray Kavukcuoglu, Rémi Munos, Michal Valko
**Year:** 2020
**Venue:** NeurIPS 2020 (also arXiv:2006.07733)
**Topic folder:** `ssl`
**Subtopic:** `non_contrastive_byol`
**BibTeX key:** `grill2020byol`
**Date you read it:** 2026-07-20
**Time spent:** ~30 min (skim)
**Reading depth:** standard

**One-line TL;DR:**
> A self-supervised method that trains a *student* to predict the representation of a *teacher* (momentum-averaged from the student) using only positive pairs — **no negatives, no contrastive loss, no batch size scaling** — yet avoids the trivial collapse via the asymmetric predictor + stop-gradient.

---

## 1. Problem & motivation
- Contrastive methods (SimCLR, MoCo) require *many negatives* → large batches or memory banks.
- Non-contrastive methods (SimSiam-style) collapse without negatives unless one branch is "frozen".
- Can we get the best of both worlds — *no negatives*, *small batch friendly*, *stable*?

## 2. Method
- Two networks sharing architecture: **online** (student + predictor MLP) and **target** (teacher, no predictor).
- Two augmented views of each image: `v` goes to online; `v'` goes to target.
- Loss: MSE between **L2-normalized** predicted projection `q` and normalized target projection `z'`. Symmetric loss (swap `v` and `v'`).
- **Stop-gradient** on target branch — no backprop through teacher.
- **Teacher weights = EMA (exponential moving average) of student weights**, with target decay τ → 1 (e.g. τ = 0.99). This slow EMA is what prevents collapse.
- Predictor MLP is **only on student side** — this asymmetry is what makes it work without explicit negatives.

## 3. Data
- Pretraining: ImageNet-1k (no labels) — 1.28 M images.
- Linear evaluation on ImageNet (frozen backbone) and transfer to downstream tasks.

## 4. Results
| Metric (their number) | Value | on dataset | notes |
|---|---|---|---|
| BYOL (ResNet-50, linear eval) | 74.3 % Top-1 | ImageNet | +5 over SimCLR (69.3) |
| BYOL (ResNet-200, linear eval) | 77.4 % Top-1 | ImageNet | rivaling supervised |
| Batch-size sensitivity | Works at batch 256–4096 | ImageNet | near-flat accuracy curve |
| Training stability | No collapse observed | ImageNet | unlike SimSiam without momentum |

## 5. Strengths *(what I should borrow)*
1. **Small batch friendly:** no in-batch negatives → batch size only affects compute, not accuracy curve. Perfect for our single-GPU constraint.
2. **Clean implementation:** ~150 LOC in PyTorch. Easy to add to `toolbox/ssl/contrastive.py` (rename file?).
3. **EMA teacher pattern** is portable — used by MoCo-v3, DINO, BYOL itself. Implementing BYOL first teaches the pattern for the rest.
4. **Pretraining wall-clock:** BYOL ResNet-50 on ImageNet, 300 epochs, 8×A100 ≈ 22 h. Within budget.

## 6. Weaknesses / failure modes
1. **Theoretical mystery:** *why* it doesn't collapse is not fully understood (the authors conjecture the predictor + EMA act as a slow-moving regularizer). Reproductions by Richemond et al. 2022 showed that a subset of BYOL's "tricks" (BN in target only, weight decay in predictor) do collapse — fragile to hyperparameters.
2. **Sensitive to initialization:** if predictor weights or learning rate are wrong, can silently collapse.
3. **EMA bookkeeping:** an extra copy of the encoder must live on GPU; doubles memory for the ResNet-50 encoder weights.
4. **Augmentation matters a lot:** weaker augmentation → collapse. SimCLR's strong color-jitter recipe is still needed.

## 7. Reproduction feasibility
- Public PyTorch implementations: `deepmind/deepmind-research`, `lightly` framework, `lucidrains/byol-pytorch`.
- Wall-clock on 4× A100-80GB: ResNet-50 BYOL, batch 256, 300 epochs ≈ 24 h. ✓ Feasible.
- Linear eval on ImageNet ≈ 4 h. Transfer fine-tune on ISIC ≈ 2 h.

## 8. Direct quotes worth keeping
> "BYOL relies on two ideas: (1) predicting a target representation with a bootstrap of the online network; (2) updating the target network with a slow-moving average of the online network." — *abstract*

## 9. Idea(s) for EdgeMed-X
1. **RQ2 method sweep:** include BYOL alongside SimCLR and MoCo-v2 — gives us a *non-contrastive baseline* that doesn't suffer batch-size limits, which is honest given our 8 GB VRAM budget.
2. **EMA wrapper in `toolbox/ssl/`:** factor the EMA-updating teacher into a small reusable `MomentumEncoder` class — MoCo-v3 and DINO both reuse it.
3. **Augmentation ablation for medical:** confirm SimCLR's strong-color-jitter recipe is *not* required for BYOL on dermoscopic images (color variation is much smaller in ISIC). If BYOL works with mild aug, we save compute.
4. **Edge-AI angle:** BYOL's encoder is identical to SimCLR's at deployment time — no inference cost difference. Only pretraining cost differs.

## 10. Cross-references
- Connects to paper(s) in our spreadsheet: `[6]` SimCLR (BatchSize limitation), `[7]` MoCo-v2 (queue/EMA precursor), `[13]` MoCo-v3 (uses EMA + ViT), `[14]` MAE (different SSL family, masked modeling)
- Topic folders related: `transformers` (ViT + BYOL is a known combo), `classification`
- Affects RQ: **RQ2** (primary), RQ1 (backbone flexibility), RQ4 (deployment-neutral)