# Repository: Pytorch-UNet (milesial)

- Type: third-party library, can be vendored OR pip-installed (`pip install segmentation-models-pytorch` covers most use cases).
- URL: https://github.com/milesial/Pytorch-UNet
- Stars: ~7.5k (early 2026)
- License: GPL-3.0
- Paper: Ronneberger et al. 2015, "U-Net: Convolutional Networks for Biomedical Image Segmentation"
- Used in: Phase 2 (lesion segmentation) as a clean baseline U-Net before moving to SMP.

## What it does
A clean, minimal PyTorch implementation of the original U-Net with:
- Encoder–decoder with skip connections.
- Configurable input channels and output classes.
- Carvana dataset training example (out-of-the-box).

## Inputs / Outputs
- **Input:** RGB image (default 572×572).
- **Output:** per-pixel binary mask.
- **Augmentation:** albumentations optional.

## Strengths
- Readable code — perfect to study the original architecture before using SMP.
- ~600 lines total, no boilerplate.
- Reproducible on small datasets.

## Weaknesses
- Limited to U-Net (no FPN, no DeepLab).
- Single-scale input (no automatic tiling for large medical images).
- No multi-class out of the box.

## Future usage
- **Phase 2 baseline:** Train as `baseline_unet` against SMP U-Net to confirm SMP ≥ plain U-Net.
- **Reference architecture:** Re-implement here if we want to add custom skips/blocks for lesion shape prior.

## Reproduction plan
1. `pip install -r requirements.txt` (in cloned repo).
2. Train on a small ISIC 2018 segmentation subset (50 images, 20 epochs).
3. Verify Dice ≈ 0.75+ on the held-out 10.
4. Snapshot config to `experiments/phase2_baseline_unet/`.

## Status
- planned → cloned (after running `git clone https://github.com/milesial/Pytorch-UNet`)