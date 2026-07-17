# PHASE 15 — Mobile Application Development, System Integration & User Experience Engineering

## Duration

6–8 Weeks

---

# Purpose

Up until now, everything has been:

```text id="rsy0j1"
Research Components
```

Now we build:

```text id="lzjxq2"
Complete Product
```

This is where the project finally becomes:

> A smartphone-based multi-disease screening system.

This phase integrates:

✓ Tumor Detection

✓ Anemia Detection

✓ Multi-Task Learning

✓ Explainability

✓ Uncertainty Estimation

✓ Edge AI Optimization

into one application.

---

# Why This Phase Matters

Most research projects stop at:

```text id="u4wg3g"
Model
↓
Paper
```

Real impact requires:

```text id="b67n7u"
Model
↓
Application
↓
User
```

This phase transforms the project from:

```text id="gwkk0l"
Research
```

into

```text id="35xw0u"
Usable Technology
```

---

# Final Deliverables

## Deliverable 1

Complete Mobile Application

---

## Deliverable 2

Tumor Screening Module

---

## Deliverable 3

Anemia Screening Module

---

## Deliverable 4

Explainability Dashboard

---

## Deliverable 5

Risk Assessment Dashboard

---

## Deliverable 6

Offline Inference System

---

## Deliverable 7

Phase 15 Technical Report

15–20 pages

---

# Core Research Questions

RQ1

Can a smartphone provide useful medical screening?

---

RQ2

Can the app remain usable offline?

---

RQ3

Can explanations be shown effectively?

---

RQ4

Can the user experience support non-experts?

---

# Part A — Product Architecture Design

Design full system.

Architecture:

```text id="uv2tvl"
Smartphone Camera
        ↓
Image Validation
        ↓
Preprocessing
        ↓
Edge AI Model
        ↓
Prediction
        ↓
Explanation
        ↓
Risk Assessment
        ↓
Result Dashboard
```

---

# Part B — Mobile Development Stack

Choose one.

---

## Option 1

Flutter

Recommended.

Advantages:

* Cross-platform
* Fast development
* Large ecosystem

---

## Option 2

React Native

Acceptable alternative.

---

## Option 3

Native Android

Best performance.

More development effort.

---

# Recommendation

For this project:

```text id="mfz2x8"
Flutter
```

---

# Part C — Application Modules

Create separate modules.

---

## Module 1

Home Screen

Functions:

* Start screening
* View history
* About system

---

## Module 2

Tumor Screening

Workflow:

```text id="0bg1af"
Capture Skin Image
↓
AI Analysis
↓
Results
```

---

## Module 3

Anemia Screening

Workflow:

```text id="87jrcy"
Capture Conjunctiva Image
↓
AI Analysis
↓
Results
```

---

## Module 4

History Dashboard

Store:

* Previous scans
* Dates
* Risk scores

---

## Module 5

Settings

Configure:

* Language
* Permissions
* Privacy options

---

# Part D — Camera System

Very important.

---

# Requirements

Support:

## Autofocus

---

## Exposure Control

---

## Real-Time Preview

---

## Image Capture

---

# Image Quality Assessment

Before prediction.

Reject images with:

```text id="gqzr0s"
Blur
```

---

```text id="2bl8kq"
Low Light
```

---

```text id="dnurpj"
Incorrect Angle
```

---

# Deliverable

Image Validation Module.

---

# Part E — Preprocessing Pipeline

Run on-device.

---

Tasks:

### Resize

---

### Normalization

---

### Color Correction

---

### ROI Extraction

---

Pipeline:

```text id="kn7pw3"
Captured Image
↓
Preprocessing
↓
Model Input
```

---

# Part F — Model Integration

Integrate compressed model from Phase 14.

Possible formats:

---

## TensorFlow Lite

Preferred.

---

## ONNX Runtime

Alternative.

---

# Deliverable

Real-time inference pipeline.

---

# Part G — Explainability Dashboard

One of the strongest features.

---

Display:

```text id="4e0dbd"
Prediction
```

