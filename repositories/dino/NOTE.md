# NOTE — facebookresearch/dino

> **Database row:** #22 · **Phase Used:** 5 · **Status:** cloned
> **URL:** https://github.com/facebookresearch/dino

## What it is
Official PyTorch implementation of DINO (Caron et al., 2021, "Emerging Properties in Self-Supervised Vision Transformers") and its successor DINOv2. Self-distillation SSL with multi-crop + centering + sharpening. Yields state-of-the-art ViT features without labels.

## Why we care
- Phase 5 (SSL) — DINO is the strongest SSL baseline for ViT backbones.
- The superpixel-graph Phase 9 strongly benefits from a ViT pretrained on the same dermoscopic domain (we plan a follow-up: DINO pretraining on ISIC unlabeled before phase 9 graph construction).
- DINO produces sharp attention maps without any supervision, which is itself useful for the XAI demos in Phase 11.

## What we'll borrow / re-implement
- Vision Transformer backbone with multi-crop wrapper → adapted in `toolbox/ssl/dino.py`.
- SSL training loop (teacher/student, EMA, centering, sharpening) in `toolbox/ssl/dino_train.py`.
- Head / patch embedding standardisation.

## How we plan to integrate
```python
import torch
backbone = torch.hub.load('facebookresearch/dino:main', 'dino_vitb16')
feat = backbone.get_intermediate_layers(x, n=4)[-1]  # last-layer CLS-token features
```

## Reproduction plan
1. Load `dino_vitb16` via `torch.hub.load` (no clone needed at runtime).
2. Forward a dummy `torch.randn(2, 3, 224, 224)` and record tensor shape.
3. Confirm downloaded checkpoint matches reported ViT-B/16 ImageNet linear-probe numbers (~ 78.2 % top-1).
4. Run a 5-epoch SSL pretrain on a small ISIC image dump (a few hundred images) — verify loss decreases.
5. Record in `docs/REPOSITORY_NOTES/dino.LOG.md`.

## License
Apache-2.0 (commercial-friendly; attribution + NOTICE required).

## Caveats
- DINOv2 weights are CC-BY-NC-4.0 — research-only. If shipping a product, stick to DINOv1 (Apache-2.0).
- Multi-crop dataloader is non-trivial; we'll wrap it with albumentations transforms.

## Local clone
`repositories/dino-src/` (shallow, `.gitignore`-d).