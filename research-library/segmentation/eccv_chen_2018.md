# Encoder-Decoder with Atrous Separable Convolution for Semantic Image Segmentation (DeepLabV3+)

**Authors:** Liang-Chieh Chen, Yukun Zhu, George Papandreou, Florian Schroff, Hartwig Adam
**Year:** 2018
**Venue:** ECCV 2018 (also arXiv:1802.02611)
**Topic folder:** `segmentation`
**Subtopic:** `deeplab_v3p`
**BibTeX key:** `chen2018deeplabv3p`
**Date you read it:** 2026-07-20
**Time spent:** ~25 min (skim)
**Reading depth:** standard

**One-line TL;DR:**
> DeepLabV3 with an added lightweight decoder: atrous spatial pyramid pooling (ASPP) on the encoder output, then a few convolutions to upsample — produces sharper boundaries than DeepLabV3's bilinear upsampling alone and runs at ~30 FPS.

---

## 1. Problem & motivation
- DeepLabV3 (Chen 2017) achieves strong accuracy but outputs at **stride-16**, then bilinearly upsamples 16× — produces blocky, blurred boundaries.
- Need a refinement step that recovers boundary detail without exploding compute.
- Can we add a small decoder on top of DeepLabV3 cheaply?

## 2. Method
- **Encoder:** modified Xception (or ResNet) backbone with **atrous (dilated) convolutions** in the last two blocks to keep output stride at 16 (vs standard stride 32) without losing receptive field.
- **ASPP module at the bottleneck:** 4 parallel atrous convolutions (rates 1, 6, 12, 18) + global average pooling — captures multi-scale context.
- **Decoder:** take encoder output + a low-level feature (from earlier in the encoder, e.g. stride-4) → concatenate → 2× conv → 4× bilinear upsample. Tiny — ~5 % of encoder compute.
- **Atrous separable convolution:** depthwise atrous + pointwise — 5× cheaper than dense atrous, marginal accuracy loss.
- Loss: pixel-wise CE on full-resolution logits.

## 3. Data
- Pretraining: ImageNet-1k (encoder).
- Evaluation: PASCAL VOC 2012 (semantic seg, 21 classes, ~10k train images), Cityscapes (19 classes).
- For Phase 2 ISIC: train from ImageNet-pretrained weights with single-channel output for binary lesion mask.

## 4. Results
| Metric (their number) | Value | on dataset | notes |
|---|---|---|---|
| DeepLabV3+ (Xception-65) | 89.0 % mIoU | PASCAL VOC | +2 over DeepLabV3 |
| DeepLabV3+ (Xception-71 ASPP) | 89.5 % mIoU | PASCAL VOC |  |
| DeepLabV3+ (MobileNetV2) | 82.1 % mIoU | Cityscapes | edge-friendly variant |
| Atrous separable conv | -1.5 % mIoU for 5× speed-up | PASCAL VOC | net positive trade |
| Inference FPS | 30 (Xception-65), 100 (MobileNetV2) | — | on Titan Xp |

## 5. Strengths *(what I should borrow)*
1. **SMP-supported:** drop-in via `smp.DeepLabV3Plus(encoder_name=..., encoder_weights="imagenet", classes=1)` — already in `requirements.txt`.
2. **MobileNetV2 encoder variant** is explicitly designed for low-latency inference — direct fit for our edge-deployment RQ4.
3. **Output stride = 16** means a single upsample block suffices; encoder features are already semantically rich.
4. **Boundary sharpness** is a known issue with vanilla U-Net on dermoscopic lesions; DeepLabV3+ should give better IoU on lesion borders.
5. **Strong Cityscapes baseline** — useful as a sanity check that the implementation is correct on a non-medical dataset before moving to ISIC.

## 6. Weaknesses / failure modes
1. **Stride-16 outputs → 16× memory** vs stride-32 encoders. With our 8 GB VRAM and 256×256 input this is fine, but at 512×512 the batch size halves.
2. **MobileNetV2 backbone is less accurate than ResNet-101** — the RQ4 latency budget dictates the trade-off.
3. **ASPP is sensitive to dilation rates** for tiny objects (< 10 px) — ISIC lesions are usually large enough (> 50 px) but fine-grained features (e.g. pigment network) may suffer.
4. **No self-attention / transformer blocks.** SegFormer (Xie 2021) and Mask2Former showed that adding a transformer decoder block improves coherence — useful later ablation.
5. **Multi-class segmentation requires extra care** with class-weighted CE; ISIC is binary so this doesn't bite us.

## 7. Reproduction feasibility
- Public PyTorch via `segmentation_models_pytorch`.
- Wall-clock on RTX 4050: DeepLabV3+ ResNet-34, ISIC-2018, 224×224, batch 16, 50 epochs ≈ 2.5 h. ✓ Feasible.
- Wall-clock MobileNetV2 variant ≈ 1 h.
- Inference latency: ~6 ms (MobileNetV2) / ~12 ms (ResNet-34) per 224×224 frame on RTX 4050.

## 8. Direct quotes worth keeping
> "The encoder module … computes feature maps by applying atrous convolution … allows us to enlarge the field-of-view … without increasing the number of parameters or the amount of computation." — *§3.2*

## 9. Idea(s) for EdgeMed-X
1. **RQ3 segmentation sweep:** include DeepLabV3+ alongside UNet++ — gives us the **atrous + ASPP** family in our comparison, vs the **nested-skip** family.
2. **RQ4 latency vs IoU table:** run DeepLabV3+ with 4 different encoders (MobileNetV2, ResNet-18, ResNet-34, EfficientNet-B0) on ISIC; report IoU + fps on RTX 4050 + fps on a Raspberry Pi 4 emulator. This is a primary contribution cell.
3. **Combine with SSL-pretrained encoder:** Phase 5/2 — replace ImageNet weights with MoCo-v2 pretrained encoder; re-measure IoU. Direct RQ2 × RQ3 interaction.
4. **Failure-mode flag:** for the anemia sub-phase (Phase 10), DeepLabV3+ is overkill — use UNet++ instead (smaller lesion scale).

## 10. Cross-references
- Connects to paper(s) in our spreadsheet: `[5]` Swin (encoder alternative), `[8]` ConvNeXt (encoder alternative), `[11]` TransUNet (transformer-CNN hybrid), `[13]` U-Net (the original), `[14]` UNet++ (companion method, different philosophy)
- Topic folders related: `xai` (Grad-CAM on DeepLabV3+ decoder), `classification` (encoder reuse), `deployment` (MobileNetV2 variant)
- Affects RQ: **RQ3** (primary), RQ1 (encoder choice), RQ4 (latency table), RQ2 (SSL pretraining)