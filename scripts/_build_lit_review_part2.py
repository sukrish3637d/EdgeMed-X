"""Build sections 3-8 of LITERATURE_REVIEW_v1.md — Phase 0 main deliverable."""
from pathlib import Path

p = Path("docs/phase_0/LITERATURE_REVIEW_v1.md")

# Sections 3-4: CNN baselines + Segmentation
sections_3_4 = """
## 3. Convolutional baselines *(≈ 2 pages)*

### 3.1 ResNet, EfficientNet, ConvNeXt — anchor citations

The convolutional backbone family we will sweep for **RQ1 (backbones)** is anchored by four papers. **ResNet** `[1]` (He et al. 2016) introduced identity skip connections that allow very deep networks (> 100 layers) to train without degradation — ResNet-152 hit 3.57 % top-5 error on ImageNet and remains the *baseline of record* for every later medical-imaging CNN. **DenseNet** `[10]` (Huang et al. 2017) replaces additive skips with **concatenation** inside dense blocks, achieving ResNet-152 accuracy with significantly fewer parameters; the cost is higher training memory due to feature concatenation. **EfficientNet** `[3]` (Tan & Le 2019) introduced a **compound scaling rule** that uniformly scales depth + width + resolution with a fixed ratio; EfficientNet-B7 reached 84.3 % top-1 at publication, and B0/B3 are the typical edge targets (compound-scaled MBConv blocks are INT8-friendly — see §8). **ConvNeXt** `[11]` (Liu et al. 2022) "modernises" a ResNet — large kernel 7×7, LayerNorm, GELU, fewer activations — to match transformer accuracy at similar FLOPs; ConvNeXt-T hits 82.1 % top-1.

### 3.2 Training recipes

Across `[1]`–`[11]`, the converged training recipe converges on:
- **Optimiser:** SGD with momentum 0.9 for ResNet/DenseNet/EfficientNet (matches ImageNet baselines); AdamW for ConvNeXt / ViTs (smooth LR landscape).
- **Augmentation:** random crop, horizontal flip, per-pixel mean subtraction, color jitter (mild) — `[6]` SimCLR found colour jitter matters more than architecture; `[3]` EfficientNet uses **AutoAugment** + **RandAugment** to push past 84 % top-1.
- **Regularisation:** weight decay 1e-4 (CNN), label smoothing 0.1 (EfficientNet / ConvNeXt), stochastic depth (ConvNeXt-S/B), drop-path.
- **Schedule:** cosine LR with linear warm-up, 5–10 epochs at the top.
- **Mixed precision:** AMP (fp16 weights, fp32 master) is now standard for ≥ ResNet-50; halves VRAM and roughly halves wall-clock.

These choices are reproduced in **`toolbox/vit/blocks.py`** and the per-task training scripts in `experiments/` for every Phase 1+ run.

### 3.3 ISIC 2018 leaderboard snapshot

The ISIC 2018 leaderboard is dominated by **EfficientNet-B5/B6 + attention** ensembles; mid-2024 SOTA sits around 0.95 balanced accuracy and 0.92 macro-F1. Crucially, **the top 10 entries all use ImageNet pretraining** — *no entry trains from scratch*. This is the empirical evidence behind our RQ2 SSL strategy: medical data is too small to learn good features without transfer.

### 3.4 What remains painful

- *Class imbalance* — melanoma ~1–2 %, dermatofibroma ~1 %, vascular ~1 %; naïve cross-entropy collapses minority recall. Solutions: class-weighted CE, focal loss `[3]` (EfficientNet's compound-scaled training used weighted sampling), or oversampling with augmentation.
- *Label noise* — inter-dermatologist agreement on lesion type is ~ κ = 0.6–0.7; binary "malignant vs benign" is more reliable than 7-way classification.
- *Generalisation across sites* — dermoscopic vs smartphone acquisition is a known covariate shift; Fitzpatrick17k (paper-note `[A6]` in `DATASET_SURVEY.md`) provides skin-tone labels for bias audit.
- *Calibration* — softmax confidence is poorly calibrated on medical images; temperature scaling + Platt scaling are common fixes but rarely reported in ISIC papers.

**RQ1 takeaway:** Use torchvision / timm pretrained backbones, anchor on EfficientNet-B0/B3 for the edge budget, report balanced accuracy + macro-F1 + per-class recall on a held-out test split, and add at least one fairness dimension (skin-tone or sex) when reporting.

---

## 4. Semantic segmentation for medical imaging *(≈ 1 page)*

### 4.1 U-Net and its descendants

**U-Net** `[2]` (Ronneberger et al. 2015) is the canonical medical-segmentation architecture: symmetric encoder–decoder with **concatenation skip connections** at every resolution, trained on as few as 30 annotated biomedical images via heavy elastic deformation augmentation. It won the ISBI 2015 cell-tracking challenge by a wide margin and still powers most modern medical segmenters (re-implemented cleanly in `repositories/unet/` as `milesial/Pytorch-UNet` and abstracted by `repositories/smp/` `smp.Unet`). **UNet++** `[16]` (Zhou et al. 2018) wires U-Nets of depths 1–4 together via dense skip connections + deep supervision; +3–6 IoU vs vanilla U-Net on small datasets but adds loss-weight tuning. **DeepLabV3+** `[17]` (Chen et al. 2018) uses **atrous spatial pyramid pooling (ASPP)** + a lightweight decoder; the MobileNetV2 backbone variant is the standard segmentation-on-phone target.

### 4.2 Loss functions: Dice vs Focal vs Lovász

For class-imbalanced medical segmentation, cross-entropy under-trains the lesion region. The standard fixes:
- *Dice loss* (Milletari et al. 2016) — directly optimises the Dice / IoU coefficient; gradient-friendly, scales-invariant.
- *Focal loss* (Lin et al. 2017) — down-weights easy-background pixels.
- *Lovász-Softmax* (Berman et al. 2018) — a smooth surrogate for IoU; effective for hard boundary cases.
- *Combo* — most ISIC 2018 Task 2 top entries use Dice + BCE; the toolbox defaults to 0.5 Dice + 0.5 BCE.

### 4.3 What ISIC 2018 Task 2 numbers look like

ISIC 2018 Task 2 (lesion boundary segmentation) top-10 leaderboard entries cluster around 0.90 IoU and 0.95 Dice. Top entries use EfficientNet-B3/B5 encoders + DeepLabV3+ or UNet++ decoders, with **heavy TTA (test-time augmentation)** at inference (8–16 flips / rotations). The 2 594 segmentation masks are notoriously *noisy at the boundary*; mean-IoU can vary by ± 2 points depending on how the boundary is dilated before evaluation.

### 4.4 Anemia use-case: segmentation of the palpebral region

For the conjunctival-pallor task `[8]`, a segmentation step (the *palpebral region ROI*) is a useful preprocessing that removes sclera / eyelash / skin pixels before the classifier. We treat this as an **auxiliary task** (not a separate model) — Phase 10 Multi-Task Learning will share a backbone between the anemia classifier and a tiny U-Net decoder that produces a 1-channel palpebral mask; the mask is then used as a *spatial prior* over the RGB input.

**RQ3 takeaway:** Use `smp.Unet(encoder_name='efficientnet-b0')` as the ISIC 2018 Task 2 baseline; use a 1-channel palpebral mask as the MTL auxiliary head in Phase 10.

---
"""

p.write_text(p.read_text(encoding="utf-8") + sections_3_4, encoding="utf-8", newline="\n")
print(f"Wrote sections 3-4. Total size now: {len(p.read_text(encoding='utf-8'))} chars")
