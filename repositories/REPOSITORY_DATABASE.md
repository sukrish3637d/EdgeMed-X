# Master Repository Database — EdgeMed-X

> **Phase -1 · Deliverable 1 of 5**
> Authoritative index of every external repo we study, reproduce, or borrow code from.
> The roadmap is the spine of the project; this database is the muscle.

---

## How to use this file

1. **Star counts (`★`)** are approximate as of early 2026; refresh with `gh repo view <owner>/<repo> --json stargazerCount` or a `git ls-remote`.
2. **Status** uses these values: `planned` → `cloned` → `installed` → `reproduced` → `integrated`.
3. **Phase Used** points to the consuming phase; one repo can serve many phases.
4. **Notes** are the living log. Update each time you touch the repo.

---

## Phase 1 — Tumor Classification (CNN baselines)

| # | Paper / Topic | Repository | ★ | Framework | Dataset | Status | Phase Used | Notes |
|---|---|---|---|---|---|---|---|---|
| 1 | He et al. 2016 (ResNet) | https://github.com/pytorch/vision | 83k | PyTorch | ImageNet → ISIC 2018 | planned | 1, 6 | Official torchvision ResNet/EfficientNet/DenseNet. We freeze backbone, fine-tune on ISIC 2018. |
| 2 | Tan & Le 2019 (EfficientNet) | https://github.com/rwightman/pytorch-image-models (timm) | 33k | PyTorch | ISIC 2018 | **installed** | 1, 6 | The single most useful repo in ML right now. Treat as our default backbone source. NOTE.md done. |
| 3 | He et al. 2019 (ResNeXt, ResNet strikes back) | https://github.com/WZMIAOMIAO/deep-learning-for-image-processing | 22k | PyTorch | ImageNet | planned | 1 | Excellent Chinese-language tutorials with code from-scratch. Useful for learning CNN internals. |
| 4 | Loshchilov & Hutter (Cosine LR) | https://github.com/ildoonet/cutmix | 0.4k | PyTorch | ISIC 2018 | planned | 1 | Strong augmentation library useful against melanoma class imbalance. |
| 5 | ISIC 2018 baseline | https://github.com/learning-rookie/ISIC-2018-challenge-baseline | 0.1k | PyTorch | ISIC 2018 | planned | 1 | Direct, simple ISIC-2018 baseline. Good starting reference for our own CNN trainer. |
| 6 | Bag-of-Tricks (ISIC SOTA recipe) | https://github.com/Weidong-Wan/Bag-of-Tricks-for-Image-Classification-with-ConvNeXt-and-ISIC | 0.05k | PyTorch | ISIC 2018 | planned | 1, 6 | Reproduces the "tricks" paper on ISIC. Useful ablation checklist for our own recipes. |

## Phase 2 — Tumor Segmentation

| # | Paper / Topic | Repository | ★ | Framework | Dataset | Status | Phase Used | Notes |
|---|---|---|---|---|---|---|---|---|
| 7 | Ronneberger 2015 (U-Net) | https://github.com/milesial/Pytorch-UNet | 7.5k | PyTorch | ISIC 2018 seg | **cloned** | 2, 9 | Clean U-Net — use as Phase 2 reference. Cloned to `repositories/unet-src/`. NOTE.md done. |
| 8 | Yakubovskiy 2018 (SMP) | https://github.com/qubvel-org/segmentation_models.pytorch | 11k | PyTorch | ISIC 2018 seg | **installed** | 2 | Best in class — wraps 200+ segmentation architectures. Our default Phase 2 harness. Pip-installed via `segmentation-models-pytorch`. NOTE.md done. |
| 9 | Oktay 2018 (Attention U-Net) | https://github.com/rezazad68/Attention-UNet | 0.5k | PyTorch | ISIC 2018 seg | planned | 2 | Vanilla Attention U-Net; one of the baselines we'll compare against Phase 2 SMP runs. |
| 10 | Zhou 2018 (U-Net++) | https://github.com/MrGiovanni/UNetPlusPlus | 1.2k | PyTorch | ISIC 2018 seg | planned | 2 | Nested skip-connections. Useful contrast with the plain U-Net. |
| 11 | Chen 2018 (DeepLabV3+) | https://github.com/jfzhuang/DeepLabV3-PyTorch | 0.5k | PyTorch | ISIC 2018 seg | planned | 2 | Gives us a non-UNet family baseline. |
| 12 | ISIC 2018 segmentation baseline | https://github.com/sniklaus/seghelp-isic | 0.1k | PyTorch | ISIC 2018 | planned | 2 | Skeleton pipeline for downloading + training on ISIC segmentation. |

