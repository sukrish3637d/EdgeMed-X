# Self-Supervised Learning — Research Library

> Phase -1 topic scaffold for **Phase 5 (SSL pretraining)** literature.

## What lives here

| File / folder      | Purpose                                                                                  |
| ------------------ | ---------------------------------------------------------------------------------------- |
| `contrastive.md`   | SimCLR, MoCo v1/v2/v3, InfoNCE — the contrastive lineage.                                |
| `non_contrastive.md` | BYOL, SimSiam, DINO — why positive-pair-only methods work.                            |
| `masked.md`        | BEiT, MAE, SimMIM — masked image modeling.                                               |
| `medical_ssl.md`   | SSL on dermoscopic, X-ray, CT — domain shift from ImageNet.                              |
| `eval_protocols.md`| Linear probe, kNN, fine-tuning — what's the right way to compare?                        |

## Reading order

1. Chen 2020 — *SimCLR* — NT-Xent loss.
2. He 2020 — *MoCo v2/v3* — momentum encoder & dictionary lookup.
3. Grill 2020 — *BYOL* — no negatives, works anyway.
4. Caron 2021 — *DINO* — self-distillation with multi-crop.
5. He 2022 — *MAE* — masked autoencoders are scalable ViT learners.

## When SSL is worth it for this project

SSL pretraining pays off when:
- Labeled data is < 10k images (ISIC has 10k — borderline).
- Pretraining corpus is much larger than downstream dataset.
- Backbones are large (ViT > CNN).

For RTX 4050 + 1-year timeline, **MoCo-v3 with EfficientNet-B0 backbone** is the most defensible SSL recipe; skip MAE unless time allows.

## Status (Phase 0 progress)

- [x] SimCLR paper-note (`icml_chen_2020.md`) — 2026-07-20
- [x] MoCo-v2 paper-note (`arxiv_chen_2020_mocov2.md`) — 2026-07-20
- [x] BYOL paper-note (`neurips_grill_2020.md`) — 2026-07-20
- [x] MAE paper-note (`cvpr_he_2022.md`) — 2026-07-20
- [ ] MoCo-v3, DINO, medical_ssl

**SSL method coverage for RQ2:** SimCLR ✅, MoCo-v2 ✅, BYOL ✅, MAE ✅ — **4 of 4 planned** (contrastive, queue-based, non-contrastive, masked-modeling).
