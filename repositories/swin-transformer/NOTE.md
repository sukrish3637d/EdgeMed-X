# Repository: Swin Transformer (microsoft)

- Type: third-party reference implementation (mostly reference; we use timm in production).
- URL: https://github.com/microsoft/Swin-Transformer
- Stars: ~13k (early 2026)
- License: MIT
- Used in: Phase 6 (Transformer baselines) — strong hierarchical ViT alternative.

## What it does
- Official implementation of Swin Transformer (Liu et al. 2021).
- Hierarchical Vision Transformer with shifted windows.
- Variants: Swin-T (we'll use this), Swin-S, Swin-B, Swin-L.

## Inputs / Outputs
- **Input:** image tensor `(B, 3, 224, 224)`.
- **Output:** class logits `(B, num_classes)` via 4-stage hierarchical features.

## Strengths
- Linear complexity in image size → works on 512×512 dermoscopic images.
- Built-in sliding-window attention for dense prediction tasks → Phase 2 segmentation friendly.
- Pretrained weights on ImageNet-1k and 22k available.

## Weaknesses
- The official repo mixes detection / classification / segmentation — heavy.
- The PyTorch port via `timm` is leaner → prefer `timm.create_model("swin_tiny_patch4_window7_224")` for Phase 6.
- Window attention complicates Grad-CAM (needs `reshape_transform`).

## Future usage
- **Phase 6 backbone:** primary transformer baseline in `toolbox.vit`.
- **Phase 11 explainability:** Grad-CAM + reshape_transform demo.
- **Phase 14:** quantizable through ONNX (verified by timm tests).

## Reproduction plan
1. Clone the repo; locate `models/swin_transformer.py`.
2. Build `Swin-T` via `timm.create_model("swin_tiny_patch4_window7_224", pretrained=True)`.
3. Verify forward pass output shape `(B, 1000)`.
4. Train a 3-epoch linear-probe on 200 ISIC images → record to `experiments/phase6_swin_smoke/`.

## Status
- planned → cloned (after `git clone`)