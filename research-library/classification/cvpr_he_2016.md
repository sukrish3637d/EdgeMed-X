# Deep Residual Learning for Image Recognition

**Authors:** He, Kaiming and Zhang, Xiangyu and Ren, Shaoqing and Sun, Jian
**Year:** 2016
**Venue:** CVPR (IEEE Conference on Computer Vision and Pattern Recognition)
**Topic folder:** `classification`
**Subtopic:** `resnet`
**BibTeX key:** `he2016resnet`
**Date you read it:** 2026-07-20
**Time spent:** ~ 25 minutes
**Reading depth:** standard (foundation paper; widely re-cited)

**One-line TL;DR:**
> Identity skip connections let us train CNNs > 100 layers without degradation; ResNet-152 hits 3.57% top-5 error on ImageNet, becoming the canonical backbone for every later vision system.

---

## 1. Problem & motivation *(why this paper exists)*
- Prior very-deep CNNs (VGG-19, GoogLeNet-style) suffered **degradation**: training error increases as depth grows, even when the extra layers are identity-mapped in principle.
- Optimisation difficulty, not overfitting, is the bottleneck; the paper wants a clean architectural fix that scales to 100+ layers and still trains with vanilla SGD.

## 2. Method *(what they actually do)*
- **Residual block:** `y = F(x, {W_i}) + x` where `F` is a small stack of conv→BN→ReLU layers; the shortcut is identity (no params, no extra compute).
- He et al. prove that if the optimal mapping is close to identity, the residual form is easier to optimise than the unreferenced one (`F` learns the *delta*).
- Two designs: *basic block* (ResNet-18/34, two 3×3) and *bottleneck block* (ResNet-50/101/152, 1×1 → 3×3 → 1×1) for parameter efficiency.
- Down-sampling via stride-2 conv + identity shortcut with 1×1 projection when dimensions change.
- Training: SGD, weight decay 0.0001, momentum 0.9, init of variance 2/n; BN; standard ImageNet aug (random crop, horizontal flip, per-pixel mean subtraction); 10-crop / multi-crop test.

## 3. Data
- **ImageNet-1k** (1.28 M images, 1k classes). 50k val / 150k test. Single-label classification.
- Also tested on **CIFAR-10** (depth up to 1202) to show no degradation in small-data regime.

## 4. Results *(only what they actually report)*
| Metric (their number) | Value | on dataset | notes |
|---|---|---|---|
| ResNet-152 top-5 error | 3.57% | ImageNet test | 60.2 M params; single-model SOTA at publication |
| ResNet-152 top-1 error | 19.43% | ImageNet test | single-crop, 10-crop gives 19.43 / 18.71 |
| Plain-34 vs ResNet-34 | plain 28.54% vs ResNet 25.03% top-1 | CIFAR-10 / ImageNet | demonstrates degradation is fixed by skip |
| Ensemble (6 models, multi-scale, multi-crop) | 3.57% top-5 | ImageNet test | ILSVRC 2015 winning entry |

## 5. Strengths *(what I should borrow)*
1. **Identity skip** is the single most important architectural ingredient in modern CNNs — every EfficientNet MBConv, every ConvNeXt block, every Swin block carries the residual idea forward.
2. **Bottleneck block** at 50+ layers keeps parameter count manageable; we should default to bottleneck variants when stack depth > 34.
3. **He init + BN + SGD** recipe is reproducible without exotic optimisers — fits inside our 16 GB / 24-h training budget (RQ1).

## 6. Weaknesses / failure modes *(what they admit, and what they don't admit but I see)*
1. Identity skip needs **projection shortcut** when dimensions change → adds 1×1 conv params that don't always help; later work (DenseNet) showed concat skips can outperform additive skips.
2. BN inside every residual unit slows training on small batches and can interact poorly with quantization — relevant to RQ4.
3. They do *not* benchmark on medical imaging or low-light / smartphone capture conditions; direct transfer to ISIC 2018 / CP-AnemiC may need augmentation adjustments (see paper-note P3 EfficientNet for compound scaling and P6 SimCLR for aug composition).

## 7. Reproduction feasibility *(can I run this in < 24 GPU-h?)*
- Public code: **Yes** — original Caffe + Lua torch + many re-implementations (`torchvision.models.resnet50`, `timm:resnet50`). Re-train on ImageNet-1k in ~ 20–40 GPU-h on a single A100.
- Public weights: **Yes** — `torchvision` ships pretrained ResNet-50 (~98 MB) on ImageNet-1k.
- For our project: **we will not retrain from scratch** — we use torchvision / timm pretrained weights as the supervised baseline for RQ1.

## 8. Direct quotes worth keeping
> "When deeper networks are able to start converging, a *degradation problem* has been exposed: with the network depth increasing, accuracy gets saturated and then degrades rapidly." — §1

> "The degradation problem suggests that the optimizers might have difficulties in approximating identity mappings by multiple nonlinear layers." — §1

## 9. Idea(s) for EdgeMed-X *(be concrete)*
1. Use **ResNet-50 (torchvision pretrained)** as the canonical CNN baseline for Phase 1 ISIC 2018 sweeps; report size / latency / accuracy Pareto alongside EfficientNet-B0 and MobileNet-V3-Small.
2. Add a **bottleneck-block ablation** to the Phase 14 quantization sweep — bottlenecks are more quantisation-friendly than basic blocks because of the 1×1 projection.
3. Cite this paper as **\[1\]** in the literature review (Section 3 — Convolutional baselines).

## 10. Cross-references
- Connects to paper(s) in our spreadsheet: `[3]` EfficientNet (compound scaling complements depth), `[10]` DenseNet (concatenation skips), `[11]` ConvNeXt (modernised ResNet), `[17]` DeepLabV3+ (uses ResNet-101 as backbone).
- Topic folders related: `segmentation/` (ResNet backbones are default), `transformers/` (Swin borrows residual idea), `edge_ai/` (MobileNet-style bottlenecks descend from ResNet).
- Affects RQ: **RQ1** (baseline backbone), **RQ4** (size / latency envelope).

---

## After writing this note, append one row to `docs/phase_0/papers.csv`
- Done in Commit 1 (2026-07-20).
