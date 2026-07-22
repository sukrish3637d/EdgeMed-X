# MobileNets: Efficient Convolutional Neural Networks for Mobile Vision Applications

> **Paper:** Howard, Zhu, Chen, Kalenichenko, Wang, Weyand, Andreetto, Adam. "MobileNets: Efficient Convolutional Neural Networks for Mobile Vision Applications." *arXiv preprint arXiv:1704.04861*, 2017. URL: <https://arxiv.org/abs/1704.04861>
> **Status:** ✅ Read 2026-07-22
> **Topic:** edge_ai / depthwise-separable convolutions / mobile backbone
> **BibTeX key:** `howard2017mobilenets`
> **Why it matters:** Defines the canonical "mobile backbone" used in every later EdgeMed-X Phase-14 quantization + Phase-15 Flutter phone deployment work. Without depthwise-separable convs our 224×224 anemia + ISIC models do not fit the edge latency budget at INT8.

## One-line TL;DR
MobileNets factorise a standard 3×3 convolution into a **depthwise convolution** (one filter per input channel) followed by a **1×1 pointwise convolution** (mixes channels). This gives ≈ 9× fewer FLOPs and ≈ 9× smaller models at small accuracy loss, making MobileNet the canonical "first mobile backbone."

## Why it matters for EdgeMed-X
- **Phase 14 (quantization):** MobileNets (depthwise convs) quantise better than vanilla ResNets because the pointwise 1×1 convs are dense multiplications (well-handled by INT8 GEMM) while depthwise convs have low compute overhead even at low precision.
- **Phase 15 (Flutter / Android phone):** TFLite ships first-class MobileNet "flex" delegates (GPU + NNAPI). The path `torchvision.models.mobilenet_v2` → ONNX → TFLite → Android is one-line.
- **Anemia v1 model (Phase 3):** Appiahene 2023 (P08) uses EfficientNet-B0 which is *already* a MobileNet-family compound-scaled MBConv model. Reading MobileNets clarifies the underlying MBConv-vs-DepthwiseSep trade-off that defines our RQ4 latency-vs-accuracy frontier.
- **RQ4 (edge budget):** provides the canonical reference architecture against which every Phase-14 quantized model will be compared.

## Method in 60 seconds
- **Depthwise separable conv** = depthwise conv (one filter per input channel) + 1×1 pointwise conv (mixes channels).
- Two hyper-parameters control the trade-off:
  - **Width multiplier α ∈ (0,1]**: scales the number of channels uniformly. α = 0.5 → ≈ 7× smaller model.
  - **Resolution multiplier ρ ∈ (0,1]**: scales input image. ρ = 0.5 → ≈ 4× cheaper.
- Standard MobileNet-V1: 13 depthwise-separable blocks, ≈ 4.2 M params, 569 M MACs at 224×224.
- ImageNet Top-1: ≈ 70.6 % (α = 1.0); ≈ 50.6 % (α = 0.25).

## Key numbers (approximate — verify against the paper)
| Variant | Params | MACs (M) | ImageNet Top-1 |
|---|---|---|---|
| MobileNet-1.0-224 | 4.2 M | 569 | 70.6 % |
| MobileNet-0.5-224 | 1.3 M | 149 | 63.3 % |
| MobileNet-0.25-224 | 0.5 M | 41  | 50.6 % |
| Full VGG-16 (comparison) | 138 M  | 15 500 | 71.5 % |

## How to integrate into EdgeMed-X
- **RQ1 (backbone sweep):** add `torchvision.models.mobilenet_v2` + `mobilenet_v3_small` to the Phase-1/3 backbone sweep as the edge-baseline pair to EfficientNet-B0/B3.
- **RQ4 (edge budget):** measure latency on a Pixel-4a with TFLite FP16 → INT8 post-training-quantisation. Compare against our EfficientNet-B0 measurements.
- **Phase 14:** convert the MobileNet-V2 trained for anemia or ISIC via `torch.ao.quantization` (FX graph mode) → 4× model-size reduction target.

## Code pointers
- `torchvision.models.mobilenet_v2(weights=MobileNet_V2_Weights.IMAGENET1K_V2)`
- `timm.models.mobilenetv2_100` (also has MBConv variants)
- TFLite Android image-classification starter: <https://www.tensorflow.org/lite/examples/image_classification/overview>

## Limitations / open questions
- No MobileNet variant in this paper handles *quantization-aware training* — that came later (Jacob et al. 2018, follow-up candidate).
- Depthwise convs on cheap CPUs (e.g. older Cortex-A53) can be *slower* than dense 3×3 convs because of memory bandwidth; benchmark before deploying.
- MobileNet-V3 (2019) supersedes this paper for most use-cases; treat MobileNet-V1 as historical baseline (still useful for explaining the depthwise-separable idea).

## Citation
```bibtex
@misc{howard2017mobilenets,
  title  = {MobileNets: Efficient Convolutional Neural Networks for Mobile Vision Applications},
  author = {Howard, Andrew G. and Zhu, Menglong and Chen, Bo and Kalenichenko, Dmitry and Wang, Weijun and Weyand, Tobias and Andreetto, Marco and Adam, Hartwig},
  year   = {2017},
  url    = {https://arxiv.org/abs/1704.04861},
  note   = {arXiv:1704.04861; depthwise-separable convs; canonical mobile backbone for Phase 14 quantization + Phase 15 Flutter deployment}
}