# Repository: pytorch-image-models (timm)

- Type: third-party library, pip-installed.
- URL: https://github.com/huggingface/pytorch-image-models (originally rwightman)
- Stars: ~33k (early 2026)
- License: Apache-2.0
- Used in: Phase 1 (ResNet, EfficientNet), Phase 6 (ViT, Swin, DeiT), Phase 14 (quantization).

## What it does
- The single most useful model zoo in PyTorch today.
- 700+ pretrained backbones: ResNet, EfficientNet, ConvNeXt, ViT, Swin, DeiT, MaxViT, EVA, …
- Uniform `create_model("name", pretrained=True, num_classes=N)` API.

## Inputs / Outputs
- **Input:** image tensor `(B, 3, H, W)` with ImageNet normalization by default.
- **Output:** logits `(B, num_classes)` if `num_classes > 0`, else features `(B, dim)`.

## Strengths
- Same API across hundreds of models → trivial ablation.
- Pretrained weights for everything from ImageNet-1k to ImageNet-22k.
- Active maintenance by Hugging Face team.
- Tight integration with `transformers`, `accelerate`, `onnx`.

## Weaknesses
- Frequent API breaks (e.g. `features_only` signature changes) — pin exact version.
- Docstring-style documentation only (no tutorials).
- Pretrained weights are ImageNet; medical adaptation always needed.

## Future usage
- **Phase 1 trainer:** `timm.create_model("resnet50", pretrained=True, num_classes=7)`.
- **Phase 6 sweep:** one config per backbone; loop over `["resnet50", "efficientnet_b0", "vit_small_patch16_224", "swin_tiny_patch4_window7_224", "deit_small_patch16_224"]`.
- **Phase 14 export:** `model.eval()` → torch → ONNX → TFLite cleanly because timm is ONNX-friendly.

## Reproduction plan
1. `pip install timm==1.0.9`.
2. Smoke test: `import timm; m = timm.create_model("resnet18", pretrained=False); out = m(torch.randn(1,3,224,224)); assert out.shape == (1,1000)`.
3. Train `tf_efficientnet_b0` on a tiny ISIC 2018 split (5 epochs) — confirm ~0.65 balanced accuracy on binary.
4. Save to `experiments/phase1_timm_smoke/`.

## Status
- planned → installed (locked via requirements.txt)