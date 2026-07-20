# Repository: segmentation_models.pytorch (SMP)

- Type: third-party library, pip-installed (not vendored).
- URL: https://github.com/qubvel-org/segmentation_models.pytorch
- Stars: ~11k (early 2026)
- License: MIT
- Used in: Phase 2 (lesion segmentation backbone), Phase 9 (hybrid model seg branch), Phase 10 (MTL seg head).

## What it does
- A wrapper library around 200+ segmentation architectures.
- Any `timm` encoder + any decoder (U-Net, U-Net++, FPN, DeepLabV3+, etc.).
- Provides a uniform API: `smp.Unet(encoder_name=..., encoder_weights=..., classes=...)`.

## Inputs / Outputs
- **Input:** image tensor `(B, C, H, W)` — defaults to ImageNet preprocessing.
- **Output:** per-pixel logits `(B, num_classes, H, W)`.

## Strengths
- Single API across architectures → clean ablation studies.
- ImageNet-pretrained encoders via `timm` → strong starting point on small medical data.
- Active maintenance, large community.

## Weaknesses
- Depends on `timm` API — breaking changes upstream can affect us (pin both).
- No built-in trainer; we wrap it in `toolbox.segmentation.trainer`.
- Pretrained weights on medical imagery don't exist (only ImageNet encoders).

## Future usage
- **Phase 2 harness:** `toolbox.segmentation.models.from_encoder_zoo("Unet", "efficientnet-b0")`.
- **Phase 10 MTL:** plug SMP U-Net as segmentation head, share backbone with classification head.
- **Phase 14 quantization:** SMP outputs are standard PyTorch modules — quantize via ONNX export.

## Reproduction plan
1. `pip install segmentation-models-pytorch==0.4.0 timm==1.0.9`.
2. Smoke test: build U-Net, forward dummy tensor, check output shape.
3. Train on a tiny ISIC 2018 seg split (50 imgs, 5 epochs).
4. Verify Dice ≥ 0.70 (already-known weak baseline) → record to `experiments/phase2_smp_smoke/`.

## Status
- planned → installed (locked via requirements.txt)