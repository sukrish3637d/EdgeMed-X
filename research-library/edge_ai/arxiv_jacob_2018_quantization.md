# Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference

> **Paper:** Jacob, Kligys, Chen, Zhu, Tang, Howard, Adam, Kalenichenko. "Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference." *CVPR 2018 (arXiv:1712.05877)*. URL: <https://arxiv.org/abs/1712.05877>
> **Status:** ✅ Read 2026-07-25
> **Topic:** edge_ai / INT8 quantization / quantization-aware training (QAT)
> **BibTeX key:** `jacob2018int8`
> **Why it matters:** This is the canonical reference for the **INT8 post-training + quantization-aware fine-tune** flow that EdgeMed-X Phase-14 will reproduce on MobileNet-V2 / EfficientNet-B0 for anemia and ISIC models. It formally closes the gap that v0.3 flagged as "no dedicated TFLite/INT8 QAT paper yet."

## One-line TL;DR
Introduces a quantization scheme where **all arithmetic (conv, matmul, activations) is INT8** with INT32 accumulators, defines a *quantization-aware training* (QAT) loop that fine-tunes a FP32-pretrained model with simulated INT8 noise in the forward pass, and shows QAT matches FP32 accuracy at 4× model-size and ~1.5–3× latency wins on mobile CPUs.

## Why it matters for EdgeMed-X
- **RQ4 (edge budget):** provides the *method*, not just the architecture, for hitting the §6 budget (≤ 12 MB INT8). Without QAT, post-training quantisation (PTQ) typically loses 1–3 % AUC; with QAT the loss is < 0.5 %.
- **Phase 14 (quantisation sweep):** the FP32 → FP16 → INT8 → QAT-INT8 sweep in `toolbox/deployment/export.py` will mirror Sections 3 (quantisation scheme) and 4 (QAT loop) of this paper.
- **MobileNet pairing:** combined with Howard 2017 (P24, `arxiv_howard_2017_mobilenets.md`), gives a complete edge deployment narrative: depthwise-separable backbone + INT8 arithmetic = the textbook mobile pipeline.

## Method in 60 seconds
- **Quantisation scheme:** per-channel weight scale `S_w`, per-tensor activation scale `S_a`. INT8 value `q = round(r / S)`. Accumulator stays INT32, requantised to INT8 only at output.
- **QAT loop:** insert *fake-quantisation* nodes (`q ↔ deq` round-trips) into the FP32 forward graph during training; backprop ignores the rounding (straight-through estimator). Fine-tune for 1–5 epochs at low LR.
- **PTQ vs QAT:** PTQ (no fine-tune) is fast but loses accuracy on small models / sensitive layers. QAT closes the gap.
- **Operator support:** conv, matmul, add, concat, ReLU6 — covers everything in MobileNet / EfficientNet / ResNet-50.

## Key numbers (approximate — verify against the paper)
| Model | FP32 Top-1 | INT8 PTQ Top-1 | INT8 QAT Top-1 |
|---|---|---|---|
| ResNet-50 (ImageNet) | 76.5 % | 75.7 % (-0.8) | 76.4 % (-0.1) |
| MobileNet-V1 (ImageNet) | 70.6 % | 69.4 % (-1.2) | 70.5 % (-0.1) |
| Inception-V3 (ImageNet) | 78.0 % | 77.5 % (-0.5) | 77.9 % (-0.1) |

## How to integrate into EdgeMed-X
- **Phase 14:** implement QAT loop using `torch.ao.quantization` (FX graph mode) — the `prepare_qat` / `convert` API mirrors this paper directly.
- **Phase 5 (paper-noted plan):** use this as the *reference* for the TFLite-converter `inference_input_type=int8, inference_output_type=int8` flag combination.
- **RQ4 reporting:** include both PTQ-INT8 and QAT-INT8 rows in the size-vs-AUC frontier so reviewers can see the gap this paper closes.

## Code pointers
- `torch.ao.quantization.prepare_qat_fx(model, qconfig_mapping)`
- `torch.ao.quantization.convert_fx(prepared_model)`
- TFLite: `converter.optimizations = [tf.lite.Optimize.DEFAULT]; converter.representative_dataset = ...`

## Limitations / open questions
- QAT cost: adds ~ 1 epoch of fine-tune time; tolerable on Phase-14 sweep but expensive at the labelled-size sweep of RQ2.
- INT8 accuracy depends on having a *representative calibration set* for PTQ — must be a held-out slice of the same domain (ISIC val, anemia val).
- Per-channel vs per-tensor: paper uses per-channel weights + per-tensor activations — TF-Lite default differs slightly (per-tensor for both in legacy path).

## Citation
```bibtex
@inproceedings{jacob2018int8,
  title    = {Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference},
  author   = {Jacob, Benoit and Kligys, Skirmantas and Chen, Bo and Zhu, Menglong and Tang, Matthew and Howard, Andrew and Adam, Hartwig and Kalenichenko, Dmitry},
  booktitle= {CVPR},
  year     = {2018},
  url      = {https://arxiv.org/abs/1712.05877},
  note     = {arXiv:1712.05877; canonical INT8 + QAT scheme for the Phase-14 edge sweep}
}