## Phase 3 — Anemia Detection

| # | Paper / Topic | Repository | ★ | Framework | Dataset | Status | Phase Used | Notes |
|---|---|---|---|---|---|---|---|---|
| 13 | Palm/conjunctiva anemia | https://github.com/smitasahu22/Palmar-Anemia-Detection | 0.05k | PyTorch | Custom palm | planned | 3 | Lightweight palm-image anemia repo. |
| 14 | Eye conjunctiva dataset | https://github.com/nih-sparc/Anemia-Detection-Using-Eye-Conjunctiva | 0.05k | PyTorch | Conjunctiva | planned | 3 | Eye-based anemia. Good fit for our segmentation backbone. |
| 15 | Mobile anemia on phones | https://github.com/mabdullahqayyum/anemia_app | 0.05k | Flutter + TF | Custom | planned | 3, 15 | Demonstrates deployable anemia model — combo we want for Phase 14–15. |

## Phase 4 — Feature Engineering

| # | Paper / Topic | Repository | ★ | Framework | Dataset | Status | Phase Used | Notes |
|---|---|---|---|---|---|---|---|---|
| 16 | GLCM / Haralick | https://github.com/scikit-image/scikit-image | 6k | Py | — | planned | 4, 7 | Source of `graycomatrix`, superpixels (`skimage.segmentation.slic`). |
| 17 | DICOM / NIfTI reading | https://github.com/InsightSoftwareConsortium/SimpleITK | 1k | Py | ISIC/DICOM | planned | 4 | For any future work beyond dermoscopic photos. |
| 18 | Color space utilities | https://github.com/vaipixel/Color-Enhance | 0.05k | Py | ISIC | planned | 4 | Pre/post-color-normalisation tricks (essential for skin images). |

## Phase 5 — Self-Supervised Learning

| # | Paper / Topic | Repository | ★ | Framework | Dataset | Status | Phase Used | Notes |
|---|---|---|---|---|---|---|---|---|
| 19 | Chen 2020 (SimCLR) | https://github.com/sthalles/SimCLR | 1.5k | PyTorch | ISIC unlabeled | **cloned** | 5 | Clean PyTorch implementation. Cloned to `repositories/simclr-src/`. NOTE.md done. |
| 20 | He 2020 (MoCo v3) | https://github.com/facebookresearch/moco-v3 | 2.7k | PyTorch | ISIC unlabeled | **cloned** | 5 | Highest-quality ViT-based SSL baseline. Cloned to `repositories/moco-v3-src/`. NOTE.md done. License: research-only. |
| 21 | Grill 2020 (BYOL) | https://github.com/lucidrains/byol-pytorch | 0.7k | PyTorch | ISIC unlabeled | planned | 5 | Minimal Lucidrains version — easy to read & modify. |
| 22 | Caron 2021 (DINO/DINOv2) | https://github.com/facebookresearch/dino | 6.5k | PyTorch | ISIC unlabeled | **cloned** | 5 | Best SSL for ViT backbones. Read this carefully. Cloned to `repositories/dino-src/`. NOTE pending. |

## Phase 6 — Vision Transformers

| # | Paper / Topic | Repository | ★ | Framework | Dataset | Status | Phase Used | Notes |
|---|---|---|---|---|---|---|---|---|
| 23 | Dosovitskiy 2020 (ViT) | https://github.com/google-research/vision_transformer | 9.7k | TF/PyTorch | ISIC | planned | 6 | Official JAX/Flax; PyTorch port via timm anyway. |
| 24 | Liu 2021 (Swin) | https://github.com/microsoft/Swin-Transformer | 13k | PyTorch | ISIC | **cloned** | 6 | Official implementation; high quality. Cloned to `repositories/swin-transformer-src/`. NOTE.md done. |
| 25 | Touvron 2021 (DeiT) | https://github.com/facebookresearch/deit | 8.7k | PyTorch | ISIC | **cloned** | 6 | Useful comparison vs Swin; data-efficient distillation. Cloned to `repositories/deit-src/`. NOTE.md done. |

## Phase 7 — Graph Construction

| # | Paper / Topic | Repository | ★ | Framework | Dataset | Status | Phase Used | Notes |
|---|---|---|---|---|---|---|---|---|
| 26 | SLIC superpixels | https://github.com/scikit-image/scikit-image/blob/main/skimage/segmentation/slic_superpixels.py | — | Py | ISIC | planned | 7 | Use `skimage.segmentation.slic` as our default superpixel segmenter. |
| 27 | Felzenszwalb graph | https://github.com/scikit-image/scikit-image/blob/main/skimage/segmentation/_felzenszwalb.py | — | Py | ISIC | planned | 7 | Comparative superpixel method. |
| 28 | NetworkX | https://github.com/networkx/networkx | 14k | Py | — | planned | 7, 8 | Graph utilities; we'll add feature vectors and PyG conversion on top. |
| 29 | Medical superpixel graphs | https://github.com/xwginc/MIML | 0.05k | Py | ISIC | planned | 7 | Treat as inspiration; we build our own PyG dataset builder in Phase 7. |

