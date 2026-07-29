# An Empirical Study of Training Self-Supervised Vision Transformers (MoCo-v3)

> **Paper:** Chen, Xie, Kaiming He. "An Empirical Study of Training Self-Supervised Vision Transformers." *arXiv 2021 (arXiv:2104.02057); ICCV 2021*. URL: <https://arxiv.org/abs/2104.02057>
> **Status:** ✅ Read 2026-07-25
> **Topic:** ssl / vision-transformer self-supervised / contrastive
> **BibTeX key:** `chen2021mocov3`
> **Why it matters:** MoCo-v3 is the **most recent and most reproducible** SSL recipe for vision transformers (ViT) in the EdgeMed-X RQ2 sweep. Pairs cleanly with SimCLR (P11, Chen 2020), MoCo-v2 (P12, Chen 2020), and BYOL (P15, Grill 2020) — completing the 4-method × 4-label-fraction grid promised in §3 RQ2.

## One-line TL;DR
MoCo-v3 updates MoCo-v2's two-branch contrastive framework with (i) a **ViT backbone** (instead of ResNet), (ii) a **symmetric** loss (both branches do both query / key roles) using a stop-gradient on the key branch, and (iii) a **random patch projection layer** ablation that reveals ViT-SSL is brittle to a transient loss-spike during training. The fix — freeze the patch projection layer for a few epochs — is a one-line patch that stabilises the recipe.

## Why it matters for EdgeMed-X
- **RQ2 (SSL on small labels):** the 4-method × 4-label-fraction grid (§3) needs a ViT-friendly SSL method. SimCLR works on ResNet; MoCo-v3 is the first MoCo variant that *systematically works on ViT*.
- **Phase 2 (RQ2 implementation):** MoCo-v3 is a small modification over MoCo-v2 (P12) — the codebase already there is the template.
- **Bridges two methods:** MoCo-v3's contrastive + BYOL's asymmetric branch (P15) are the two *stable* ViT-SSL recipes. SimCLR (P11) on ViT is known to be unstable without extra tricks.

## Method in 60 seconds
- **Two encoders:** query encoder `q_θ` and key encoder `k_ξ` (the latter is the EMA of `q_θ`).
- **Symmetric InfoNCE loss:** for each pair `(x_q, x_k)`, compute cosine similarity between `q_θ(x_q)` and `k_ξ(x_k)`, and vice-versa; sum both cross-entropies.
- **Stop-gradient** on `k_ξ` (and on one of the two query branches in the symmetric loss) to prevent collapse.
- **Prediction MLP** (BYOL-style) on the query branch only.
- **Patch-projection freeze trick:** if training diverges (loss spikes), freeze the random ViT patch-projection layer for the first few epochs — this one-line fix is the practical takeaway.

## Key numbers (approximate — verify against the paper)
| Backbone | Method | ImageNet Top-1 (200-ep) | ImageNet Top-1 (300-ep) |
|---|---|---|---|
| ViT-B/16 | MoCo-v3 | 76.7 % | 77.6 % |
| ViT-S/16 | MoCo-v3 | 72.5 % | 73.4 % |
| ResNet-50 | MoCo-v3 | 72.8 % | — |
| ViT-B/16 | SimCLR (instable) | 73.5 % | — |
| ViT-B/16 | BYOL (with tricks) | 75.1 % | — |

## How to integrate into EdgeMed-X
- **Phase 2 (RQ2 labelled-size sweep):** add MoCo-v3 as the 4th SSL method alongside SimCLR / MoCo-v2 / BYOL. The implementation is a small fork of MoCo-v2 (P12) — only the loss-symmetry + ViT-backbone changes.
- **Backbone compatibility:** MoCo-v3 paper uses ViT-B/16 and ViT-S/16. Our RQ1 sweep uses ResNet-50 / EfficientNet-B3 / Swin-T / ViT-B — MoCo-v3 will be paired with the ViT-B and Swin-T rows; SimCLR with ResNet-50 / EfficientNet-B3.
- **Patch-projection freeze:** if SSL training diverges, apply the freeze-first-N-epochs trick — this is the single most useful debugging tool the paper provides.

## Code pointers
- Official (PyTorch): <https://github.com/facebookresearch/moco-v3>
- Lightweight re-implementation in `lightly` library: `lightly.models.modules.MoCoV3`
- `lightly.losses.ntx_ent_loss` with symmetric wrapper

## Limitations / open questions
- ViT-SSL is *fundamentally less stable* than CNN-SSL — even MoCo-v3 needs the patch-projection freeze. This is a research open question.
- 200–300 epochs of SSL pretraining on ImageNet-1k ≈ 5–7 days on 8× A100. EdgeMed-X will use ISIC 2018's 25 K unlabelled pool instead — much shorter, but fewer-epoch pretraining may underperform ImageNet init on small labels.
- MoCo-v3 is now superseded by DINOv2 (Oquab 2023) for general-purpose features; out of scope for Phase-0 but flagged as a Phase-2+ extension.

## Citation
```bibtex
@inproceedings{chen2021mocov3,
  title    = {An Empirical Study of Training Self-Supervised Vision Transformers},
  author   = {Chen, Xinlei and Xie, Saining and He, Kaiming},
  booktitle= {ICCV},
  year     = {2021},
  url      = {https://arxiv.org/abs/2104.02057},
  note     = {arXiv:2104.02057; ViT-SSL with symmetric loss + patch-projection freeze; P30 for the RQ2 SSL sweep}
}