# PHASE 9 — GNN + LSTM Hybrid Architecture for Multi-Scale Medical Reasoning

## Duration

5–7 Weeks

---

# Purpose

This phase implements the core architecture originally proposed in your project.

Everything before this phase built the foundation:

✓ CNN Baselines

✓ Segmentation

✓ Medical Features

✓ SSL Features

✓ Vision Transformers

✓ Graph Construction

✓ GCN

✓ GraphSAGE

✓ GAT

Now we answer:

> Can sequential modeling of graph representations improve medical diagnosis?

This is where your project becomes significantly more novel than a standard GNN paper.

---

# Why This Phase Matters

Most graph-based medical papers do:

```text id="8zz0zn"
Graph
↓
GNN
↓
Prediction
```

Your architecture:

```text id="n6z0a4"
Graph
↓
GNN
↓
Graph Embeddings
↓
LSTM
↓
Prediction
```

The hypothesis:

The graph captures spatial relationships.

The LSTM captures sequential dependencies among graph regions.

---

# Final Deliverables

## Deliverable 1

Hybrid Architecture Literature Review

Study:

* GNN + LSTM papers
* Spatial-temporal GNNs
* Sequential graph learning

---

## Deliverable 2

Graph Embedding Pipeline

---

## Deliverable 3

GNN + LSTM Architecture

---

## Deliverable 4

Tumor Hybrid Model

---

## Deliverable 5

Anemia Hybrid Model

---

## Deliverable 6

Benchmark Comparison Report

---

## Deliverable 7

Phase 9 Technical Report

15–20 pages

---

# Core Research Questions

RQ1

Can LSTMs improve graph-based diagnosis?

---

RQ2

What sequence should be fed into the LSTM?

---

RQ3

Do graph embeddings contain temporal-like structure?

---

RQ4

Does the hybrid model outperform standalone GNNs?

---

# Part A — Understanding Why LSTM Is Needed

A reviewer may ask:

> "Graphs are not sequences. Why use an LSTM?"

You must answer this.

---

# Motivation

A lesion contains multiple regions.

Example:

```text id="h50cwb"
Region A

Region B

Region C

Region D
```

Relationships may not be captured fully by one aggregation step.

We want to model:

```text id="d02h9g"
Region A
→ Region B
→ Region C
→ Region D
```

as a learned sequence.

---

# Part B — LSTM Fundamentals

Study:

## Hidden State

---

## Cell State

---

## Forget Gate

---

## Input Gate

---

## Output Gate

Understand mathematically.

---

# Part C — Graph Embedding Extraction

From Phase 8.

For every graph:

```text id="9odc9v"
Graph
↓
GAT
↓
Node Embeddings
```

Example:

```text id="3u0tcz"
150 Nodes

150 Embeddings
```

These become the sequence.

---

# Part D — Sequence Generation Strategies

This is one of the most important experiments.

---

## Strategy 1

Spatial Ordering

Order nodes according to image position.

Example:

```text id="pdb7zi"
Top Left
↓
Bottom Right
```

---

## Strategy 2

Lesion-Centered Ordering

Start from lesion center.

Expand outward.

---

## Strategy 3

Attention Ordering

Use GAT attention scores.

Highest attention first.

---

## Strategy 4

Feature Similarity Ordering

Cluster similar nodes.

Generate sequence.

---

# Research Experiment

Compare all strategies.

---

# Part E — Hybrid Architecture Design

Baseline:

```text id="t86d0y"
Graph
↓
GAT
↓
Pooling
↓
Classifier
```

Hybrid:

```text id="q3pb79"
Graph
↓
GAT
↓
Node Embeddings
↓
LSTM
↓
Classifier
```

---

# Architecture V1

Simple Hybrid

```text id="6u7lbz"
GAT
↓
LSTM
↓
MLP
↓
Prediction
```

Train first.

---

# Architecture V2

Bidirectional LSTM

```text id="2o78p6"
GAT
↓
Bi-LSTM
↓
Classifier
```

