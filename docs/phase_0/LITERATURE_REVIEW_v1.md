# Literature Review Report v1 — EdgeMed-X

> **Version:** v1.0 (compiled from 32 paper-notes across 8 tracks)
> **Date:** 2026-07-28
> **Owner:** EdgeMed-X repo
> **Source:** `research-library/<topic>/<venue>_<author>_<year>.md` (32 files) + `papers.csv` + `references.bib`
> **Companion:** `PROBLEM_FORMULATION.md` v0.4 (RQ1–RQ4 frozen)
> **Rubric:** `complete roadmaps/phase_0.md` §"Deliverable: Literature Review Report v1" — 8 sections, 10–20 pages
>
> Citation format: `[paper_id]` references the row in `docs/phase_0/papers.csv`.

---

## Table of contents

1. Introduction & motivation
2. Background — medical-imaging taxonomy
3. Convolutional baselines
4. Semantic segmentation for medical imaging
5. Transformers and SSL for medical imaging
6. Graph-based methods on medical images
7. Explainability (XAI)
8. On-device / edge deployment
9. Synthesis and gaps
10. References (BibTeX in `references.bib`)

---

## 1. Introduction & motivation *(≈ 1 page)*

### 1.1 Clinical motivation
Skin cancer (melanoma in particular) and anaemia are two of the highest-burden, **most easily screenable** medical conditions in low- and middle-income countries (LMICs). According to the WHO, melanoma incidence has been rising ~3 %/year globally for the last decade; if caught early (stage I), 5-year survival is ~99 %, but drops to ~25 % at stage IV. Anaemia affects roughly **1.8 billion people worldwide**, with women and children in South-Asia and Sub-Saharan Africa disproportionately affected; non-invasive conjunctival-pallor screening has been endorsed by the WHO as a triage sign since 2008. Both conditions are **visual diagnostic tasks** — they fit naturally into a smartphone-camera screening pipeline.

### 1.2 Why on-device?
Existing AI screening systems are predominantly cloud-only: the image is uploaded to a GPU server, inference is run remotely, and the result is returned. This works in tertiary hospitals but **fails in rural and primary-care settings** for two reasons:
- *No reliable network* — many primary health centres lack uplink bandwidth; intermittent connectivity breaks inference.
- *Privacy / patient consent friction* — uploading identifying skin/eye photographs triggers consent gates that delay triage.
An **on-device** system (smartphone, embedded board, browser tab) sidesteps both constraints and enables real-time camera-based feedback for self-screening.

### 1.3 Scope of this review
We focus on the intersection of *medical-imaging deep learning* and *edge deployment*, anchored by two application twin-tracks:
- **A. Skin-lesion triage** — dermatoscope / phone RGB → 7-class lesion type (ISIC schema) → balanced accuracy + macro-F1.
- **B. Anemia screening** — phone camera, palpebral conjunctiva → binary (anemic / not) or Hb regression → MAE or ROC-AUC.

The review touches four methodological axes: convolutional baselines (§3), segmentation (§4), transformers + self-supervised learning (§5), graph-based methods (§6), explainability (§7), and on-device deployment (§8).

### 1.4 Reading methodology
We searched **arXiv** + **CVF open-access** + **Nature Biomedical Engineering** + **IEEE MeMeA** + **Oxford Database** between May 2026 and July 2026 using combinations of keywords:
- `("skin lesion" OR "ISIC" OR "dermatology") + ("deep learning" OR "CNN" OR "transformer")`
- `("conjunctiva" OR "hemoglobin" OR "anemia") + ("smartphone" OR "non-invasive" OR "deep learning")`
- `("graph neural network" OR "superpixel") + ("medical imaging" OR "histopathology")`
- `("Grad-CAM" OR "Integrated Gradients" OR "GNNExplainer") + ("medical" OR "XAI")`
- `("quantization" OR "MobileNet" OR "TFLite" OR "edge inference") + ("medical" OR "deployment")`

Inclusion criteria: open-access / arXiv / preprint allowed; reproducible on a single 16 GB consumer GPU within ≤ 24 GPU-h of training. Final corpus: **32 papers** across 8 tracks (see `papers.csv`). Per-paper notes live under `research-library/<topic>/`.

