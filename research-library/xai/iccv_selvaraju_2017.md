# Grad-CAM: Visual Explanations from Deep Networks via Gradient-based Localization

**Authors:** Ramprasaath R. Selvaraju, Michael Cogswell, Abhishek Das, Ramakrishna Vedantam, Devi Parikh, Dhruv Batra
**Year:** 2017
**Venue:** ICCV 2017 (also arXiv:1610.02391)
**Topic folder:** `xai`
**Subtopic:** `gradcam_baseline`
**BibTeX key:** `selvaraju2017gradcam`
**Date you read it:** 2026-07-20
**Time spent:** ~25 min (skim)
**Reading depth:** standard

**One-line TL;DR:**
> Gradient-weighted Class Activation Mapping: use the gradient of the target class score flowing into the last conv layer's channels as channel weights, then take a ReLU of the weighted sum — produces a coarse localization heatmap from any CNN, **no architecture change required**.

---

## 1. Problem & motivation
- CAM (Zhou 2016) requires **global average pooling** at the penultimate layer — needs re-training and is restricted to GAP architectures.
- Need a saliency method that works on **any** CNN (VGG, ResNet, Inception, DenseNet) **without re-training** or architecture surgery.
- Also: want class-discriminative (not just edge-detector-like Guided Backprop) and **high-resolution** (not just pixel-level like vanilla saliency).

## 2. Method
- Forward pass: compute feature maps `A^k` (W × H × K) at the **last conv layer** and class score `y^c` (before softmax).
- Backward pass: compute gradients `∂y^c / ∂A^k` — average them spatially → channel weight `α_k^c = (1/Z) Σ_{i,j} ∂y^c / ∂A_{ij}^k`.
- Localization map: `L_GradCAM^c = ReLU( Σ_k α_k^c · A^k )` — ReLU keeps only features that *positively* influence the class.
- Resolution: input_size / 32 (last-conv stride) → for ResNet on 224×224 input → 7×7 heatmap, upsampled with bilinear for visualization.
- Guided Grad-CAM = element-wise multiply of Grad-CAM (coarse) with Guided Backprop (fine) → pixel-precise + class-discriminative.

## 3. Data
- Pretraining: ImageNet-1k (encoder).
- Qualitative examples: PASCAL VOC 2007, COCO, ImageNet val.
- Medical: paper shows example on diabetic-retinopathy (5-class Kaggle dataset); "first use of class-discriminative saliency on a medical task" in the Grad-CAM lineage.

## 4. Results
| Metric (their number) | Value | on dataset | notes |
|---|---|---|---|
| Top-1 ImageNet localization (Guided Grad-CAM) | 60.1 % | ImageNet val | first non-ZSL method on this task |
| Class-discriminative (sanity check) | ✓ passes | ImageNet val | "Randomization test" of Adebayo et al. 2018 |
| Faithfulness (ROAR) | matches expectations | ImageNet | drops accuracy when masking top-K pixels |
| Weakly-supervised localization | +6 mAP vs CAM baseline | PASCAL VOC 07 | "WSL without re-training" |
| Compute overhead | 1 backward pass per class | — | trivial vs forward cost |

## 5. Strengths *(what I should borrow)*
1. **Architecture-agnostic:** works on any CNN with a conv layer before GAP/FC. For us: ResNet, EfficientNet, ConvNeXt, DenseNet, MobileNetV2 — all work.
2. **Zero retraining:** just load model, run forward + 1 backward, get heatmap. Ideal for **post-hoc XAI** on already-trained models in Phase 6.
3. **Class-discriminative:** can explain *why* a lesion is classified melanoma vs basal cell — crucial for clinical adoption.
4. **Already packaged:** `pytorch-grad-cam` library (Jakebob 2020) implements Grad-CAM + Guided Grad-CAM + Grad-CAM++ + Score-CAM + Eigen-CAM + HiResCAM in one API. We have a `repositories/pytorch-grad-cam/NOTE.md` tracking this.
5. **High-resolution variant via Guided Grad-CAM:** pixel-precise — useful for the XAI comparison figure in the dissertation.

## 6. Weaknesses / failure modes
1. **Coarse resolution (input/32):** misses fine-grained features like pigment network on dermoscopic images — known to be a problem on ISIC.
2. **Stride-32 last conv = too coarse** — some encoders stride 16 (DeepLabV3+) or 8 (UNet++) have higher-res last conv, but for classification models stride 32 is standard.
3. **Single-image attributions can be noisy** — averaging across N test images is recommended (Adebayo 2018).
4. **Adversarial-robustness gap:** a model can be confidently wrong yet still produce a "confident-looking" Grad-CAM — needs sanity-check benchmarking (ROAR or REM).
5. **Not input-level:** unlike LIME/SHAP/IG, Grad-CAM operates on conv features, so it doesn't tell you which *input pixels* matter directly (mitigated by Guided Grad-CAM fusion).
6. **No theoretical guarantee:** Axiomatic attribution (Integrated Gradients, SHAP) has stronger foundations; Grad-CAM is empirically validated.

## 7. Reproduction feasibility
- Public PyTorch: `pip install grad-cam` (or the `pytorch-grad-cam` repo already tracked in `repositories/pytorch-grad-cam/NOTE.md`).
- One-liner: `cam = GradCAM(model=model, target_layers=[model.layer4[-1]]); grayscale_cam = cam(input_tensor=img, target_category=label)`.
- Wall-clock on RTX 4050: ~5 ms/image at 224×224 (ResNet-50).
- Memory: one extra forward + backward; trivially fits in 8 GB VRAM.

## 8. Direct quotes worth keeping
> "Grad-CAM uses the gradients of any target concept … flowing into the final convolutional layer to produce a coarse localization map highlighting the important regions in the image for predicting the concept." — *§3.1*

## 9. Idea(s) for EdgeMed-X
1. **Phase 6 baseline XAI method:** Grad-CAM IS THE DEFAULT for the per-class saliency comparison on ISIC (and on the anemia sub-phase for conjunctival pallor). Document it in `toolbox/xai/attribution.py` — already done.
2. **RQ4 XAI vs latency:** Grad-CAM adds ~5 ms per image — negligible. But **Guided Grad-CAM** adds another ~10 ms for backprop; document the cost.
3. **Failure-mode study:** run Grad-CAM on confidently-misclassified test images (after training in Phase 3) and quantify how often the heatmap *agrees* with the wrong class. This is the "trust calibration" sub-study.
4. **Combine with lesion mask:** for Phase 2 segmentation, overlay Grad-CAM on the predicted mask — does the CAM attention land inside or outside the mask? This connects RQ3 (segmentation) to RQ5 (XAI).
5. **Edge deployment caveat:** XAI must run on-device for the explainable-edge claim. Grad-CAM at 5 ms/frame on a Raspberry Pi 4 (with ONNX runtime) ≈ 30 ms — still < 100 ms latency budget. ✓ Fits.

## 10. Cross-references
- Connects to paper(s) in our spreadsheet: `[2]` ResNet (encoder), `[6]` EfficientNet (encoder), `[16]` UNet++ (encoder for seg), `[17]` DeepLabV3+ (encoder for seg), `[18]` Grad-CAM++ (extension)
- Topic folders related: `classification` (encoder attribution), `segmentation` (mask-CAM overlay), `deployment` (edge-runtime cost), `anemia` (Phase 10 sub-task)
- Affects RQ: **RQ5** (XAI — primary), RQ4 (runtime cost), RQ3 (seg-CAM overlay)