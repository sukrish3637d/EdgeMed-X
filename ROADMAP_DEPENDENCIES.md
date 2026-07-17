# Roadmap ↔ Repository Dependencies

> **Phase -1 · Most Important Deliverable** (per `complete roadmaps/phase_-1.md`)
> One-page lookup: for every phase, which external repos, datasets, and tools are required.
> Keep this next to `phase_-1.md` and the `repositories/REPOSITORY_DATABASE.md`.

---

## Phase -1 — Repository Discovery & Reproduction (this document)
**Repos:** _(none — meta phase)_
**Datasets:** _(none)_
**Tools:** git, GitHub CLI (`gh`), pip, venv
**Outputs:** `repositories/REPOSITORY_DATABASE.md`, `docs/REPOSITORY_NOTES/*`, `toolbox/*`, this file.

---

## Phase 0 — Literature Review
**Repos:** _(none — read papers, not code)_
**Datasets:** _(none)_
**Tools:** Zotero / Paperpile, Connected Papers, Papers With Code
**Outputs:** `research-library/*/notes.md` (one folder per topic), 20–25 paper summaries.

---

## Phase 1 — Tumor Classification (CNN Baselines)
**Repos (must):**
- `pytorch/vision` — official ResNet, DenseNet
- `rwightman/pytorch-image-models` — **timm** (EfficientNet, ConvNeXt, …)

**Repos (nice-to-have):**
- `learning-rookie/ISIC-2018-challenge-baseline` — ISIC-specific trainer skeleton
- `ildoonet/cutmix` — augmentation toolkit

**Datasets:** **ISIC 2018** (10,015 training images, 7 classes → binary melanoma vs not for v1)
**Tools:** PyTorch, timm, albumentations, TensorBoard
**Outputs:** `toolbox/cnn/`, `experiments/phase1_*/`, `docs/REPOSITORY_NOTES/01_isic_dataset.md`.

---

## Phase 2 — Tumor Segmentation
**Repos (must):**
- `qubvel-org/segmentation_models.pytorch` — **SMP**, 200+ architectures
- `milesial/Pytorch-UNet` — clean reference U-Net

**Repos (nice-to-have):**
- `rezazad68/Attention-UNet` — Attention U-Net variant
- `MrGiovanni/UNetPlusPlus` — U-Net++ variant
- `jfzhuang/DeepLabV3-PyTorch` — DeepLab family

**Datasets:** ISIC 2018 segmentation task (2,594 images with masks)
**Tools:** segmentation_models_pytorch, albumentations, OpenCV
**Outputs:** `toolbox/segmentation/`, lesion masks + Dice/IoU reports.

---

## Phase 3 — Anemia Detection (CNNs on palm / conjunctiva)
**Repos (must):**
- `smitasahu22/Palmar-Anemia-Detection` — palm-based baseline
- `nih-sparc/Anemia-Detection-Using-Eye-Conjunctiva` — eye-based alternative

**Datasets:**
- Eye-Conjunctiva dataset (custom / kaggle mirror)
- PalmCoPublic dataset (if accessible)
**Tools:** MediaPipe (eye landmarks), MobileNetV3 via timm
**Outputs:** `toolbox/cnn/anemia_trainer.py`, `experiments/phase3_*/`.

---

## Phase 4 — Classical Feature Engineering
**Repos (must):**
- `scikit-image/scikit-image` — GLCM, superpixels
- `InsightSoftwareConsortium/SimpleITK` — DICOM/NIfTI

**Datasets:** same as Phases 1, 3
**Tools:** scikit-image, OpenCV (color spaces), pandas
**Outputs:** `toolbox/features/` (glcm.py, color_stats.py).

---

## Phase 5 — Self-Supervised Pretraining
**Repos (must):**
- `sthalles/SimCLR` — SimCLR (clean PyTorch)
- `facebookresearch/moco-v3` — MoCo v3
- `lucidrains/byol-pytorch` — BYOL (compact)

