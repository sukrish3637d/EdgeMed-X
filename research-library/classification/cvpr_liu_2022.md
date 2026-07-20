# A ConvNet for the 2020s

**Authors:** Liu, Mao, Wu, Feichtenhofer, Darrell, Xie
**Year:** 2022
**Venue:** CVPR (IEEE)
**Topic folder:** `classification`
**Subtopic:** `modernized_cnn_2020s`
**BibTeX key:** `liu2022convnext`
**Date you read it:** 2026-07-20
**Time spent:** ~10 minutes (skim of arXiv abstract + `timm` ConvNeXt-T reference card)
**Reading depth:** skim

**One-line TL;DR:**
> Systematically modernize a ResNet-50 using **Swin-style design choices** (depthwise convs, LayerNorm, GELU, larger kernels, fewer activations) and recover parity with Swin-T on ImageNet (82.0 % Top-1) while keeping the simplicity / efficiency of a plain ConvNet.

---

## 1. Problem & motivation *(why this paper exists)*
- After 2020, ViT/Swin variants dominated ImageNet leaderboards; the community asked: did ConvNets hit a ceiling, or were they just stuck in 2015 design choices?
- Authors answer the second: design a ConvNet using **Swin's design playbook** (macro / micro design stages), end up with a pure CNN that matches Swin-T at the same FLOPs.

## 2. Method *(what they actually do)*
- Start from ResNet-50; progressively apply: (1) macro design — stage ratio 1:1:3:1 → 3:3:9:3 + patch stem (4×4, stride 4); (2) ResNeXt-ify — depthwise conv + pointwise; (3) inverted bottleneck; (4) large 7×7 depthwise kernel; (5) replace BN → LayerNorm; (6) separate downsampling layers; (7) GELU + fewer activations.
- Loss: cross-entropy; AdamW + cosine schedule + stochastic depth + EMA.
- Resulting family: ConvNeXt-T (29 M, 4.5 GFLOPs), ConvNeXt-S, -B, -L, -X.

## 3. Data
- ImageNet-1k classification (+ ImageNet-22k pretraining for the larger models). Downstream COCO detection/segmentation, ADE-20k.

## 4. Results *(only what they actually report)*
| Metric (their number) | Value | on dataset | notes |
|---|---|---|---|
| Top-1 accuracy (ConvNeXt-T) | 82.1 % | ImageNet-1k | matches Swin-T (81.3 %) at ~same FLOPs |
| Top-1 accuracy (ConvNeXt-B) | 83.8 % | ImageNet-1k | |
| ADE-20k mIoU (ConvNeXt-T UPerNet) | 46.7 | ADE-20k | |
| COCO APbox (ConvNeXt-T Cascade Mask R-CNN) | 50.4 | COCO | |

## 5. Strengths *(what I should borrow)*
1. **Pure ConvNet**, so we get all the deployment-tooling maturity of ResNet/EfficientNet (ONNX, CoreML, TFLite) without giving up 2020-era accuracy.
2. Inverted-bottleneck + 7×7 depthwise design is INT8-friendly → directly relevant to Phase 14 quantization.
3. ConvNeXt-T is a great U-Net / FPN encoder (Phase 2 segmentation) — better accuracy/efficiency than Swin-T at comparable FLOPs on ADE-20k in their ablations.

## 6. Weaknesses / failure modes *(what they admit, and what they don't admit but I see)*
1. Bigger activation footprint than MBConv-EfficientNet at parity FLOPs → **worse on memory-bound edge NPUs** (Snapdragon / MediaTek Dimensity) at very small batch sizes.
2. No native hierarchical attention — for small objects / fine detail (ISIC segmentation) you may still want a transformer decoder head.
3. Modern aug recipe (Mixup, CutMix, RandAug, Random Erasing) is heavy; for tiny medical sets we should keep them off or apply only Mixup.

## 7. Reproduction feasibility *(can I run this in < 24 GPU-h?)*
- Public code: yes (official Meta PyTorch repo + `timm`).
- Public weights: yes, `timm.create_model('convnext_tiny.fb_in1k', pretrained=True)`.
- Compute footprint: < 1 GPU-h finetune on ISIC 2018; full ImageNet ~ 10–20 GPU-days.

## 8. Direct quotes worth keeping
> "We show that pure ConvNets can match — and even slightly outperform — Swin Transformers on both ImageNet classification and downstream tasks like COCO detection and ADE-20K segmentation, while being more efficient at inference." — *Abstract*

## 9. Idea(s) for EdgeMed-X *(be concrete)*
1. Add **ConvNeXt-T** to the RQ1 backbone sweep as the "modernized CNN" axis; head-to-head with Swin-T on ISIC 2018 should give us a clear CNN vs Transformer data point at similar FLOPs.
2. Use **ConvNeXt-T pretrained encoder** as the Phase 2 segmentation backbone (paired with UPerNet or U-Net decoder).
3. In Phase 14, document INT8 latency on ConvNeXt-T specifically — if it's tight, fall back to MBConv-EfficientNet; if comfortable, it's a strong candidate for the Phase 15 mobile demo.

## 10. Cross-references
- Connects to paper(s) in our spreadsheet: `[1]` (ResNet 2016), `[5]` (Swin-T 2021), `[10]` (DenseNet 2017), `[11]` (this row).
- Topic folders related: `segmentation` (encoder), `transformers` (parity comparison).
- Affects RQ: `RQ1` (backbone sweep), `RQ2` (parity-with-transformers ablation), `RQ3` (edge deployment).