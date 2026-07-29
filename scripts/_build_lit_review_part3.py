"""Build sections 5-6 of LITERATURE_REVIEW_v1.md: Transformers+SSL + Graph methods."""
from pathlib import Path

p = Path("docs/phase_0/LITERATURE_REVIEW_v1.md")

sections_5_6 = """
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

---
"""

p.write_text(p.read_text(encoding="utf-8") + sections_5_6, encoding="utf-8", newline="\n")
print(f"Wrote sections 5-6. Total size now: {len(p.read_text(encoding='utf-8'))} chars")
