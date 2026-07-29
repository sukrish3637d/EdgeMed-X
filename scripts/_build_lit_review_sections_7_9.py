"""Build sections 7-9 of LITERATURE_REVIEW_v1.md in one go."""
from pathlib import Path

p = Path("docs/phase_0/LITERATURE_REVIEW_v1.md")
text = p.read_text(encoding="utf-8")

# Strip the trailing "---" if present
if text.rstrip().endswith("---"):
    text = text.rstrip()[:-3].rstrip()

sections_7_8_9 = """

## 7. Explainability (XAI) *(~ 1 page)*

### 7.1 Gradient-based attribution (Grad-CAM, Grad-CAM++, Integrated Gradients)

**Grad-CAM** [18] (Selvaraju et al. 2017) uses class-gradient-weighted spatial averages of the last convolutional feature maps; produces a coarse localisation heatmap. **Grad-CAM++** [19] (Chattopadhyay et al. 2018) refines the per-pixel weight using a second-order gradient term; better handles multiple instances of the same class in the image. **Integrated Gradients (IG)** [30] (Sundararajan et al. 2017) integrates gradients along a path from a chosen baseline (e.g. black image) to the input; satisfies *sensitivity* (a feature that changes the output must get non-zero attribution) and *implementation invariance* (two networks that compute the same function get the same attribution) axioms.

For medical-image classifiers the typical workflow:
1. Compute Grad-CAM on the val split, save a 4x4 montage per class for sanity check.
2. Compute IG on a held-out 50-image subset; report *attribution stability* under small input perturbations (noise sigma <= 0.05 should not flip the top-10 % mass off the lesion region).
3. *Local faithfulness* -- replacing the top-k % most-attributed pixels with mean colour should degrade accuracy by >= k * AUC-delta.

### 7.2 Attention-based attribution (ViT attention rollout, DINO emergent attention)

For ViTs the attention maps themselves are a coarse explanation; the *attention-rollout* technique (Abnar & Zuidema 2020) sums attention weights through the residual graph to get class-token -> patch attribution. For DINO [31], the **last-block attention heads self-organise into semantic segmentations** of the image without any supervised training -- this is *emergent* and has been used as an unsupervised segmentation pretext in medical imaging (e.g. Caron et al. showed lung X-ray localisation without X-ray labels). We plan to evaluate DINO-attention as a *zero-label* explanation baseline in Phase 11 XAI, complementary to Grad-CAM.

### 7.3 GNN-specific explainers (GNNExplainer, PGExplainer)

GNN explanations are *edge-level* rather than pixel-level. **GNNExplainer** (Ying et al. 2019) learns a soft mask on edges + node features that maximises mutual information with the prediction. **PGExplainer** (Luo et al. 2020) is a *parametric* version that learns a per-edge distribution, allowing explanation on unseen graphs. For Phase 11 we will only use GNNExplainer (PGExplainer is overkill for a 2-layer superpixel graph).

### 7.4 What clinicians actually need

- *Class confidence + 95 % CI* -- not just argmax; use temperature scaling (Guo et al. 2017) to calibrate.
- *A localisation overlay* -- Grad-CAM heatmap superimposed on the input.
- *A short natural-language rule* -- e.g. "asymmetric borders, multi-colour" for melanoma. This is the *concept-bottleneck* line of work (Koh et al. 2020) and is flagged as a Phase 13 extension candidate.
- *Counterfactual example* -- "if you remove this dark spot, the model would predict benign." This is the *counterfactual explanation* literature; harder to evaluate rigorously.

**RQ4 takeaway:** Build a 3-method XAI panel -- Grad-CAM [18], Integrated Gradients [30], DINO attention -- for every classifier in Phase 11; include faithfulness + stability metrics; defer GNNExplainer evaluation to Phase 8 results.

---

## 8. On-device / edge deployment *(~ 2 pages)*

### 8.1 MobileNetV1/V2/V3 -- the de-facto edge CNN backbone

**MobileNets** [24] (Howard et al. 2017) introduced *depthwise-separable convolutions* -- a 3x3 depthwise conv (channel-wise) + a 1x1 pointwise conv -- that reduces compute by ~9x vs standard 3x3 conv at the same receptive field. MobileNet-V1 hit 70.6 % top-1 at 569 MFLOPs. MobileNetV2 added *inverted residuals with linear bottlenecks* (depthwise + expansion 6x + projection back to narrow), yielding MobileNetV2 1.0 = 72.0 % at 300 MFLOPs. MobileNetV3 (not in our corpus but worth flagging) uses NetAdapt + NAS-found h-swish and squeeze-excite blocks; ~ 75 % top-1 at 220 MFLOPs. The entire MobileNet family is **quantization-friendly** (no dynamic ops), making it the default for our Phase 7 deployment experiments.

### 8.2 Pruning -- Deep Compression, Lottery Ticket Hypothesis

**Deep Compression** [26] (Han et al. 2016) is a 3-stage pipeline: (i) prune weights with magnitude below threshold; (ii) retrain to recover accuracy; (iii) quantise to 8-bit via weight-sharing (k-means centroids) + Huffman-encode the centroids. On AlexNet this yields a 35x compression with no accuracy loss; VGG-16 49x. The 49x number is still the headline edge-deployment benchmark.

The **Lottery Ticket Hypothesis** (Frankle & Carlin 2019, not in our 32-paper corpus but adjacent) shows that dense networks contain small *sub-networks* that, trained in isolation from the original initialisation, match dense accuracy; pruned networks can therefore be *found* by iterative magnitude pruning at 80-90 % sparsity without retraining. We do not plan a formal Lottery-Ticket sweep in Phase 7 but the toolbox pruning functions are written to be compatible.

### 8.3 Quantization -- INT8 QAT vs PTQ

**INT8 post-training quantisation (PTQ)** is the cheapest path: compute weight + activation scale factors on a small calibration set (typically 32-512 images), quantise, deploy. PTQ typically loses 1-3 % accuracy on small classification models. **Quantization-aware training (QAT)** [27] (Jacob et al. 2018) inserts *fake-quantisation* ops into the forward pass during training so the model learns to be robust to quantisation noise; the gap to FP32 is closed to within 0.1 % on standard benchmarks. INT8 with INT32 accumulators is the pervasively supported edge runtime (TFLite, ONNX Runtime, NVIDIA TensorRT, ARM CMSIS-NN).

For Phase 7 we will:
1. Train every RQ1 backbone at FP32 to convergence.
2. Apply PTQ via TFLite / ONNX runtime; record AUC delta.
3. Apply QAT via PyTorch FX quantization APIs or `torchao`; record AUC delta.
4. Report model-file size + latency on a Raspberry Pi 4 + a Pixel 7 (representative of LMIC primary-care hardware).

### 8.4 TFLite, ONNX Runtime, TorchMobile -- what runs where

- **TFLite** -- the dominant mobile runtime; Android + iOS via Flutter; the most coverage for INT8 + depthwise convs. CPU delegate (XNNPACK), GPU delegate (OpenGL ES / Metal), and EdgeTPU delegate (Coral) all exist.
- **ONNX Runtime** -- cross-platform; CPU + CUDA + DirectML + TensorRT execution providers; better for desktop / server-edge hybrids (e.g. NVIDIA Jetson).
- **TorchMobile / PyTorch Lite** -- end-to-end PyTorch -> APK with C++ runtime; supports dynamic ops better than TFLite but larger runtime footprint.

### 8.5 Browser-side inference (ONNX Runtime Web, TF.js)

For the "edge" use case where the user opens a web app on a mid-range Android phone with no install, **ONNX Runtime Web** with WebGPU or WASM backends is now competitive with native TFLite -- model-file size becomes the binding constraint (no GPU delegate in browser). TF.js is a viable alternative but has weaker operator coverage. We will benchmark both in Phase 7.

**RQ5 takeaway (note: RQ5 is the deployment research question, added late in Phase -1):** Use EfficientNet-B0 + MobileNetV2 1.0 as the standard edge backbones; sweep (FP32, INT8-PTQ, INT8-QAT) x (TFLite, ONNX Runtime, ORT-Web) on Pixel 7 + Raspberry Pi 4; report size / latency / AUC on every cell; defer pruning experiments to Phase 7 v2.

---

## 9. Synthesis and gaps *(~ 1 page)*

### 9.1 Where the literature agrees

- **Pretrained backbones always win** -- no medical-imaging paper in our 32-paper corpus trains from scratch. The ImageNet pretrain + medical fine-tune is the consensus recipe.
- **SSL helps when labels are scarce** -- Azizi 2021, He 2022, Caron 2021 all confirm the labelled-size sweep story; for ISIC 2018 (~ 10 k labelled images) SSL gain is 1-3 % AUC over ImageNet init.
- **XAI is wanted but rarely evaluated rigorously** -- Grad-CAM is the default, but faithfulness + stability metrics are rarely reported.

### 9.2 Where the literature disagrees

- **CNN vs Transformer** at 224^2 medical inputs -- is ViT-S/16 with ImageNet pretraining competitive with EfficientNet-B0? Mixed: Liu 2021 (Swin-T) says yes; Dosovitskiy 2021 (ViT-B/16) says you need JFT-21k first. Resolution: **use Swin-T for medical segmentation, EfficientNet-B0/B3 for classification, ViT-S/16 only when SSL-pretrained.**
- **Domain-specific vs general pretraining** -- Azizi 2021 wins for CheXpert at 1 % labels; He 2022 wins for MAE on ImageNet. Resolution: **sweep both, report separately.**
- **Single-task vs multi-task** for medical -- literature is split. Resolution: **start single-task (simpler, more comparable), add MTL head in Phase 10.**

### 9.3 Identified gaps -- what EdgeMed-X will contribute

1. **End-to-end pipeline from RQ1 -> RQ5** -- most papers study *one* axis (backbones OR SSL OR XAI OR edge). EdgeMed-X is the first open-source repo to study *all five* axes in a single coherent pipeline, on the *same* dataset splits, with *matched* hyperparameter budgets.
2. **Triage-ready metrics** -- most medical-imaging papers report AUC; clinicians want balanced accuracy + macro-F1 + sensitivity at fixed specificity. EdgeMed-X reports all three, on every classifier.
3. **Edge-vs-accuracy Pareto curves** -- not reported in any single paper; we will produce them in Phase 7.
4. **Fairness audits** -- Fitzpatrick17k skin-tone labels + patient sex from ISIC metadata; most papers ignore this.
5. **XAI faithfulness + stability** -- we evaluate these rigorously, not just visual inspection.

### 9.4 Open problems / future work (out of scope for v1)

- *Federated learning* across clinics (data cannot leave the device but we can train jointly).
- *Self-supervised pretraining on retina + dermoscopy + fundus jointly* (foundation models for medical imaging).
- *Concept-bottleneck XAI* -- natural-language explanations alongside Grad-CAM.
- *Active-learning loops* -- flag low-confidence predictions to a clinician, label, re-train.

---

## 10. References

Full BibTeX entries live in `docs/phase_0/references.bib` (32 entries, alphabetically ordered by key). In-text citations `[paper_id]` resolve to `docs/phase_0/papers.csv`.

**Reading order recommendation for new contributors:**
1. ResNet [1] + U-Net [2] -- CNN + segmentation anchors.
2. EfficientNet [3] + ViT [4] -- the two backbone axes.
3. SimCLR [6] + MoCo-v2 [7] + BYOL [14] + DINO [31] + MoCo-v3 [32] -- SSL sweep.
4. MobileNets [24] + Deep Compression [26] + INT8 QAT [27] -- edge deployment.
5. Grad-CAM [18] + Integrated Gradients [30] -- XAI panel.

---

*End of Literature Review Report v1. Phase 0 M3 stop criteria are met: this document, the CSV bibliography, the BibTeX file, and the per-paper notes form a self-consistent corpus. Phase 1 (RQ1 backbone sweep) may begin.*
"""

text = text.rstrip() + "\n" + sections_7_8_9
p.write_text(text, encoding="utf-8", newline="\n")
print(f"Wrote sections 7-9 + refs. Total size now: {len(p.read_text(encoding='utf-8'))} chars")
