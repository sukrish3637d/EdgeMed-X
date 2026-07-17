# Repository: segmentation_models.pytorch (SMP)

- Type: third-party library (vendored as reference, installed via pip).
- PyPI: `segmentation-models-pytorch`
- Used in: Phase 2 (segmentation backbone) via `toolbox.segmentation.models`.
- Why: out-of-the-box U-Net / U-Net++ / FPN / DeepLabV3+ with any `timm` encoder.
- Key API:
  - `smp.Unet(encoder_name="resnet34", encoder_weights="imagenet", in_channels=3, classes=1)`
  - `smp.from_encoder_zoo` helpers in `toolbox.segmentation`.
- License: MIT.
- Pin to exact version (filled in Phase 0): locked by requirements.txt + Phase 0 reproducibility study.
- Caveat: SMP internally uses AlBumentations operators that changed APIs in 0.3+ — record pin in `repositories/unet/PINNED.md`.