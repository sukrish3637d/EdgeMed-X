# PHASE 3 — Smartphone-Based Anemia Detection Baseline

## Duration

3–4 Weeks

---

# Purpose

Build the first working anemia detection system using eye (palpebral conjunctiva) images.

Just like Phase 1 established a tumor baseline, this phase establishes an anemia baseline.

This phase is NOT about:

* GNN
* LSTM
* Multi-task learning
* Edge deployment

Those come later.

Goal:

Create a reliable anemia detection pipeline that future models must outperform.

---

# Why This Phase Matters

Tumor detection is already a heavily researched area.

Anemia detection through smartphone imaging is much less explored.

This makes it one of the strongest components of the overall project.

The long-term vision is:

```text
Smartphone
     ↓

Tumor Screening
     +

Anemia Screening
```

inside one application.

---

# Final Deliverables

## Deliverable 1

Anemia Dataset Survey

Document:

* Dataset source
* Number of samples
* Labels
* Imaging conditions

---

## Deliverable 2

Conjunctiva Detection Pipeline

Input:

Eye image

Output:

Conjunctiva region

---

## Deliverable 3

Preprocessing Pipeline

* Resize
* Color normalization
* Augmentation

---

## Deliverable 4

Baseline CNN Model

At least:

* MobileNetV3

Optional:

* EfficientNet-B0

---

## Deliverable 5

Evaluation Report

Metrics:

* Accuracy
* Precision
* Recall
* F1
* ROC-AUC

---

## Deliverable 6

Error Analysis Report

Study failures.

---

## Deliverable 7

Phase 3 Technical Report

5–10 pages.

---

# Medical Background

Before coding:

Understand:

## Hemoglobin

Protein carrying oxygen.

---

## Anemia

Low hemoglobin levels.

---

## Symptoms

* Fatigue
* Weakness
* Pale appearance

---

## Clinical Diagnosis

Usually:

* Blood test
* Hemoglobin measurement

Goal:

Estimate anemia non-invasively.

---

# Why Palpebral Conjunctiva?

The inside of the lower eyelid contains rich vascular information.

Doctors often inspect it manually.

Anemic patients typically show:

* Reduced redness
* Increased paleness

This is the region we want the model to analyze.

---

# Dataset Survey

Research:

## Public Anemia Datasets

Collect:

* Sample count
* Image quality
* Label type

Document everything.

---

# Data Organization

Create:

```text
anemia_dataset/

├── anemia/
├── non_anemia/
```

Later:

```text
mild/
moderate/
severe/
```

if severity labels exist.

---

# Data Exploration

Create notebook.

Study:

## Class Distribution

---

## Lighting Conditions

---

## Image Resolution

---

## Sample Visualization

Create grids.

---

# Region of Interest Extraction

This is one of the most important tasks.

The model should focus on:

```text
Eye
 ↓
Conjunctiva
 ↓
Prediction
```

not entire face images.

---

# Method 1

Manual Cropping

Fastest.

Good for baseline.

---

# Method 2

OpenCV ROI Extraction

Intermediate difficulty.

---

# Method 3

Segmentation-Based Extraction

Most advanced.

Can be explored later.

---

# Image Preprocessing

---

## Resize

Recommended:

```text
224 x 224
```

---

## Normalize

Convert:

```text
0–255
```

to

```text
0–1
```

---

## Color Correction

Very important.

Lighting variation affects anemia prediction.

Study:

* White balancing
* Histogram equalization

---

# Data Augmentation

Apply:

### Horizontal Flip

---

### Brightness Variation

---

### Contrast Variation

---

### Small Rotation

Purpose:

Improve robustness.

---

# Baseline Models

## Model 1

MobileNetV3

Reason:

Mobile-friendly.

Future edge deployment.

---

## Model 2

EfficientNet-B0

Reason:

Strong performance.

Good benchmark.

---

# Training Pipeline

Dataset Split:

```text
70% Training

15% Validation

15% Testing
```

---

Loss Function:

Cross Entropy

---

Optimizer:

Adam

---

Learning Rate:

```text
0.001
```

---

Epochs:

```text
20–30
```

---

# Evaluation Metrics

Never rely only on accuracy.

Compute:

## Accuracy

---

## Precision

---

## Recall

---

## F1 Score

---

## ROC-AUC

Very important.

---

## Confusion Matrix

Visualize:

TP

TN

FP

FN

---

# Error Analysis

Study:

## False Positives

Predicted anemia incorrectly.

---

## False Negatives

Missed actual anemia.

Most important category.

---

# Color Analysis Study

Create additional notebook.

Measure:

## Mean RGB

---

## HSV Distribution

---

## LAB Color Space

Compare:

Anemic

vs

Non-anemic

This becomes useful later during feature engineering.

---

# Baseline Benchmark Table

Create:

| Model           | Accuracy | Precision | Recall | F1 |
| --------------- | -------- | --------- | ------ | -- |
| MobileNetV3     |          |           |        |    |
| EfficientNet-B0 |          |           |        |    |

---

# Documentation

Create:

## Dataset Report

---

## Training Report

---

## Evaluation Report

---

## Error Analysis Report

---

# GitHub Structure

```text
anemia-detection/

├── data/
├── preprocessing/
├── roi_extraction/
├── notebooks/
├── training/
├── evaluation/
├── reports/
├── results/
└── README.md
```

---

# Research Questions

RQ1

Can smartphone images reliably indicate anemia?

---

RQ2

How much does lighting affect performance?

---

RQ3

Which color space contains the most useful information?

---

RQ4

Can mobile-friendly architectures achieve strong accuracy?

---

# Connection To Future Phases

This phase directly feeds:

## Phase 4

Medical Feature Engineering

Use:

* redness
* color statistics
* texture metrics

---

## Phase 10

Multi-Task Learning

Tumor + Anemia

---

## Phase 14

Edge AI Optimization

MobileNet becomes a strong deployment candidate.

---

# Resume Outcome

After Phase 3:

"Developed a smartphone-based anemia screening pipeline using palpebral conjunctiva imaging and deep learning models for non-invasive health assessment."

---

# Success Criteria

Phase 3 is complete only if:

✓ Dataset survey completed

✓ ROI extraction pipeline created

✓ CNN baseline trained

✓ Evaluation report completed

✓ Color analysis study completed

✓ Error analysis completed

✓ Technical report completed

Only after all of the above should Phase 4 begin.
