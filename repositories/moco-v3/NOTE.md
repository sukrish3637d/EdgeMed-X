# Repository: MoCo v3 (facebookresearch)

- Type: third-party reference implementation, cloned.
- URL: https://github.com/facebookresearch/moco-v3
- Stars: ~2.7k (early 2026)
- License: CC-BY-NC-4.0 (research-only — note for paper appendix)
- Used in: Phase 5 (Self-Supervised Pretraining) — ViT-based SSL baseline.

## What it does
- Official implementation of MoCo v3 (He et al. 2021).
- Backbones: ViT-S/16 and ResNet-50 (we will use ResNet-50 first for compute budget).
- Contrastive loss with momentum encoder + large negative queue.

## Inputs / Outputs
- **Input:** two augmented views `(B, 3, H, W)` of the same image.
- **Output:** contrastive loss; encoder weights as the SSL output.

## Strengths
- Higher accuracy than SimCLR at small batch sizes (key for our 8 GB GPU).
- ViT-friendly → matches our Phase 6 transformer work.
- Strong official code from Meta.

## Weaknesses
- License is research-only — affects commercial deployment but fine for paper.
- Sensitive to `symmetric`/`predictor` hyperparameters; needs careful config logging.
- Original repo uses TFRecord inputs; we will need to adapt to ISIC loader.

## Future usage
- **Phase 5:** Pretrain ResNet-50 and ViT-S/16 on ISIC unlabeled split.
- **Phase 6:** Use MoCo v3-pretrained ViT-S/16 as one of the Phase 6 transformer baselines.
- **Phase 11:** SSL-pretrained models typically yield better attention → better Grad-CAM maps.

## Reproduction plan
1. `git clone https://github.com/facebookresearch/moco-v3 repositories/moco-v3`.
2. Adapt `main_lincls.py` for our ISIC loader (skip the tfrecord path).
3. Smoke run: 3 epochs of pretraining on 1000 ISIC images, confirm loss decreases.
4. Save checkpoint to `experiments/phase5_moco_smoke/`.

## Status
- planned → cloned (after `git clone`)