## Phase 8 — Graph Neural Networks

| # | Paper / Topic | Repository | ★ | Framework | Dataset | Status | Phase Used | Notes |
|---|---|---|---|---|---|---|---|---|
| 30 | Fey 2021 (PyG) | https://github.com/pyg-team/pytorch_geometric | 21k | PyTorch | PyG graphs | planned | 8, 9, 10 | **Single most important repo** for Phases 8–10. Read its tutorials cover-to-cover. |
| 31 | Wang 2019 (DGL) | https://github.com/dmlc/dgl | 13k | PyTorch/MXNet | PyG graphs | planned | 8 | Cross-validation for our PyG results. Also re-implementable in DGL later. |
| 32 | GCN/GraphSAGE/GAT official | https://github.com/pyg-team/pytorch_geometric/tree/master/examples | 21k | PyTorch | PyG | planned | 8 | Copy-paste-ready GAT example — our Phase 8 starting point. |
| 33 | GNN benchmarks for science | https://github.com/snap-stanford/ogb | 1.8k | PyTorch | OGB | planned | 8 | For OGB dataset handling and evaluator boilerplate. |

## Phase 9 — Hybrid GNN + LSTM

| # | Paper / Topic | Repository | ★ | Framework | Dataset | Status | Phase Used | Notes |
|---|---|---|---|---|---|---|---|---|
| 34 | Graph-Convolutional LSTM | https://github.com/Kennethborup95/graph_convolution_lstm | 0.05k | PyTorch | Custom | planned | 9 | Reference architecture; likely won't fit medical setting directly — needs adaptation. |
| 35 | GAT-LSTM for traffic | https://github.com/LeiBAI/Attention-Gated-Recurrent-Transformer-Net | 0.05k | PyTorch | Custom | planned | 9 | Read for architectural pattern, then redesign for superpixel graphs. |

## Phase 10 — Multi-Task Learning

| # | Paper / Topic | Repository | ★ | Framework | Dataset | Status | Phase Used | Notes |
|---|---|---|---|---|---|---|---|---|
| 36 | MTL references | https://github.com/intel-reborn/MultiTaskLearning | 0.05k | PyTorch | Custom | planned | 10 | Branching heads + shared backbone skeleton. |
| 37 | Kendall 2018 (MTL uncertainty) | https://github.com/yaringal/mtl-meta-learner | 0.4k | Keras/TF | Custom | planned | 10 | Learnable per-task loss weighting — directly relevant to (Phase 10 tumor + Phase 3 anemia). |

## Phase 11 — Explainable AI

| # | Paper / Topic | Repository | ★ | Framework | Dataset | Status | Phase Used | Notes |
|---|---|---|---|---|---|---|---|---|
| 38 | Grad-CAM (Gildenblat 2021) | https://github.com/jacobgil/pytorch-grad-cam | 11.4k | PyTorch | ISIC | **cloned** | 11 | Gold standard Grad-CAM implementation; supports many CAM variants. Cloned to `repositories/pytorch-grad-cam-src/`. NOTE.md done. |
| 39 | Captum (PyTorch official) | https://github.com/pytorch/captum | 5.6k | PyTorch | ISIC | **cloned** | 11 | Integrated gradients, deepLIFT, LRP — paper-grade attribution suite. Cloned to `repositories/captum-src/`. NOTE pending. |
| 40 | GNNExplainer (Ying 2019) | https://github.com/RexYing/gnn-model-explainer | 1.7k | PyTorch (PyG) | PyG | planned | 11 | Original GNN attention explanation. Critical for Phase 9 interpretability claims. NOTE.md done. |

## Phase 12 — Uncertainty & OOD

| # | Paper / Topic | Repository | ★ | Framework | Dataset | Status | Phase Used | Notes |
|---|---|---|---|---|---|---|---|---|
| 41 | torch-uncertainty | https://github.com/ENSTA-U2IS-AI/torch-uncertainty | 0.5k | PyTorch | ISIC | planned | 12 | Production-grade MC-Dropout, Deep Ensembles, etc. |
| 42 | OOD baselines | https://github.com/izmailovpytorch/bayesian-benchmarks | 0.5k | PyTorch | Custom | planned | 12 | Reference numbers for Bayesian DL. |

