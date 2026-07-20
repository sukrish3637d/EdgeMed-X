# NOTE — pytorch/captum

> **Database row:** #39 · **Phase Used:** 11 · **Status:** cloned
> **URL:** https://github.com/pytorch/captum

## What it is
Official PyTorch model interpretability library. Provides a unified API for attribution methods: Integrated Gradients, DeepLIFT, LRP, SHAP, Occlusion, Layer Conductance, Neuron Conductance, GradCAM (via external integration), and more.

## Why we care
- Phase 11 (Explainable AI) needs paper-grade attribution. `pytorch-grad-cam` is our Grad-CAM workhorse, but captum is the go-to for non-CAM attributions (Integrated Gradients is the most cited attribution baseline in medical-imaging XAI papers).
- Captum works on any PyTorch model without surgery, including the Phase 9 hybrid GNN-LSTM (after we wrap the forward pass).

## What we'll borrow / re-implement
- `captum.attr.IntegratedGradients` — drop into `toolbox/xai/integrated_gradients.py`.
- `captum.attr.LayerAttribution` + `visualize()` helpers.
- Multi-modal & batch attribution utilities.
- Keep captum as a **dependency** rather than vendoring; we don't need to clone its source beyond reading.

## How we plan to integrate
```python
from captum.attr import IntegratedGradients
ig = IntegratedGradients(model)
attr = ig.attribute(input_tensor, target=class_idx, n_steps=50)
```

## Reproduction plan
1. Load a pretrained ResNet50 (`torchvision.models.resnet50`).
2. Run IG on a sample ISIC 2018 image (or any ImageNet image as proxy).
3. Visualise heatmap and confirm magnitude is sensible.
4. Time it on CPU; record ms/image.
5. Record in `docs/REPOSITORY_NOTES/captum.LOG.md`.

## License
BSD-3-Clause (permissive; attribution required in docs).

## Caveats
- Captum 0.7+ is required for torch 2.x compatibility — pinned in `requirements.txt`.
- IG with `n_steps=50` is slow on CPU; expected ~1 s/image for ResNet50.

## Local clone
`repositories/captum-src/` (shallow, `.gitignore`-d).