More powerful.

---

# Architecture V3

Multi-Layer LSTM

```text id="8pn4dx"
GAT
↓
LSTM
↓
LSTM
↓
Classifier
```

Advanced experiment.

---

# Part F — Tumor Hybrid Model

Train:

```text id="lm9r2s"
Tumor Graphs
↓
GAT
↓
LSTM
↓
Tumor Prediction
```

Metrics:

* Accuracy
* Precision
* Recall
* F1
* ROC-AUC

---

# Part G — Anemia Hybrid Model

Train:

```text id="jlwm8u"
Anemia Graphs
↓
GAT
↓
LSTM
↓
Prediction
```

Compare with Phase 3 baseline.

---

# Part H — Graph-Level Sequential Attention

Advanced Study

Combine:

```text id="w3otvy"
Graph Attention
+
LSTM Attention
```

Goal:

Understand:

Which graph regions matter most?

---

# Part I — Explainability

Generate:

## GAT Attention Maps

---

## LSTM Importance Scores

---

## Combined Visualizations

Show:

```text id="8rx1t8"
Image
↓
Important Regions
↓
Important Sequence Elements
```

This becomes a strong research figure.

---

# Benchmark Comparison

Create:

| Model        | Accuracy | F1 | ROC-AUC |
| ------------ | -------- | -- | ------- |
| ResNet50     |          |    |         |
| ViT          |          |    |         |
| GCN          |          |    |         |
| GraphSAGE    |          |    |         |
| GAT          |          |    |         |
| GAT + LSTM   |          |    |         |
| GAT + BiLSTM |          |    |         |

---

# Ablation Studies

Critical for publication.

---

## Study 1

Without LSTM

vs

With LSTM

---

## Study 2

Different Sequence Strategies

---

## Study 3

Single LSTM

vs

Bi-LSTM

---

## Study 4

Different Embedding Sizes

---

## Study 5

Different Graph Sizes

---

# Statistical Validation

Perform:

## Paired t-Test

or

## Wilcoxon Test

Determine whether improvement is significant.

---

# Embedding Analysis

Extract:

```text id="04o9u7"
GNN Embeddings

Hybrid Embeddings
```

Visualize:

* t-SNE
* UMAP

Compare clustering quality.

---

# Research Questions

RQ1

Does sequential graph reasoning improve diagnosis?

---

RQ2

Which ordering strategy works best?

---

RQ3

Do hybrid embeddings contain richer information?

---

RQ4

Can hybrid models improve explainability?

---

# Connection To Future Phases

This phase directly enables:

## Phase 10

Multi-Task Learning

Shared GNN backbone + task-specific heads.

---

## Phase 11

Explainable AI

Rich hybrid explanations.

---

## Phase 14

Edge Optimization

Compression of hybrid architecture.

---

# GitHub Structure

```text id="54wnku"
gnn-lstm-hybrid/

├── graph_embeddings/
├── sequence_generation/
├── lstm/
├── bilstm/
├── attention/
├── explainability/
├── benchmarks/
├── reports/
└── README.md
```

---

# Resume Outcome

After Phase 9:

"Developed a hybrid Graph Neural Network and LSTM architecture for medical image analysis, modeling both spatial graph relationships and sequential feature dependencies for tumor and anemia screening."

---

# Research Contribution Potential

This phase is one of the strongest publication candidates in the entire roadmap because it moves beyond:

```text id="j0w5qh"
CNN

Transformer

GNN
```

into:

```text id="rjbck8"
Graph Representation Learning
+
Sequential Modeling
```

which is significantly less common in medical screening systems.

---

# Success Criteria

Phase 9 is complete only if:

✓ GNN + LSTM architecture implemented

✓ Tumor hybrid model trained

✓ Anemia hybrid model trained

✓ Sequence strategy comparison completed

✓ Benchmark report completed

✓ Explainability analysis completed

✓ Statistical significance testing completed

✓ Technical report completed

Only after all of the above should Phase 10 begin.
