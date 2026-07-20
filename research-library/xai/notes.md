# Explainable AI — Research Library

> Phase -1 topic scaffold for **Phase 11 (Grad-CAM + GNN explainer)** literature.

## Reading order
1. Selvaraju 2017 — *Grad-CAM* (Gradients weighted class activation mapping).
2. Chattopadhyay 2018 — *Grad-CAM++* — better localization.
3. Sundararajan 2017 — *Axiomatic Attribution for Deep Networks* (Integrated Gradients).
4. Lundberg 2017 — *A Unified Approach to Interpreting Model Predictions* (SHAP).
5. Ying 2019 — *GNNExplainer: Generating Explanations for Graph Neural Networks*.
6. Schlichtkrull 2021 — *Interpreting Graph Neural Networks for NLP* (also relevant).

## Phase 11 plan
- Grad-CAM, Grad-CAM++, Score-CAM, Eigen-CAM on ResNet/EfficientNet/ViT baselines.
- Integrated Gradients via Captum on the same models.
- GNNExplainer on Phase 8/9 model for paper figure #2.
- Side-by-side comparison on 5 melanoma + 5 benign ISIC cases.

## What to capture in the paper
- Visual quality (does the explanation match the lesion?)
- Stability across runs (same input → same heatmap?)
- Faithfulness (remove "important" pixels → confidence drop?)
- Human-grounded (in Phase 17 we ask clinicians to score).

## Status (Phase 0 progress)

- [x] Captum csv row (`papers.csv` paper_id=11) — 2026-07-20
- [x] Grad-CAM paper-note (`iccv_selvaraju_2017.md`) — 2026-07-20
- [x] Grad-CAM++ paper-note (`wacv_chattopadhyay_2018.md`) — 2026-07-20
- [ ] Integrated Gradients, SHAP, GNNExplainer paper-notes

**XAI coverage for RQ5/Phase 11:** Captum ✅ (csv only), Grad-CAM ✅, Grad-CAM++ ✅ — **3 of 5 planned**. Gradient-based saliency family now covered (parent + multi-instance extension). Axiomatic and graph-specific methods still pending.
