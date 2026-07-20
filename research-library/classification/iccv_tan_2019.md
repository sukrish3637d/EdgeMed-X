# EfficientNet: Rethinking Model Scaling for Convolutional Neural Networks

**Authors:** Mingxing Tan, Quoc V. Le
**Year:** 2019
**Venue:** ICCV (also arXiv:1905.11946v3, May 2019)
**Topic folder:** `classification`
**Subtopic:** `efficient_compound_scaling`
**BibTeX key:** `tan2019efficientnet`
**Date you read it:** 2026-07-20
**Time spent:** ~25 min (skim; previously read carefully)
**Reading depth:** standard

**One-line TL;DR:**
> Introduces a *compound-scaling* rule that uniformly scales depth, width, and resolution with a fixed ratio, yielding a family of CNNs (B0–B7) that dominate ImageNet accuracy-vs-FLOPs Pareto frontiers.

---

## 1. Problem & motivation
- Most prior work scales CNNs along one dimension at a time (depth — ResNet; width — WideResNet; resolution — trivially). Independently tuning each is sub-optimal.
- The paper asks: *is there a principled way to scale all three together given a fixed compute budget?*

## 2. Method
- **Compound scaling factor φ** that scales depth `α^φ`, width `β^φ`, resolution `γ^φ` with the constraint `α · β² · γ² ≈ 2` (so FLOPS double as `φ` increases by 1).
- **Search coefficients α, β, γ** via a small MnasNet-style NAS run on a baseline "EfficientNet-B0" (mobile-size MBConv blocks + SE attention).
- Apply scaling rule to get B1–B7; B7 is the headline result.

## 3. Data
- ImageNet-1k (1.28 M images, 1000 classes) for the headline numbers.
- Transfer learning: CIFAR-10/100, Flowers, Birds (no numbers here — those are in follow-ups).

## 4. Results
| Metric (their number) | Value | on dataset | notes |
|---|---|---|---|
| B0 Top-1 / FLOPS | 77.3 % / 0.39 B | ImageNet | better than MobileNetV2 (72.0 %) at ~ same FLOPs |
| B3 Top-1 / FLOPS | 81.7 % / 1.8 B | ImageNet | ~ ResNeXt-101 accuracy at 1/8 the FLOPs |
| B7 Top-1 / FLOPS | 84.3 % / 37 B | ImageNet | new SOTA at publication time, GPipe was 84.3 % @ 55 B |

## 5. Strengths *(what I should borrow)*
1. The compound-scaling rule is **plug-and-play** for any backbone family — we can apply it to our RQ1 backbone sweep to get an extra data point on the Pareto frontier.
2. **MBConv (mobile inverted bottleneck + SE) blocks** are very friendly to INT8 quantisation (almost no accuracy drop in published follow-ups), which makes B0/B1 attractive edge targets (RQ4).
3. Released pretrained weights via `timm` (and official TF repo).

## 6. Weaknesses / failure modes
1. Scaling rule was *fitted* on ImageNet, then asserted universal. Whether it transfers cleanly to **small medical datasets (1k–10k images)** is not answered here. Likely needs re-tuning of α/β/γ per task.
2. No discussion of **latency on real edge hardware** (only FLOPs). FLOPs ≠ latency on phones (memory traffic dominates).
3. SE attention is hard to quantise cleanly (per-channel scale can drift).

## 7. Reproduction feasibility
- Public code (official TF, also `rwightman/pytorch-image-models`/timm).
- Public weights everywhere.
- Wall-clock on RTX-3090: B0 ≈ 8 h, B3 ≈ 18 h, B7 ≈ 60 h. (We will use B0–B3 only.)

## 8. Direct quotes worth keeping
> "Flops serve as a proxy for latency on conventional hardware. However, this proxy is not perfect." — *§3.3*

## 9. Idea(s) for EdgeMed-X
1. **RQ1 backbone sweep:** add EfficientNet-B0 and EfficientNet-B3 to the four backbones. Their small/medium variants give us the *edge-friendly* corner of the Pareto plot.
2. **RQ4 quantisation:** benchmark INT8 accuracy drop of B0 vs ResNet-50 vs Swin-T on Cortex-A76. The MBConv structure should quantise more cleanly than Swin window-attention.
3. **Aug idea (Phase 2):** if B3 overfits on small labelled subsets, try replacing MBConv-SE with MBConv-NoSE and measure whether the SE overhead is justified at our compute budget.

## 10. Cross-references
- Connects to paper(s) in our spreadsheet: `[1]` (ResNet — predecessor scaling dimension), `[5]` (Swin — will compare compound-conv scaling vs window-attention scaling), `[7]` (MoCo-v2 — both pretrained backbones for our RQ2 SSL sweep)
- Topic folders related: `transformers` (because Swin/ConvNeXt came after and trade blows with EfficientNet)
- Affects RQ: **RQ1, RQ4**