**Repos (nice-to-have):**
- `facebookresearch/dino` — DINO/DINOv2

**Datasets:** ISIC 2018 unlabeled portion (~10k images)
**Tools:** lightly (alternative), PyTorch Lightning (optional), distributed training
**Outputs:** pretrained backbones → consumed by Phases 6, 9, 10.

---

## Phase 6 — Vision Transformers (ViT / Swin / DeiT)
**Repos (must):**
- `google-research/vision_transformer` — official ViT (JAX/Flax)
- `microsoft/Swin-Transformer` — official Swin
- `facebookresearch/deit` — DeiT

**Datasets:** ISIC 2018 (or HAM10000 for larger corpus)
**Tools:** timm, Apex / gradient checkpointing (memory)
**Outputs:** transformer baseline numbers vs Phase 1 CNNs.

---

## Phase 7 — Graph Construction
**Repos (must):**
- `scikit-image/scikit-image` (SLIC superpixels) — built-in
- `networkx/networkx` — graph utilities

**Datasets:** ISIC 2018 + Phase 2 segmentation masks (lesion boundaries as node seeds)
**Tools:** scikit-image, OpenCV, NetworkX, custom PyG converter
**Outputs:** `toolbox/graphs/build_graph.py`, `data/processed/graphs/`.

---

## Phase 8 — Graph Neural Networks
**Repos (must):**
- `pyg-team/pytorch_geometric` — **PyG, the only repo you cannot skip**

**Repos (nice-to-have):**
- `dmlc/dgl` — alternative framework for cross-validation
- `snap-stanford/ogb` — OGB benchmark utilities

**Datasets:** custom PyG graphs from Phase 7
**Tools:** torch-geometric, torch-scatter/sparse/cluster
**Outputs:** GCN / GraphSAGE / GAT trained models → `toolbox/gnn/`.

---

## Phase 9 — Hybrid GNN + LSTM (Headline Contribution)
**Repos (inspiration only, not direct use):**
- `Kennethborup95/graph_convolution_lstm`
- `LeiBAI/Attention-Gated-Recurrent-Transformer-Net`

**Datasets:** Phase 8 graphs (with sequential augmentations → LSTM axis)
**Tools:** PyG + PyTorch, custom forward pass
**Outputs:** GAT + BiLSTM architecture, paper figure #1.

---

## Phase 10 — Multi-Task Learning (Tumor + Anemia)
**Repos (must):**
- `intel-reborn/MultiTaskLearning` — MTL boilerplate
- `yaringal/mtl-meta-learner` — Kendall uncertainty-weighted loss

**Datasets:** ISIC 2018 + anemia dataset (Phase 3)
**Tools:** PyTorch, custom shared-backbone + branching heads
**Outputs:** `toolbox/multitask/`, Phase 10 trained model.

---

## Phase 11 — Explainable AI (Grad-CAM, GNNExplainer)
**Repos (must):**
- `jacobgil/pytorch-grad-cam` — Grad-CAM family
- `pytorch/captum` — integrated gradients, LRP
- `RexYing/gnn-model-explainer` — **GNNExplainer** (critical for Phase 9)

**Datasets:** ISIC 2018 (sample 50 images for qualitative analysis)
**Tools:** captum, grad-cam, networkx (for graph viz)
**Outputs:** saliency maps, attention heatmaps, paper figure #2.

---

## Phase 12 — Uncertainty & Out-of-Distribution
**Repos (must):**
- `ENSTA-U2IS-AI/torch-uncertainty` — MC Dropout, Deep Ensembles

**Datasets:** ISIC 2018 (in-dist) + HAM10000 (OOD) + corruptions (ImageNet-C subset)
**Tools:** torch-uncertainty, scikit-learn
**Outputs:** calibration curves, OOD AUC.

---

