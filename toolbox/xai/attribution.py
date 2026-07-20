"""Explainability primitives for Phase 7.

This package contains small, dependency-free re-implementations of the
two attribution methods we use most often for medical imaging models:

* `gradcam`        — Gradient-weighted Class Activation Mapping
                     (Selvaraju et al., 2017).
* `integrated_gradients` — Integrated Gradients (Sundararajan et al., 2017).

Both are CPU-friendly and operate on a torch.nn.Module + a tensor batch.
The cloned `pytorch-grad-cam` and `captum` repos stay as references; we
do **not** import them at runtime because they pull in `ttach`,
`opencv-python`, `matplotlib` and `pillow`, which are heavy and noisy.

References:
    Selvaraju et al., "Grad-CAM: Visual Explanations from Deep Networks
        via Gradient-based Localization", IJCV 2020.
    Sundararajan et al., "Axiomatic Attribution for Deep Networks",
        ICML 2017.
"""

from __future__ import annotations

from typing import Iterable, List, Sequence

import torch
import torch.nn as nn
import torch.nn.functional as F
from torch import Tensor


# ─────────────────────────── Grad-CAM ───────────────────────────


def gradcam(
    model: nn.Module,
    input_batch: Tensor,
    target_layer: nn.Module,
    class_idx: int | None = None,
    use_relu: bool = True,
) -> Tensor:
    """Compute Grad-CAM heatmap for a single image in the batch.

    Args:
        model:         A model returning ``(logits, ...)`` or just ``logits``.
        input_batch:   Tensor of shape ``(1, C, H, W)``. We only support
                       batch size 1 because Grad-CAM is per-image.
        target_layer:  The conv layer whose feature maps we hook into.
        class_idx:     Class to explain. ``None`` → argmax(logits).
        use_relu:      Apply ReLU to the final heatmap (standard).

    Returns:
        Heatmap of shape ``(H, W)`` with values in ``[0, 1]`` if ``use_relu``,
        otherwise signed.  Caller is expected to upsample / overlay.
    """
    if input_batch.size(0) != 1:
        raise ValueError(f"Grad-CAM expects batch size 1, got {input_batch.shape}")
    model.eval()

    activations: dict[str, Tensor] = {}
    gradients: dict[str, Tensor] = {}

    def fwd_hook(_m: nn.Module, _inp: Tensor, out: Tensor) -> None:
        activations["value"] = out.detach()

    def bwd_hook(_m: nn.Module, _grad_in: Tensor, grad_out: Tensor) -> None:
        gradients["value"] = grad_out[0].detach()

    fh = target_layer.register_forward_hook(fwd_hook)
    bh = target_layer.register_full_backward_hook(bwd_hook)
    try:
        logits = _forward(model, input_batch)
        if logits.dim() == 1:
            logits = logits.unsqueeze(0)
        if class_idx is None:
            class_idx = int(logits.argmax(dim=1).item())
        score = logits[0, class_idx]
        model.zero_grad(set_to_none=True)
        score.backward(retain_graph=False)

        a = activations["value"]    # (1, C, h, w)
        g = gradients["value"]      # (1, C, h, w)
        weights = g.mean(dim=(2, 3), keepdim=True)  # (1, C, 1, 1)
        cam = (weights * a).sum(dim=1, keepdim=False)  # (1, h, w)
        if use_relu:
            cam = F.relu(cam)
        cam = cam[0]
        # Min-max normalize to [0, 1] for visualization.
        cam_min, cam_max = cam.min(), cam.max()
        if cam_max > cam_min:
            cam = (cam - cam_min) / (cam_max - cam_min)
        else:
            cam = torch.zeros_like(cam)
        return cam
    finally:
        fh.remove()
        bh.remove()


def _forward(model: nn.Module, x: Tensor) -> Tensor:
    """Forward pass that ignores dict / tuple outputs and returns logits."""
    out = model(x)
    if isinstance(out, dict):
        for k in ("logits", "out", "y", "pred"):
            if k in out:
                return out[k]
        # Fallback: first tensor value.
        for v in out.values():
            if isinstance(v, Tensor):
                return v
    if isinstance(out, (tuple, list)):
        return out[0]
    return out


# ─────────────────────────── Integrated Gradients ───────────────────────────


def integrated_gradients(
    model: nn.Module,
    input_batch: Tensor,
    baseline: Tensor | None = None,
    target_class_idx: int | None = None,
    n_steps: int = 50,
) -> Tensor:
    """Compute Integrated Gradients attributions.

    Args:
        model:            Outputs logits. Must accept input of shape ``(B, ...)``.
        input_batch:      Tensor of shape ``(B, ...)`` with ``requires_grad=False``.
                          The function clones + enables grad internally.
        baseline:         Reference input (same shape as ``input_batch``).
                          Defaults to zero tensor.
        target_class_idx: Class to explain per image. ``None`` → argmax.
        n_steps:          Number of Riemann steps along the path.

    Returns:
        Attributions of the same shape as ``input_batch``.
    """
    if n_steps < 1:
        raise ValueError("n_steps must be >= 1")

    x = input_batch.detach().clone()
    if baseline is None:
        baseline = torch.zeros_like(x)
    if baseline.shape != x.shape:
        raise ValueError(f"baseline {baseline.shape} != input {x.shape}")

    # Build the linear path baseline -> x.
    alphas = torch.linspace(0.0, 1.0, n_steps + 1, device=x.device, dtype=x.dtype)
    path = baseline.unsqueeze(0) + alphas.view(-1, *([1] * x.ndim)) * (x - baseline).unsqueeze(0)
    # path: (n_steps+1, B, ...)
    path = path.detach().requires_grad_(True)

    model.eval()
    logits = model(path.reshape(-1, *x.shape[1:]))  # (n_steps+1 * B, num_classes)
    if isinstance(logits, (tuple, list)):
        logits = logits[0]
    if logits.dim() == 1:
        logits = logits.unsqueeze(0)
    B = x.size(0)
    S = n_steps + 1
    logits = logits.view(S, B, -1)

    # Per-sample target classes (default: argmax of the original input).
    if target_class_idx is None:
        target_class_idx = logits[0].argmax(dim=1)  # (B,) long tensor
    elif isinstance(target_class_idx, int):
        target_class_idx = torch.full(
            (B,), int(target_class_idx), device=logits.device, dtype=torch.long
        )

    # Build a (S, B, C) grad_outputs tensor with a 1 at each sample's target
    # class so autograd.grad can handle the non-scalar output cleanly.
    grad_outputs = torch.zeros_like(logits)
    idx = target_class_idx.view(1, B, 1).expand(S, B, 1)
    grad_outputs.scatter_(2, idx, 1.0)

    grads = torch.autograd.grad(
        outputs=logits,
        inputs=path,
        grad_outputs=grad_outputs,
        create_graph=False,
    )[0]  # (S, B, ...)

    # Trapezoidal rule: average of interior steps + 0.5 * endpoints.
    avg_grads = 0.5 * (grads[:-1] + grads[1:]).mean(dim=0)  # (B, ...)

    return (x - baseline) * avg_grads


__all__ = ["gradcam", "integrated_gradients"]