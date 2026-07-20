# Repository: DeiT (facebookresearch)

- Type: third-party reference implementation; production via timm.
- URL: https://github.com/facebookresearch/deit
- Stars: ~8.7k (early 2026)
- License: Apache-2.0
- Used in: Phase 6 (Transformer baselines) — data-efficient ViT alternative.

## What it does
- Official implementation of Data-efficient Image Transformers (Touvron et al. 2021).
- Variants: DeiT-T, DeiT-S (we will use), DeiT-B.
- Distillation token trained with a teacher CNN → better data efficiency than vanilla ViT.

## Inputs / Outputs
- **Input:** image tensor `(B, 3, 224, 224)`.
- **Output:** class logits `(B, num_classes)`.

## Strengths
- Converges with much less data than vanilla ViT — important for our small ISIC split.
- Smaller models (DeiT-T) fit in 6 GB VRAM for SSL pretraining.
- Native PyTorch — easy to integrate with `toolbox.vit`.

## Weaknesses
- Distillation step requires a pretrained teacher (we use `timm` RegNetY-16GF as teacher).
- Patch size 16 only → no flexible-resolution variant (unlike Swin).
- Plain attention — quadratic complexity limits input size to ≤384.

## Future usage
- **Phase 6 baseline:** alongside Swin-T and ViT-S/16.
- **Phase 5 SSL pretraining:** DeiT-S as MoCo v3 backbone.
- **Phase 14:** quantized DeiT-S export benchmark (compare vs Swin-T).

## Reproduction plan
1. `git clone https://github.com/facebookresearch/deit repositories/deit`.
2. Build via `timm.create_model("deit_small_patch16_224", pretrained=True)`.
3. Verify forward pass output shape.
4. 3-epoch linear probe on 200 ISIC images → record to `experiments/phase6_deit_smoke/`.

## Status
- planned → cloned (after `git clone`)