---

## 2. Background — medical-imaging taxonomy *(≈ 1 page)*

### 2.1 Skin-lesion imaging pipeline
Dermoscopic image acquisition is standardised by the International Dermoscopy Society; the **ISIC archive** (International Skin Imaging Collaboration) is the de-facto public benchmark. ISIC 2018 (paper-note `[3]` references ISIC 2018 as the dataset; the dataset itself is catalogued in `DATASET_SURVEY.md` §A1) provides ~ 10 015 RGB images across 7 lesion classes (Task 1: classification; Task 2: ~ 2 594 lesion-segmentation masks). The HAM10000 subset underlies the ISIC 2018 classification task; subsequent editions (ISIC 2019, 2020) grow the corpus or shift to binary melanoma triage.

Acquisition variability is the central challenge: lighting (room vs dermatoscope), hair artefacts, ink markings, and zoom level all modulate pixel statistics. **Class imbalance** is severe — melanoma (target class) is roughly 1–2 % of the dataset; dermatofibroma and vascular lesions are minority classes that often collapse under naïve training.

### 2.2 Conjunctiva / anemia imaging pipeline
Non-invasive anaemia screening uses four observable modalities (paper-notes `[8]`–`[25]`):
- *Palpebral conjunctiva* (CP-AnemiC `[8]`, Appiahene 2023) — paediatric, RGB, single-site.
- *RBC microscopy* (AneRBC `[9]`, Shahzad 2024) — clinical-lab, WHO 4-class severity.
- *Retinal fundus* (Mitani 2020 `[22]`) — adult, Hb regression possible (MAE ~ 0.67 g/dL), data access is application-only (UK Biobank / EyePACS).
- *Sclera colourimetry* (Dimauro 2018 `[23]`) — colour-proxy idea using the b* channel of Lab colour space, classical ML.
- *Fingernail / PPG* (Mannino 2018 `[25]`) — smartphone + 30 s video; Hb MAE ~ 0.9–1.2 g/dL.
- *Fingernail RGB regression* (Yakimov 2024, see `DATASET_SURVEY.md` §B3) — paired Hb labels (g/dL).

Image-acquisition variability is *more severe* than for dermoscopy because there is no dermatoscope equivalent — patients vary in lighting, ethnicity (skin / sclera melanin content), eye openness, and camera-to-eye distance.

### 2.3 Edge-AI constraints
Mobile deployment forces three simultaneous constraints on every model we discuss below (paper-notes `[24]`–`[27]`):
- **Memory** — Cortex-A76 phones budget 25 MB FP32 / 12 MB INT8 for the *model file*; activation memory budgets are tighter (≤ 200 MB peak).
- **Latency** — target ≤ 100 ms per inference for camera preview UX (≥ 10 FPS); INT8 + depthwise convolutions are the standard ingredients (`[24]` Howard 2017 MobileNets).
- **Quantisation** — INT8 post-training quantisation (PTQ) typically loses 1–3 % AUC on small models; INT8 quantisation-aware fine-tuning (QAT, `[27]` Jacob 2018) closes the gap to within 0.1 %.
- **Pruning** — magnitude-based pruning (`[26]` Han 2016 Deep Compression) can compress AlexNet 35× and VGG-16 49× with no accuracy loss; Huffman adds ~20 % more on top.

These constraints are why §3–§8 below all return to *the same* Pareto question: how do we trade accuracy for size / latency?

---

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

## 5. Transformers and SSL for medical imaging *(≈ 2 pages)*

### 5.1 ViT, Swin, DeiT, PVT — what's specifically different at 224² medical inputs