## Phase 13 — Federated Learning (Optional)
**Repos (must):**
- `adap/flower` — Flower FL framework

**Datasets:** simulated client splits of ISIC 2018
**Tools:** Flower, gRPC
**Outputs:** FL accuracy curve vs centralized.

---

## Phase 14 — Edge AI (Quantization, Pruning, Distillation)
**Repos (must):**
- `microsoft/onnxruntime` — runtime
- `microsoft/Olive` — auto PTQ/QAT
- `IntelLabs/distiller` — pruning

**Datasets:** ISIC 2018 (calibration + test)
**Tools:** ONNX, ONNX Runtime, TFLite Converter, Intel Neural Compressor (optional)
**Outputs:** TFLite model + size/latency table.

---

## Phase 15 — Mobile / Web App
**Repos (must):**
- `am15h/tflite_flutter_plugin` — TFLite in Flutter
- `flutter/samples` — UI reference

**Tools:** Flutter SDK, Android Studio, TFLite
**Outputs:** demo app for portfolio / paper appendix.

---

## Phase 16 — Robustness & Bias
**Repos (must):**
- `facebookresearch/robustness` — evaluation harness
- `google-research/augmix` — augmentations

**Datasets:** ISIC 2018 + synthetic corruptions + skin-tone stratification
**Tools:** albumentations, imgaug
**Outputs:** subgroup accuracy table, paper figure #3.

---

## Phase 17 — Clinical Validation Simulation (Optional)
**Repos:** custom only
**Datasets:** synthetic + retrospective split
**Tools:** scikit-learn, scipy
**Outputs:** clinical KPI report (sensitivity @ fixed specificity, NRI, IDI).

---

## Phase 18 — Paper / Publication
**Repos:** _(writing only — not code)_
**Tools:** LaTeX (Overleaf), BibTeX, Quarto (for paper-grade notebooks)
**Outputs:** `paper/main.tex`, supplementary, response to reviewers.

**Target venues (ranked by fit):**
1. Computer Methods and Programs in Biomedicine (Elsevier)
2. IEEE EMBC (Biomedical Engineering Conf.)
3. Sensors / IEEE Access / Diagnostics (MDPI) — easier acceptance

---

## Phase 19 — Open-Source Release
**Repos (inspiration):**
- `drivendata/cookiecutter-data-science` — repo layout
- `readthedocs/template` — docs site

**Tools:** mkdocs-material, mkdocstrings
**Outputs:** public GitHub release, Zenodo DOI, HuggingFace model card.

---

## Cross-cutting

| Cross-cutting need | Repo / tool |
|---|---|
| Backbone zoo (CNN) | timm |
| Backbone zoo (ViT) | timm, microsoft/Swin-Transformer |
| Segmentation harness | segmentation_models.pytorch |
| Graph harness | pytorch_geometric |
| Explainability harness | pytorch-grad-cam, captum, gnn-model-explainer |
| Augmentations | albumentations, imgaug |
| Data version | DVC |
| Experiment tracking | TensorBoard (default) / W&B (optional) |
| Config management | Hydra |
| Docs | mkdocs-material |
| Container | Docker (added in Phase 19) |

---

## Phase-by-phase repo count (rough)

| Phase | External repos used |
|---|---|
| -1 | 0 |
| 0  | 0 |
| 1  | 4 |
| 2  | 5 |
| 3  | 2 |
| 4  | 2 |
| 5  | 4 |
| 6  | 3 |
| 7  | 2 |
| 8  | 3 |
| 9  | 0 (inspiration only) |
| 10 | 2 |
| 11 | 3 |
| 12 | 1 |
| 13 | 1 |
| 14 | 4 |
| 15 | 2 |
| 16 | 2 |
| 17 | 0 |
| 18 | 0 |
| 19 | 2 |
| **Total unique** | **~40** |

> This is the official count feeding the Phase -1 success criteria of **20–40 collected, 10–15 reproduced**.