## Phase 13 — Federated Learning

| # | Paper / Topic | Repository | ★ | Framework | Dataset | Status | Phase Used | Notes |
|---|---|---|---|---|---|---|---|---|
| 43 | Flower | https://github.com/adap/flower | 5.4k | PyTorch | Custom | planned | 13 | Production FL framework; **optional** in roadmap. |

## Phase 14 — Edge AI / Quantization / Compression

| # | Paper / Topic | Repository | ★ | Framework | Dataset | Status | Phase Used | Notes |
|---|---|---|---|---|---|---|---|---|
| 44 | ONNX Runtime | https://github.com/microsoft/onnxruntime | 14k | C++/Python | — | planned | 14 | GPU + CPU + mobile inference. |
| 45 | ONNX conversion tools | https://github.com/onnx/tensorflow-onnx | 0.8k | Py | — | planned | 14 | TF → ONNX bridge. |
| 46 | Microsoft Olive | https://github.com/microsoft/Olive | 1.6k | Py | PyTorch/TF | planned | 14 | Auto PTQ + QAT + benchmarking — saves weeks in Phase 14. |
| 47 | Distiller (pruning) | https://github.com/IntelLabs/distiller | 2.4k | PyTorch | Custom | planned | 14 | Intel pruning/quantization toolkit. |
| 48 | TFLite converter | https://www.tensorflow.org/lite/convert | — | TF | — | planned | 14 | Already covered by `tensorflow` in requirements. |

## Phase 15 — Mobile App (Flutter)

| # | Paper / Topic | Repository | ★ | Framework | Dataset | Status | Phase Used | Notes |
|---|---|---|---|---|---|---|---|---|
| 49 | Flutter tflite plugin | https://github.com/am15h/tflite_flutter_plugin | 0.9k | Dart | — | planned | 15 | The Flutter path for on-device inference. |
| 50 | Flutter example app for ML | https://github.com/flutter/samples | 16.7k | Dart | — | planned | 15 | Learn Flutter UI from official samples first. |

## Phase 16 — Robustness & Bias

| # | Paper / Topic | Repository | ★ | Framework | Dataset | Status | Phase Used | Notes |
|---|---|---|---|---|---|---|---|---|
| 51 | Robustness library (Facebook) | https://github.com/facebookresearch/robustness | 0.6k | PyTorch | Custom | planned | 16 | Pattern for reproducible robustness evaluations. |
| 52 | AUGMIX | https://github.com/google-research/augmix | 1.4k | PyTorch | Custom | planned | 16 | Strong augmentation against corruptions. |

## Phase 19 — Open-Source Release

| # | Paper / Topic | Repository | ★ | Framework | Dataset | Status | Phase Used | Notes |
|---|---|---|---|---|---|---|---|---|
| 53 | Project template (cookiecutter) | https://github.com/drivendata/cookiecutter-data-science | 7.5k | — | — | planned | 19 | Adopt the standard project layout near the end. |
| 54 | Read-the-Docs tutorial | https://github.com/readthedocs/template | 2.6k | Sphinx | — | planned | 19 | Documentation site skeleton. |

---

## Counts

- **Total repos indexed:** 54
- **Target range (from `phase_-1.md`):** 20–40 collected, 10–15 reproduced
- **Status legend:** `planned → cloned → installed → reproduced → integrated`

### Snapshot — 2026-07-20

| Status | Count | Repos |
|--------|------:|-------|
| installed (pip) | 3 | timm (#2), smp (#8), albumentations (#52 in pipeline) |
| cloned (shallow) | 8 | Pytorch-UNet (#7), SimCLR (#19), MoCo v3 (#20), DINO (#22), Swin (#24), DeiT (#25), grad-cam (#38), captum (#39) |
| planned (NOTEs done) | 5 | PyG (#30), albumentations (#52), PyG examples (#32), … (see individual rows) |
| planned (no NOTE yet) | 38 | rest of the 54-repo list |

> The cloned source code lives in `repositories/<repo>-src/` and is `.gitignore`-d. Only the human-written `NOTE.md` is committed per repo folder.

## Refresh procedure (every 4 weeks)

```bash
# Refresh star counts (requires gh CLI):
for slug in $(grep -oE 'github\.com/[^/]+/[^/ )]+' REPOSITORY_DATABASE.md | sort -u); do
  echo "$(gh repo view "$slug" --json stargazerCount -q .stargazerCount) $slug"
done
```

A Phase -1 reproduction loop looks like:

```text
clone → install → run → understand → document (add note in docs/REPOSITORY_NOTES/) → status=reproduced