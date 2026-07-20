# Repository: SimCLR (sthalles)

- Type: third-party reference implementation, can be cloned or replaced by `lightly`.
- URL: https://github.com/sthalles/SimCLR
- Stars: ~1.5k (early 2026)
- License: MIT
- Used in: Phase 5 (Self-Supervised Pretraining) — primary SimCLR baseline.

## What it does
- A clean PyTorch SimCLR implementation (~600 LoC).
- Encoder: ResNet-50 (backbone) → projection head (2-layer MLP) → NT-Xent loss.
- Reproducible on CIFAR-10/100 with documented configs.

## Inputs / Outputs
- **Input:** two augmented views `(B, 3, H, W)` of the same image (random crop + color jitter).
- **Output:** projected embeddings `(B, projection_dim)`; contrastive loss.

## Strengths
- Readable code, easy to extend.
- CIFAR configs to sanity-check pipeline before going to ISIC.
- Works with single GPU.

## Weaknesses
- No multi-GPU / DDP out of the box (must wrap ourselves).
- Pretrained weights are CIFAR — for ISIC we must pretrain from scratch.
- NT-Xent loss is sensitive to `temperature` and `batch_size` (paper says ≥ 4096, but we will use 256 with caveats).

## Future usage
- **Phase 5:** Pretrain ResNet-50 encoder on the unlabeled ISIC 2018 split (10k imgs, 100 epochs).
- **Phase 6:** Use SimCLR-pretrained encoder as a Phase 6 baseline vs ImageNet-init.
- **Phase 9:** Same encoder as one branch of the hybrid CNN+ViT+GNN model.

## Reproduction plan
1. `git clone https://github.com/sthalles/SimCLR` into `repositories/simclr/`.
2. `pip install -r requirements.txt` (in cloned repo).
3. CIFAR-10 sanity run: 5 epochs, batch_size=256, confirm loss decreases.
4. Adapt the trainer to use ISIC loader; pretrain → save `simclr_resnet50_isic.pth` to `experiments/phase5_simclr/`.

## Status
- planned → cloned (after `git clone`)