---

```text id="7fopmk"
Confidence
```

---

```text id="zyyn7w"
Uncertainty
```

---

```text id="vg8cd5"
Explanation
```

---

Example:

```text id="1q4r9f"
Tumor Risk: High

Confidence: 94%

Uncertainty: Low

Reason:
• Border irregularity
• Color variation
```

---

# Part H — Risk Assessment Engine

Convert predictions into actionable outputs.

---

## Low Risk

Monitor.

---

## Moderate Risk

Follow-up recommended.

---

## High Risk

Professional evaluation recommended.

---

# Deliverable

Risk Triage System.

---

# Part I — Privacy Framework

Critical.

---

Store data:

```text id="s9ow4m"
Locally
```

instead of cloud.

---

Benefits:

* Privacy
* Security
* Offline usage

---

# Part J — Offline Functionality

Must operate:

```text id="sikvx7"
Without Internet
```

---

Test:

Airplane Mode.

---

All predictions should remain functional.

---

# Part K — User Experience Research

Conduct usability study.

---

Questions:

Can users:

* Capture images correctly?
* Understand results?
* Navigate app easily?

---

# Metrics

Measure:

* Task completion rate
* User satisfaction
* Error rate

---

# Part L — Accessibility Design

Support:

---

## Large Fonts

---

## High Contrast Mode

---

## Voice Guidance

---

## Simple Language

---

# Part M — Performance Benchmarking

Measure:

---

## Startup Time

---

## Inference Time

---

## Memory Usage

---

## Battery Consumption

---

# Target

Prediction:

```text id="d8rmn8"
< 3 Seconds
```

preferred.

---

# Part N — End-to-End Workflow Testing

Validate:

Tumor workflow.

---

Validate:

Anemia workflow.

---

Validate:

Multi-task workflow.

---

Pipeline:

```text id="7n7r5i"
User
↓
Camera
↓
Model
↓
Explanation
↓
Recommendation
```

---

# Part O — Demo Preparation

Create:

---

## Demo Video

---

## Screenshots

---

## Architecture Diagram

---

## Usage Documentation

---

These become valuable for:

* Internships
* Resume
* GitHub
* Research paper

---

# Benchmark Study

Evaluate:

| Metric              | Value |
| ------------------- | ----- |
| Startup Time        |       |
| Inference Time      |       |
| RAM Usage           |       |
| Battery Usage       |       |
| Offline Performance |       |

---

# Research Questions

RQ1

Can users operate the system correctly?

---

RQ2

Can the model perform well on-device?

---

RQ3

Can explanations improve usability?

---

RQ4

Can the application remain fully offline?

---

# Connection To Future Phases

This phase directly supports:

## Phase 16

Robustness Testing

Test under real-world conditions.

---

## Phase 17

Clinical Validation Simulation

Evaluate practical usefulness.

---

## Phase 18

Research Publication

Application section.

---

# GitHub Structure

```text id="0u0lkn"
medical-screening-app/

├── flutter_app/
├── camera/
├── preprocessing/
├── inference/
├── explainability/
├── uncertainty/
├── history/
├── testing/
├── docs/
└── README.md
```

---

# Resume Outcome

After Phase 15:

"Developed a fully offline smartphone-based medical screening application integrating graph-based multi-task AI models, explainability, uncertainty estimation, and edge inference for tumor and anemia screening."

---

# Research Contribution Potential

Many projects end at:

```text id="u59r86"
Model Evaluation
```

This phase reaches:

```text id="7u2gbn"
Real User Interaction
```

which significantly strengthens both research and industry relevance.

---

# Success Criteria

Phase 15 is complete only if:

✓ Mobile application developed

✓ Tumor screening module integrated

✓ Anemia screening module integrated

✓ Explainability dashboard integrated

✓ Uncertainty dashboard integrated

✓ Offline inference validated

✓ Risk assessment engine implemented

✓ Performance benchmark completed

✓ Demo video created

✓ Technical report completed

Only after all of the above should Phase 16 begin.
