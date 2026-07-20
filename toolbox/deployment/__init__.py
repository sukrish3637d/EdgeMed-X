"""Edge deployment utilities for Phase 9.

The actual deployment drivers live in the Phase 9 notebooks under
`experiments/phase-9/deploy/`.  This package contains only the
**artifact-creation helpers** (TorchScript, ONNX, INT8 dynamic
quantization) so they can be unit-tested and re-used.
"""

from __future__ import annotations

from .export import (
    quantize_dynamic,
    to_onnx,
    to_torchscript,
)

__all__ = [
    "quantize_dynamic",
    "to_onnx",
    "to_torchscript",
]