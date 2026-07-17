PHASE 2 — Tumor Segmentation & Lesion Localization

Duration: 3–4 Weeks

This phase is extremely important because most beginner projects do:

Image
↓
CNN
↓
Cancer / No Cancer

But medical researchers usually want:

Image
↓
Locate Tumor
↓
Segment Tumor
↓
Classify Tumor

This is where your project starts becoming significantly stronger.

PHASE 2 — Tumor Segmentation & Lesion Localization
Duration

3–4 Weeks

Purpose

Instead of asking:

"Is there cancer in this image?"

Ask:

"Where is the lesion?"

This improves:

Explainability
Medical relevance
Model focus
Future GNN construction

Segmentation masks created here will later help graph generation.

Final Deliverables
Deliverable 1

Segmentation Dataset

Downloaded and documented.

Deliverable 2

U-Net Baseline

Fully trained model.

Deliverable 3

Lesion Masks

Predicted masks.

Deliverable 4

Visualization Report

Original image

Ground truth mask

Predicted mask

Deliverable 5

Segmentation Evaluation Report

Metrics calculated.

Deliverable 6

Phase 2 Technical Report

5–10 pages.

Why Segmentation Matters

Consider:

Classification

Model says:

Malignant

But we don't know why.

Segmentation

Model says:

Malignant

Because this region:
███████
███████
███████

contains suspicious tissue.

Doctors prefer this.

Medical Concepts

Study:

Lesion Boundary

Where lesion begins and ends.

Lesion Area

Total affected region.

Lesion Shape

Regular vs irregular.

Border Irregularity

Important melanoma indicator.

Color Variation

Important melanoma indicator.

Dataset Selection
ISIC Segmentation Dataset

Primary dataset.

Contains:

Image
Ground truth mask

Perfect for segmentation.

Learn Segmentation Basics

Understand:

Semantic Segmentation

Every pixel classified.

Instance Segmentation

Each object identified separately.

For this phase:

Semantic Segmentation.

Study Required Models
U-Net

Most important.

Must learn thoroughly.

Architecture:

Encoder
↓
Bottleneck
↓
Decoder
U-Net++

Study conceptually.

Not required to implement.

Attention U-Net

Study conceptually.

Possible extension.

Data Pipeline

For each sample:

Image
Mask

Example:

lesion_001.jpg

lesion_001_mask.png
Preprocessing

Apply:

Resize

256 × 256

Normalize

Pixel scaling.

Mask Verification

Ensure masks align correctly.

Exploratory Analysis

Create notebook.

Study:

Lesion Size Distribution
Mask Coverage

Percentage of image occupied.

Shape Variability
Boundary Complexity
U-Net Implementation

Build:

Input Image
↓
Encoder
↓
Decoder
↓
Segmentation Mask

Output:

Pixel-level lesion map.

Training Setup

Loss Functions:

Dice Loss

Important.

Binary Cross Entropy

Baseline.

Dice + BCE

Recommended.

Optimizer:

Adam

Epochs:

30–50

Evaluation Metrics
Dice Score

Most important.

Measures overlap.

IoU

Intersection over Union.

Precision
Recall
Visualization

For every test image create:

Original Image

Ground Truth Mask

Predicted Mask

These images become useful for:

Resume
LinkedIn
Research paper
Error Analysis

Study:

Under-segmentation

Missed lesion regions.

Over-segmentation

Extra tissue detected.

Boundary Errors

Poor edge detection.

Clinical Interpretation

Measure:

Lesion Area
Border Irregularity
Shape Complexity

Store these.

They become useful features later.

Connection To Future Phases

Segmentation directly helps:

Phase 4

Medical Feature Engineering

Phase 7

Graph Construction

Instead of graphing the entire image:

Graph only lesion region.

Much better.

Phase 11

Explainable AI

Segmentation provides strong visual evidence.

GitHub Structure
tumor-segmentation/

├── data/
├── masks/
├── notebooks/
├── models/
├── training/
├── evaluation/
├── visualizations/
├── reports/
└── README.md
Resume Outcome

After Phase 2:

"Developed lesion localization and segmentation pipeline using U-Net on ISIC datasets, enabling pixel-level identification of suspicious skin regions."

Success Criteria

Phase 2 is complete only if:

✓ U-Net trained successfully

✓ Dice score reported

✓ IoU reported

✓ Visualization report created

✓ Error analysis completed

✓ Lesion masks generated

✓ Technical report completed

Only after all of these should Phase 3 begin.