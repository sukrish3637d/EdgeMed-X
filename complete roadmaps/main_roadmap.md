PHASE 0 — Literature Review (2–4 Weeks)

Deliverables:

30–50 papers read
Research spreadsheet
Problem formulation
Dataset survey

Study:

Skin lesion classification
Smartphone anemia detection
GNNs in medical imaging
Explainable AI
Edge AI in healthcare

Outcome:

Literature Review Report v1
PHASE 1 — Tumor Baseline (3 Weeks)

Dataset:

ISIC 2018
ISIC 2019
ISIC 2020

Build:

ResNet50
EfficientNet-B0

Metrics:

Accuracy
Precision
Recall
F1
ROC-AUC

Outcome:

First publishable baseline
PHASE 2 — Tumor Segmentation (3 Weeks)

Most students skip this.

Build:

U-Net
Attention U-Net

Goal:

Instead of classifying the whole image:

Image
↓
Tumor Localization
↓
Tumor Classification

Outcome:

Better medical interpretability
PHASE 3 — Anemia Baseline (3 Weeks)

Dataset:

Conjunctiva datasets
Public anemia datasets

Build:

MobileNetV3
EfficientNet

Tasks:

Eye region extraction
Color normalization
Severity prediction

Outcome:

Working anemia pipeline
PHASE 4 — Medical Feature Engineering (2 Weeks)

Tumor:

ABCDE features
Border irregularity
Asymmetry
Color diversity

Anemia:

Conjunctiva redness
Vessel visibility
Color histograms

Outcome:

Hybrid AI + medical knowledge system.

PHASE 5 — Self-Supervised Pretraining (4 Weeks)

This is what many modern papers do.

Methods:

SimCLR
MoCo
BYOL

Goal:

Learn medical representations before classification.

Outcome:

Research-grade feature extractor.

PHASE 6 — Vision Transformers (4 Weeks)

Compare against CNNs.

Models:

ViT
Swin Transformer

Research Question:

CNN vs ViT

Which works better for tumor images?

Outcome:

Strong benchmark section.

PHASE 7 — Graph Construction (3 Weeks)

Your PDF already proposes this.

Convert image → graph.

Nodes:

Superpixels

Edges:

Spatial relationships
Feature similarity

Outcome:

Medical graph representation.

PHASE 8 — GNN Model (4 Weeks)

Models:

GCN
GraphSAGE
GAT

Pipeline:

Image
↓
Graph
↓
GNN
↓
Prediction

Outcome:

Novel architecture.

PHASE 9 — GNN + LSTM Hybrid (4 Weeks)

Your proposed architecture.

Goal:

Capture sequential relationships between graph embeddings.

Outcome:

Core research contribution.

PHASE 10 — Multi-Task Learning (3 Weeks)

Your proposed architecture.

Shared Backbone
      ↓
Tumor Head
Anemia Head

Benefits:

Parameter sharing
Better generalization
Lower mobile footprint

Outcome:

Unified medical AI model.

PHASE 11 — Explainable AI (3 Weeks)

Very important for research.

Methods:

Grad-CAM
SHAP
Integrated Gradients
GNNExplainer

Outcome:

Doctor-readable explanations. Recent medical-imaging reviews identify explainability as a major research direction and deployment requirement.

PHASE 12 — Uncertainty Estimation (2 Weeks)

Most students never do this.

Model should say:

Prediction = Tumor

Confidence = 97%

Methods:

Monte Carlo Dropout
Deep Ensembles

Outcome:

More trustworthy medical predictions.

PHASE 13 — Federated Learning (Optional Advanced)

Goal:

Multiple hospitals train together.

Without sharing patient data.

Methods:

Flower
FedAvg

Outcome:

Research novelty.

PHASE 14 — Edge AI Optimization (4 Weeks)

Your PDF already includes:

TFLite
ONNX
Quantization
Pruning

Add:

Knowledge Distillation

Measure:

Latency
Memory
FPS

Outcome:

Mobile-ready model.

Efficient deployment and compression are currently major topics in medical imaging AI research.

PHASE 15 — Mobile App Development (4–6 Weeks)

Features:

Camera capture
Offline inference
History
Reports
Confidence score

Tech:

Flutter
React Native

Outcome:

Demo-ready application.

PHASE 16 — Robustness Testing (3 Weeks)

Test:

Low light
Motion blur
Different phones
Different skin tones
Different backgrounds

Outcome:

Real-world reliability.

PHASE 17 — Clinical Validation Simulation (2–3 Weeks)

Create:

Doctor comparison study
User study
Error analysis

Outcome:

Research-quality evaluation.

PHASE 18 — Research Paper Writing (4 Weeks)

Structure:

Abstract
Introduction
Related Work
Methodology
Experiments
Results
Discussion
Future Work

Outcome:

Conference-ready manuscript.

PHASE 19 — Open Source Release

GitHub:

tumor-anemia-ai/
│
├── datasets/
├── preprocessing/
├── segmentation/
├── cnn/
├── vit/
├── gnn/
├── multitask/
├── edge/
├── mobile/
├── paper/
└── docs/

Outcome:

Professional portfolio.

Final Result

By the end, your project becomes:

Medical Imaging
↓
Segmentation
↓
CNN Baselines
↓
Vision Transformers
↓
Graph Construction
↓
GNN
↓
GNN + LSTM
↓
Multi-Task Learning
↓
Explainable AI
↓
Uncertainty Estimation
↓
Edge AI
↓
Mobile Deployment
↓
Robustness Testing
↓
Research Paper
↓
Open Source Release