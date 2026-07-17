# PHASE 0 — Literature Review & Research Foundation

## Duration

2–4 Weeks

## Purpose

Before building any model, develop a deep understanding of:

* Medical problem domain
* Existing research
* Available datasets
* Current state-of-the-art methods
* Research gaps
* Deployment challenges

The goal of this phase is NOT coding.

The goal is to become knowledgeable enough to answer:

1. Why is this problem important?
2. What has already been done?
3. What are the limitations of existing work?
4. What can be improved?
5. What exact contribution will this project attempt?

---

# Final Deliverables

By the end of Phase 0, the following must exist:

## Deliverable 1 — Research Spreadsheet

Contains:

* Paper title
* Authors
* Year
* Conference / Journal
* Dataset used
* Model used
* Accuracy / Metrics
* Key contribution
* Limitations
* Ideas for our project

Target:

30–50 papers

---

## Deliverable 2 — Dataset Survey Report

Document containing:

### Tumor Datasets

* ISIC 2018
* ISIC 2019
* ISIC 2020
* HAM10000

For each dataset:

* Number of images
* Classes
* Image quality
* License
* Challenges

### Anemia Datasets

* Public conjunctiva datasets
* Smartphone anemia datasets
* Relevant medical imaging datasets

For each dataset:

* Number of images
* Labels
* Availability
* Limitations

---

## Deliverable 3 — Literature Review Report v1

Length:

10–20 pages

Sections:

1. Introduction
2. Skin Lesion Detection
3. Anemia Detection
4. Graph Neural Networks in Medical Imaging
5. Explainable AI
6. Edge AI
7. Research Gap Analysis
8. Proposed Methodology

---

## Deliverable 4 — Problem Formulation Document

Must answer:

### Problem Statement

How can a low-cost smartphone-based system provide accurate tumor and anemia screening in resource-constrained environments?

### Objectives

* Detect skin lesions
* Detect anemia
* Enable offline inference
* Support mobile deployment
* Provide explainable predictions

### Research Questions

RQ1:
Can smartphone images achieve clinically useful screening performance?

RQ2:
Can graph-based learning improve medical image understanding?

RQ3:
Can one model perform both tumor and anemia screening?

RQ4:
Can deployment be achieved on mobile devices with acceptable latency?

---

# Topics To Study

---

## Section A — Skin Lesion Classification

### Goal

Understand how AI is used for skin cancer detection.

### Learn

* Melanoma
* Benign lesions
* Malignant lesions
* ABCDE rule

### Study

* Image classification
* Segmentation
* Detection

### Models Seen In Papers

* ResNet
* DenseNet
* EfficientNet
* Vision Transformer
* Swin Transformer

### Questions To Answer

Which architectures dominate recent research?

What datasets are most commonly used?

What challenges remain unsolved?

---

## Section B — Smartphone-Based Anemia Detection

### Goal

Understand non-invasive anemia screening.

### Learn

Medical Background:

* Hemoglobin
* Anemia severity
* Palpebral conjunctiva
* Clinical diagnosis methods

### Study

How smartphones are used to:

* Capture eye images
* Estimate hemoglobin
* Detect anemia

### Questions To Answer

How accurate are smartphone methods?

What imaging conditions affect performance?

What are common limitations?

---

## Section C — Graph Neural Networks

### Goal

Understand graph-based learning.

### Learn

* Graphs
* Nodes
* Edges
* Adjacency matrix
* Message passing

### Study Models

* GCN
* GraphSAGE
* GAT
* GIN

### Medical Applications

* Histopathology
* Cancer classification
* Medical segmentation

### Questions

Why use GNN instead of CNN?

What advantages do graphs provide?

How are images converted into graphs?

---

## Section D — Explainable AI

### Goal

Understand model interpretability.

### Study

* Grad-CAM
* SHAP
* LIME
* Integrated Gradients
* GNNExplainer

### Questions

Can doctors trust AI predictions?

How can explanations improve usability?

---

## Section E — Edge AI

### Goal

Understand mobile deployment.

### Study

* TensorFlow Lite
* ONNX
* Quantization
* Pruning
* Knowledge Distillation

### Questions

How are models compressed?

How much accuracy is lost?

What mobile hardware constraints exist?

---

# Paper Reading Strategy

Do NOT read papers randomly.

Use the following distribution.

## Tumor Detection

10–15 papers

### Categories

* CNN papers
* Transformer papers
* Segmentation papers

---

## Anemia Detection

5–10 papers

### Categories

* Smartphone anemia
* Eye image analysis
* Hemoglobin estimation

---

## GNN Medical Imaging

5–10 papers

### Categories

* Cancer detection
* Histopathology
* Medical image graphs

---

## Explainable AI

3–5 papers

### Categories

* Grad-CAM
* SHAP
* Medical XAI

---

## Edge AI

3–5 papers

### Categories

* Mobile deployment
* Medical edge inference

---

# Weekly Plan

## Week 1

Medical Background

Read:

* Tumor papers
* Anemia papers

Output:

Medical understanding notes

---

## Week 2

Model Survey

Read:

* CNN papers
* Transformer papers

Output:

Architecture comparison table

---

## Week 3

Advanced Topics

Read:

* GNN papers
* XAI papers
* Edge AI papers

Output:

Research gap notes

---

## Week 4

Documentation

Create:

* Literature review report
* Dataset survey
* Research spreadsheet
* Final problem formulation

Output:

Phase 0 completed

---

# Success Criteria

Phase 0 is complete only if:

✓ 30–50 papers reviewed

✓ Research spreadsheet completed

✓ Dataset survey completed

✓ Literature Review Report v1 completed

✓ Problem formulation completed

✓ Research questions finalized

✓ Proposed methodology drafted

Only after all of the above should Phase 1 begin.
