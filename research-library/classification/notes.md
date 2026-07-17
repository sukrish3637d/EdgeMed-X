# Classification — Research Library

> Phase -1 topic scaffold for **Phase 1 (CNN baselines)** literature.
> Phase 0 fills in the actual paper summaries; this file is the structure & instruction.

## What lives here

| File / folder            | Purpose                                                                                |
| ------------------------ | -------------------------------------------------------------------------------------- |
| `foundational_CNNs.md`   | ResNet, DenseNet, EfficientNet, ConvNeXt — original papers + summaries + pointers.    |
| `ISIC_specific.md`       | All melanoma-skin-lesion classification papers, leaderboard results.                  |
| `training_tricks.md`     | Cosine LR, warmup, label smoothing, mixup/cutmix, SAM — and where they bite hardest.  |
| `tips_for_classification.md` | Cross-cutting insights: class imbalance, OOD inputs, calibration in skin-tone bands. |

## Reading order (recommended)

1. He et al. 2016 — *Deep Residual Learning for Image Recognition* — the textbook opening.
2. Huang et al. 2017 — *Densely Connected Convolutional Networks*.
3. Tan & Le 2019 — *EfficientNet* — compound scaling.
4. Liu et al. 2022 — *ConvNeXt* — "how to beat Swin with pure convolutions".
5. Codella et al. 2018 / ISIC 2018 challenge — domain anchor.
6. Russakovsky et al. 2015 — *ImageNet* — the cultural assumptions baked into all of the above.

## Citation style

In-text numeric `[1]` keyed to a `references.bib` at the repo root (created in Phase 0).

## Status

_(filled in by Phase 0 work)_