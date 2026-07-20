# NOTE — lightly-ai/lightly

> **Database row:** (planned, not yet in DB — Phase 5) · **Phase Used:** 5 · **Status:** cloned
> **URL:** https://github.com/lightly-ai/lightly

## What it is
Lightly is a Python framework for self-supervised learning on images. It bundles 12+ SSL methods (SimCLR, MoCo, DINO, BYOL, Barlow Twins, SMoG, MSN, etc.) behind a single clean API, plus a curated active-learning & dataset-curation module (`lightly.open_dataset`).

## Why we care
- Phase 5 (SSL) needs multiple SSL baselines. Lightly lets us compare SimCLR / DINO / SMoG against our hand-rolled implementations without rewriting dataloaders, augmentations, or distributed training loops.
- It is the cleanest Python API for SSL we have seen — easier to read than facebookresearch/moco-v3.
- Provides a curated-image set feature that is directly useful for picking the "hardest" ISIC samples for labeling in Phase 1.

## What we'll borrow / re-implement
- The `lightly.models` modular backbones (SimCLR / MoCo heads) — references for our own SSL modules in `toolbox/ssl/`.
- `lightly.data.LightlyDataset` and `lightly.data.collate` — multi-crop + image-views pipeline.
- `lightly.loss.*` (NT-Xent, BarlowTwins) — drop-in for our SSL training loop.

## How we plan to integrate
```python
import lightly
collate_fn = lightly.data.SimCLRCollateFunction(input_size=224)
dataset = lightly.data.LightlyDataset(input_dir='data/isic_unlabeled')
loader = DataLoader(dataset, batch_size=128, collate_fn=collate_fn)
```

## Reproduction plan
1. Run a 50-step SSL pretrain on CIFAR-10 (CPU-suitable) with SimCLR via Lightly.
2. Linear-probe on the frozen features, confirm ≈ reported accuracy.
3. Replace CIFAR with a small ISIC slice, retrain, save encoder weights.
4. Record in `docs/REPOSITORY_NOTES/lightly.LOG.md`.

## License
MIT (permissive).

## Caveats
- Lightly pulls in large dependencies (torchvision, timm, hydra). Install as `[ssl]` extra only, never full.
- Some SSL methods (DINO, MSN) require extra config; we'll start with SimCLR + MoCo v2 first.

## Local clone
`repositories/lightly-src/` (shallow, `.gitignore`-d).