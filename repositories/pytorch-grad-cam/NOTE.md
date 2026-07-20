# Repository: pytorch-grad-cam (jacobgil)

- Type: third-party library, pip-installed.
- URL: https://github.com/jacobgil/pytorch-grad-cam
- Stars: ~11.4k (early 2026)
- License: MIT
- Used in: Phase 11 (Explainable AI) — primary tool for paper figure #2 (saliency maps).

## What it does
- Gold-standard implementation of Grad-CAM and its family:
  - Grad-CAM, Grad-CAM++, Score-CAM, Eigen-CAM, HiResCAM, LayerCAM.
- Works on any `nn.Module` and `torchvision` / `timm` model.
- Supports segmentation heads too (per-pixel attribution).

## Inputs / Outputs
- **Input:** image tensor `(B, C, H, W)`, target layer name (e.g. `"layer4"` for ResNet).
- **Output:** heatmap `(H, W)` normalized to `[0, 1]`.

## Strengths
- Drop-in: `cam = GradCAM(model=model, target_layers=[model.layer4])`.
- Many variants in one package — easy ablation for the paper.
- Handles `reshape_transform` for Swin/ViT tokens → critical for Phase 6 explainability.

## Weaknesses
- The `reshape_transform` API breaks between versions — pin version.
- Per-image attribution only (no batched-by-default).
- Some variants (e.g. FullGrad) require extra installs.

## Future usage
- **Phase 11 figures:** visualize ResNet-50 vs EfficientNet-B0 vs ViT-S/16 attention on the same ISIC image.
- **Phase 11 ablation table:** Grad-CAM vs Grad-CAM++ vs Score-CAM insertion-deletion AUC.
- **Phase 11 GNN explainability:** use on the pooled CNN features (GNN handles its own explainer).

## Reproduction plan
1. `pip install grad-cam==1.5.4`.
2. Smoke test: load `timm` ResNet50, run Grad-CAM on a random tensor, confirm heatmap shape `(H, W)`.
3. Apply to 5 ISIC test images; save overlays to `experiments/phase11_gradcam_smoke/`.
4. Visually confirm the heatmap concentrates on the lesion.

## Status
- planned → installed (locked via requirements.txt as `grad-cam`)