# PHASE 1 — Tumor Detection Baseline

## Duration

3–4 Weeks

---

# Purpose

Build the first fully working tumor detection system.

This phase is NOT about:

* GNN
* LSTM
* Multi-task learning
* Edge AI

Those come later.

The goal is to establish a strong baseline that future architectures must beat.

If a future GNN model cannot outperform this baseline, then the GNN adds no value.

---

# Final Deliverables

By the end of Phase 1, you must have:

### Deliverable 1

Tumor Dataset Pipeline

* Dataset downloaded
* Organized
* Cleaned
* Documented

---

### Deliverable 2

Preprocessing Pipeline

Includes:

* Resize
* Normalize
* Augmentation

---

### Deliverable 3

Baseline CNN Model

At least:

* ResNet50

Optional:

* EfficientNet-B0

---

### Deliverable 4

Training Pipeline

Must support:

* Training
* Validation
* Testing

---

### Deliverable 5

Evaluation Report

Metrics:

* Accuracy
* Precision
* Recall
* F1 Score
* ROC-AUC

---

### Deliverable 6

GitHub Repository

Professional structure.

---

### Deliverable 7

Phase 1 Report

5–10 pages.

---

# Dataset Selection

---

## Primary Dataset

### ISIC 2018

Use first.

Reasons:

* Most widely used.
* Excellent documentation.
* Easier to compare with papers.

---

## Future Datasets

Later phases:

* ISIC 2019
* ISIC 2020
* HAM10000

Not required now.

---

# Medical Background To Learn

Before coding:

Understand:

### Benign Lesion

Non-cancerous.

---

### Malignant Lesion

Cancerous.

---

### Melanoma

Most dangerous skin cancer.

---

### ABCDE Rule

A → Asymmetry

B → Border Irregularity

C → Color Variation

D → Diameter

E → Evolving

These concepts become useful during Explainable AI phases.

---

# Technical Skills Required

Learn before implementation.

## Python

Topics:

* Functions
* Classes
* File Handling

---

## NumPy

Topics:

* Arrays
* Broadcasting

---

## Pandas

Topics:

* CSV Handling

---

## Matplotlib

Topics:

* Visualization

---

## OpenCV

Topics:

* Image Loading
* Resizing
* Color Conversion

---

## PyTorch

Topics:

* Dataset
* DataLoader
* Model Training
* GPU Usage

---

# Dataset Analysis

Before training.

Create a notebook:

## Explore

Number of images

Class distribution

Image dimensions

Sample images

---

## Questions To Answer

Which class dominates?

Are classes balanced?

Do images vary significantly?

---

# Data Cleaning

Remove:

* Corrupted images
* Missing labels
* Duplicate records

Create:

```text
clean_dataset/
├── benign/
├── malignant/
```

Document everything.

---

# Data Preprocessing

---

## Image Resizing

Standard size:

```text
224 x 224
```

---

## Normalization

Convert pixel values:

```text
0–255
```

to

```text
0–1
```

---

## Data Augmentation

Apply:

### Horizontal Flip

### Vertical Flip

### Rotation

### Brightness Variation

### Zoom

Purpose:

Improve generalization.

---

# Exploratory Data Analysis

Create:

## Class Distribution Plot

---

## Sample Image Grid

---

## Image Resolution Analysis

---

## Augmentation Visualization

Show:

Original image

vs

Augmented image

---

# Model Selection

---

## Model 1

ResNet50

Reason:

Industry-standard baseline.

---

## Model 2

EfficientNet-B0

Reason:

Strong accuracy-to-parameter ratio.

---

# Training Pipeline

---

## Dataset Split

Recommended:

```text
70% Train

15% Validation

15% Test
```

---

## Loss Function

Binary Cross Entropy

or

Cross Entropy

depending on labels.

---

## Optimizer

Adam

Learning Rate:

```text
0.001
```

---

## Epochs

Start:

```text
20–30
```

---

## Early Stopping

Monitor:

Validation Loss

---

# Evaluation Metrics

Never rely only on accuracy.

Compute:

---

## Accuracy

---

## Precision

---

## Recall

---

## F1 Score

---

## ROC-AUC

Important in medical AI.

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

### False Positives

Why predicted cancer incorrectly?

---

### False Negatives

Most important.

Missing cancer is dangerous.

Create a report.

---

# Baseline Benchmark Report

Create comparison table.

Example:

| Model          | Accuracy | Precision | Recall | F1 |
| -------------- | -------- | --------- | ------ | -- |
| ResNet50       |          |           |        |    |
| EfficientNetB0 |          |           |        |    |

---

# Documentation

Create:

## Dataset Documentation

Contains:

* Dataset source
* Classes
* Number of images

---

## Model Documentation

Contains:

* Architecture
* Hyperparameters

---

## Training Documentation

Contains:

* Epochs
* Learning Rate
* Results

---

# GitHub Structure

```text
Tumor-Detection-Baseline/

├── data/
├── notebooks/
├── src/
│
├── preprocessing/
├── training/
├── evaluation/
│
├── reports/
├── results/
│
├── README.md
└── requirements.txt
```

---

# Resume Outcome

After Phase 1, you can honestly write:

"Developed a skin lesion classification pipeline using ISIC datasets and deep convolutional neural networks, achieving robust performance on malignant lesion detection."

---

# Research Outcome

At the end of Phase 1 you should know:

✓ Dataset challenges

✓ Medical problem understanding

✓ CNN baseline performance

✓ Major sources of error

✓ Benchmark for future phases

This benchmark becomes the reference point for:

* Segmentation
* Vision Transformers
* GNNs
* GNN + LSTM
* Multi-task Learning

Every future model must outperform Phase 1.
