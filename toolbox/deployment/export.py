"""Edge deployment helpers for Phase 9.

Three small utilities for taking a trained model from the EdgeMed-X
toolbox and turning it into a deployable artifact:

* `to_torchscript`  — TorchScript (``.pt``) trace + save.
* `to_onnx`         — ONNX (``.onnx``) export with shape metadata.
* `quantize_dynamic` — INT8 dynamic quantization (CPU only).

These intentionally wrap the stock PyTorch APIs with **sensible defaults**
(opset version, dynamic axes, calibration-free quantization) so that
notebooks and scripts don't have to re-derive them every time.

What does NOT live here:
    * Mobile interpreters (TFLite, Core ML, NCNN) — those are part of the
      Phase 9 deployment notebooks, not the toolbox.
    * Calibration-based static quantization — that's a larger workflow
      with a held-out calibration loader (see Phase 9).
"""

from __future__ import annotations

from pathlib import Path
from typing import Iterable

import torch
import torch.nn as nn
from torch import Tensor


def to_torchscript(
    model: nn.Module,
    example_input: Tensor,
    output_path: str | Path,
    *,
    method: str = "trace",
) -> Path:
    """Trace or script a model and save it as a TorchScript archive.

    Args:
        model:         A model in ``eval()`` mode.
        example_input: A representative input tensor for tracing.
        output_path:   Destination ``.pt`` file.
        method:        Either ``"trace"`` (default) or ``"script"``.

    Returns:
        The output path.
    """
    model.eval()
    if method == "trace":
        scripted = torch.jit.trace(model, example_input, strict=False)
    elif method == "script":
        scripted = torch.jit.script(model)
    else:
        raise ValueError(f"method must be 'trace' or 'script', got {method!r}")

    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    torch.jit.save(scripted, out)
    return out


def to_onnx(
    model: nn.Module,
    example_input: Tensor,
    output_path: str | Path,
    *,
    opset_version: int = 17,
    dynamic_axes: dict[str, dict[int, str]] | None = None,
    input_names: Iterable[str] = ("input",),
    output_names: Iterable[str] = ("logits",),
) -> Path:
    """Export a model to ONNX with sensible defaults.

    Args:
        model:          A model in ``eval()`` mode.
        example_input:  Representative input tensor.
        output_path:    Destination ``.onnx`` file.
        opset_version:  ONNX opset. 17 is widely supported as of 2025.
        dynamic_axes:   ``{"input": {0: "batch"}, "logits": {0: "batch"}}``
                        by default if ``None``.
        input_names:    Names for the input placeholders.
        output_names:   Names for the output placeholders.

    Returns:
        The output path.
    """
    model.eval()
    if dynamic_axes is None:
        dynamic_axes = {
            "input": {0: "batch"},
            "logits": {0: "batch"},
        }

    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    torch.onnx.export(
        model,
        example_input,
        str(out),
        export_params=True,
        opset_version=opset_version,
        do_constant_folding=True,
        input_names=list(input_names),
        output_names=list(output_names),
        dynamic_axes=dynamic_axes,
    )
    return out


def quantize_dynamic(
    model: nn.Module,
    *,
    dtype: torch.dtype = torch.qint8,
    qconfig_spec: dict[type, torch.ao.quantization.QConfig] | None = None,
) -> nn.Module:
    """Apply dynamic INT8 quantization to a model in-place.

    Args:
        model:        An ``eval()``-mode model.
        dtype:        Target quantized dtype (default: qint8).
        qconfig_spec: Optional override mapping module type -> qconfig.
                      By default we quantize ``nn.Linear``.

    Returns:
        The quantized model (same object, mutated in place).
    """
    model.eval()
    if qconfig_spec is None:
        qconfig_spec = {nn.Linear}
    return torch.ao.quantization.quantize_dynamic(
        model,
        qconfig_spec=qconfig_spec,
        dtype=dtype,
    )


__all__ = ["to_torchscript", "to_onnx", "quantize_dynamic"]