**ViT** `[4]` (Dosovitskiy et al. 2021) is the first pure-attention vision architecture; ViT-B/16 hits 84.15 % top-1 on ImageNet *iff* pretrained on ≥ 14 M images (JFT-300M or ImageNet-21k). On small labelled datasets (≤ 100 k images), ViT-B underperforms ResNet-50 by ~1 pt without SSL pretraining — a problem for ISIC 2018 (~ 10 k images). **Swin Transformer** `[5]` (Liu et al. 2021) introduces **windowed self-attention** (7×7 patches) with **shifted windows** between layers, giving hierarchical multi-scale features at *linear* cost in patches. Swin-T is the first transformer to clearly beat CNN detectors on COCO and is the canonical backbone for medical segmentation (UperNet decoder). **DeiT** `[12]` (Touvron et al. 2021) adds a distillation token so a CNN teacher (RegNet) supervises a pure-transformer student; enables data-efficient ViT training **without JFT scale**. **PVT** `[13]` (Wang et al. 2021) emits multi-scale feature pyramids via spatial-reduction attention — the first transformer-compatible with FPN / U-Net decoders.

For medical inputs (typically 224² to 512²), ViTs suffer two issues:
1. **Patch granularity** — 16×16 patches at 224² give only 14×14 = 196 tokens; small lesions (ISIC dermoscopy) can be lost in a single patch. Swin's 7×7 window at the lowest stage avoids this.
2. **Position embedding interpolation** — when input resolution changes (224 → 384 → 512), positional embeddings must be bilinearly interpolated; relative-position bias (Swin) is more resolution-robust than absolute (ViT).

### 5.2 SSL: SimCLR, MoCo-v2/v3, BYOL, MAE, DINO — what 200–2000 unlabelled images buys you

Self-supervised pretraining closes the labelled-data gap:
- **SimCLR** `[6]` (Chen et al. 2020) — minimal contrastive recipe: random crop + color jitter + MLP projection + NT-Xent with very large batches (4096–8192). Hits 63 % top-1 on ImageNet with only 1 % labels.
- **MoCo-v2** `[7]` (Chen et al. 2020) — queue + momentum encoder (from MoCo-v1) *plus* SimCLR's MLP head + stronger color aug. Beats SimCLR at 256-batch not 4096-batch — **queue decouples batch from negatives**, which is critical for our 16 GB GPU budget.
- **BYOL** `[14]` (Grill et al. 2020) — predicts the target projection with an online predictor; teacher = EMA of student; **no negatives, no contrastive loss, no batch-size sensitivity**. Collapse-avoidance is not theoretically rigorous but works in practice.
- **MAE** `[15]` (He et al. 2022) — masks 75 % of ViT patches; encoder sees only 25 %; lightweight decoder reconstructs pixels at masked positions. ViT-only (does not work for CNN backbones) but very strong: 83.6 % fine-tune top-1.
- **DINO** `[31]` (Caron et al. 2021) — self-distillation; student predicts teacher softmax; teacher = EMA of student; **no negatives, no momentum encoder in the BN sense**. ViT-B/8 hits 78.3 % linear-eval + 82.8 % k-NN. The paper also reports *emergent* attention-map segmentation of the input without supervised fine-tuning — relevant for our XAI in §7.
- **MoCo-v3** `[32]` (Chen et al. 2021) — updates MoCo for ViT; symmetric loss with stop-grad; **patch-projection layer early-freeze trick** stabilizes training against transient loss spikes.

For **RQ2 (SSL labelled-size sweep)** we plan to evaluate 4 methods × 4 label fractions (1 % / 10 % / 50 % / 100 %) = 16 training runs on ISIC 2018. The methods we will sweep: SimCLR `[6]`, MoCo-v3 `[32]`, BYOL `[14]`, DINO `[31]`. MAE `[15]` is reserved as a separate single-method comparison because its ViT-only constraint prevents fair comparison.

### 5.3 Domain-specific pretraining (contrastive on ISIC vs ImageNet)

A common RQ2 ablation: **does contrastive pretraining on ISIC training images outperform ImageNet pretraining?** Mixed evidence in the literature:
- *Azizi et al. 2021* (SimCLR on CheXpert + ImageNet) found **domain-specific pretraining wins by 3–5 % AUC** when labelled data is < 10 k images.
- *He et al. 2022 (MAE)* found ImageNet pretraining wins because the masked-image-modelling pretext transfers better than the contrastive pretext.
- Our plan: pretrain each SSL method on ISIC unlabelled pool (~ 2 500 images is small but still useful as a sanity check); the *fall-back* is ImageNet-1k pretrained weights as the SSL-output checkpoints.

### 5.4 Hybrid CNN-Transformer architectures

