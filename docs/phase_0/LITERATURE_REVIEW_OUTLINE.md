# Literature Review Outline — v1 Skeleton

> **Purpose:** This file is the **section skeleton** of the final Literature Review Report v1 (`LITERATURE_REVIEW_v1.md`, due at end of Phase 0).
> **How to use:** Don't fill it now. As you write each paper-note into `research-library/<topic>/...md`, copy the right bullet(s) here. Compile the prose at the end of Phase 0.
> **Rubric source:** `complete roadmaps/phase_0.md` §"Deliverable: Literature Review Report v1".

---

## 1. Introduction & motivation  *(≈ 1 page)*
- 1.1 Clinical motivation (skin cancer + anemia, both cited with WHO/Globocan numbers)
- 1.2 Why on-device? (cite 1–2 papers on cloud-only limitations in LMIC settings)
- 1.3 Scope of this review (tumor + anemia, classification + segmentation, edge deployment)
- 1.4 Reading methodology (search strings in PubMed / Google Scholar / arXiv; date range; inclusion criteria)

## 2. Background — medical-imaging taxonomy  *(≈ 1 page)*
- 2.1 Skin-lesion imaging pipeline (acquisition → dermoscopic standards → ISIC dataset lineage)
- 2.2 Conjunctiva / anemia imaging pipeline (palpebral vs limbic, image-acquisition variability)
- 2.3 Edge-AI constraints (memory, latency, power, quantization) — cite Lin et al., Sandler et al.

## 3. Convolutional baselines  *(≈ 2 pages)*
- 3.1 ResNet, EfficientNet, ConvNeXt — anchor citations from each
- 3.2 Training recipes (aug, mixup, label smoothing, AdamW)
- 3.3 ISIC 2018 leaderboard snapshot (top-10 table — pulled from the ISIC live site at submission time)
- 3.4 What remains painful (class imbalance, label noise, generalization across sites)

## 4. Semantic segmentation for medical imaging  *(≈ 1 page)*
- 4.1 U-Net and its descendants (Attention U-Net, U-Net++, nnU-Net)
- 4.2 Loss functions: Dice vs Focal vs Lovász
- 4.3 What ISIC 2018 Task 2 (boundary segmentation) numbers look like
- 4.4 Anemia use-case: segmentation of the palpebral region (cite ≥ 1 paper)

## 5. Transformers and SSL for medical imaging  *(≈ 2 pages)*
- 5.1 ViT, Swin, DeiT — what's specifically different at 224² medical inputs
- 5.2 SSL: SimCLR, MoCo-v3, DINO, BYOL — what 200–2000 unlabelled images buys you
- 5.3 Domain-specific pretraining (contrastive on ISIC vs ImageNet)
- 5.4 Hybrid CNN-Transformer architectures — where they help, where they hurt

## 6. Graph-based methods on medical images  *(≈ 1 page)*
- 6.1 Superpixel graph construction (SLIC / Felzenszwalb / Quickshift)
- 6.2 GNN backbones (GCN, GAT, GraphSAGE) via torch-geometric
- 6.3 Cite the best-of-class lesion-graph papers
- 6.4 Failure modes (superpixel noise breaks downstream)

## 7. Explainability (XAI)  *(≈ 1 page)*
- 7.1 Saliency: Grad-CAM, Grad-CAM++, Integrated Gradients
- 7.2 GNNExplainer — for the superpixel branch only
- 7.3 Practitioner-trust requirements (what a dermatologist needs to see to trust an output)

## 8. On-device / edge deployment  *(≈ 2 pages)*
- 8.1 TFLite vs ONNX vs CoreML — format overheads
- 8.2 Post-training quantization (PTQ FP16, INT8) and QAT
- 8.3 Measured latency on representative targets (Pixel 7, Raspberry Pi 4, browser WASM)
- 8.4 Pareto frontier: accuracy vs size vs latency — bring your own numbers from Phase 4

## 9. Synthesis and gaps  *(≈ 1 page)*
- 9.1 What the existing literature does **well** (SOTA on ISIC, ViT adoption, augmentation tricks)
- 9.2 What it **misses** (no systematic edge benchmark, anemia data is tiny and private, no consistent XAI eval)
- 9.3 How EdgeMed-X fills the gaps (one sentence per RQ1–RQ4 mapping)

## 10. References
- BibTeX file: `docs/phase_0/references.bib` (build from the `bibtex_key` column of `papers.csv`)
- Cite the original CSV row IDs in brackets, e.g. **[1]**, **[23]**, so any reader can jump back to the source paper-note.

---

## Per-section citation density target (so the review has real coverage)
| Section | Min unique papers cited | Sources |
|---|---|---|
| 1 | 3 | WHO/Globocan policy papers + 1 edge-AI position paper |
| 3 | 8 | ResNet/EffNet/ConvNeXt anchors + augmentation/mixup papers |
| 4 | 5 | U-Net family + Dice-loss paper + 1 anemia-seg paper |
| 5 | 6 | ViT/Swin/DeiT + SimCLR/MoCo/DINO + 1 medical-SSL benchmark |
| 6 | 4 | GNN-backbone + superpixel + 1 medical-imaging GNN case |
| 7 | 3 | Grad-CAM + IG + GNNExplainer |
| 8 | 5 | TFLite docs (white-paper) + 2 quant papers + 2 edge-benchmark papers |
| 9 | 0 | synthesis only |
| **Total distinct cited** | **≥ 25** | mapped 1-to-1 with `papers.csv` |

That ≥ 25 distinct + the "Topic targets" in `RESEARCH_SPREADSHEET.md` (>30) gives natural slack.