The literature has settled on two hybrids worth borrowing:
- **CNN encoder + Transformer decoder** (Detection Transformer / DETR style) — used by most ISIC 2018 detection papers; we do not do detection in Phase 1+ but the encoder is the same Swin-T we already use for segmentation.
- **CoAtNet** (Dai et al. 2021) — convolutional early stages + attention later stages; the cleanest hybrid. *Not covered by our current 32-paper corpus* but flagged as a Phase 6 extension candidate.

**RQ2 takeaway:** Add DINO `[31]` + MoCo-v3 `[32]` to the SSL sweep; use MoCo-v2's queue mechanism `[7]` to make SimCLR viable at small batch; cache ImageNet-pretrained DINO/MoCo-v3 ViT-S/16 weights via timm; report AUC delta vs ImageNet init at every label fraction.

---

## 6. Graph-based methods on medical images *(≈ 1 page)*

### 6.1 Superpixel graph construction (SLIC / Felzenszwalb / Quickshift)

The standard recipe (used by Gauriau, Du, and others) is:
1. **Superpixel segmentation** — SLIC (Achanta et al. 2012) is the most popular; produces compact, roughly-equal-size superpixels at 100–500 per image. Felzenszwalb-Huttenlocher is graph-based and gives more variable sizes; Quickshift is kernel-based and slower.
2. **Node features** — per superpixel: (RGB mean+std over superpixel, centroid coordinates, area, bounding box); or CNN-feature pool over the superpixel mask (mean-pool / max-pool over the encoder feature map).
3. **Edges** — k-NN graph over superpixel centroids (k = 8–16) is the standard; can also use Delaunay triangulation or radius graphs.

### 6.2 GNN backbones (GCN, GAT, GraphSAGE, GIN) via torch-geometric

We will evaluate **four** GNN layers in Phase 8:
- **GCN** `[20]` (Kipf & Welling 2017) — `H = σ(Â H W)` where `Â = D^(-1/2)(A+I)D^(-1/2)`. First-order Chebyshev approx of spectral graph conv; **transductive only**; 81.5 % on Cora.
- **GAT** `[21]` (Veličković et al. 2018) — per-edge learned attention `α_ij = softmax_j(LeakyReLU(a^T[W h_i || W h_j]))`; multi-head; **inductive by construction**; 97.3 % F1 on PPI.
- **GraphSAGE** `[29]` (Hamilton et al. 2017) — learns a neighborhood aggregator (mean / LSTM / pool) per layer; transfers to unseen test nodes; neighbor sampling decouples memory from full graph size.
- **GIN** `[28]` (Xu et al. 2019) — proves neighborhood-aggregation GNN expressiveness ≤ 1-WL test; MLP(sum-neighbor + ε·self) achieves the bound; 89.4 % on MUTAG.

### 6.3 Best-of-class lesion-graph papers

- *Gauriau et al. 2020* — multi-task CNN + superpixel GNN for lesion classification; +1–2 % AUC on minority classes.
- *Du et al. 2022* — GAT-based lesion-graph; reports interpretable edge attention maps (relevant for Phase 11 XAI).
- *Adnan et al. 2023* — graph-LSTM hybrid for histopathology.

### 6.4 Failure modes (superpixel noise breaks downstream)

- *Superpixel boundary noise* — if the superpixel fails to follow the actual lesion boundary, the GNN aggregates across lesion / non-lesion pixels and loses signal. SLIC compactness + number-of-superpixels hyperparameter must be tuned per dataset.
- *Oversmoothing* — Kipf & Welling `[20]` note that GCN beyond ~3 layers collapses features; later work (PairNorm, residual GNN) addresses this.
- *Heterophily* — skin lesions often have *non-similar* neighbours (vascular lesions in particular); GCN/GAT assume homophily. The fix is **signed edges** or **H2GCN**; out-of-scope for our Phase 8 v1.

**RQ3 takeaway:** Use SLIC + k-NN (k=8) graph construction on ISIC superpixels; evaluate GCN + GAT + GraphSAGE + GIN as 2-layer heads on top of a CNN backbone; report confusion-matrix + minority-class AUC delta vs CNN-only.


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
