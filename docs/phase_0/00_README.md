# Phase 0 — Literature Review & Research Foundation

**Status:** Scaffold created, reading in progress.
**Phase boundary tag (incoming):** `phase-0-scaffold` (this commit) → later `phase-0-complete` (30–50 papers).
**Restore point before this phase:** tag `phase--1-complete` → commit `c9d2c47`.

## What's in this folder

| File | Purpose | When to touch it |
|---|---|---|
| `00_README.md` (this file) | Phase 0 dashboard — open this first | Whenever you want to see "where am I?" |
| `PHASE_0_PROGRESS.md` | Running checklist matching `complete roadmaps/phase_0.md` §"Success Criteria" | Once per week |
| `RESEARCH_SPREADSHEET.md` | How to read / sort / filter the spreadsheet | Only if format changes |
| `papers.csv` | **THE** spreadsheet — one row per paper, append-only | **After every paper you read** |
| `DATASET_SURVEY.md` | Tumor + anemia dataset inventory + license notes | Once now, refresh after first paper-notes |
| `PROBLEM_FORMULATION.md` | RQ1–RQ4, objectives, proposed methodology | Draft v1 now, refresh at ~10 / ~25 / 50 papers |
| `LITERATURE_REVIEW_OUTLINE.md` | 8-section skeleton for the final Literature Review Report v1 | Reference only — don't fill yet |
| `PAPER_NOTE_TEMPLATE.md` | Copy-paste template for every paper-note | Reference only |

## Per-topic paper-notes live elsewhere
Paper-by-paper summaries live in `research-library/<topic>/` (one .md file per paper):

```
research-library/
├── anemia/         ← conjunctiva / hemoglobin papers
├── classification/ ← CNN baselines (ResNet, EfficientNet, ConvNeXt)
├── edge_ai/        ← TFLite, ONNX, quantization, pruning, KD
├── gnn/            ← GCN, GAT, GraphSAGE, medical-imaging GNNs
├── graphs/         ← superpixel graph construction
├── segmentation/   ← U-Net, Attention U-Net, ISIC segmentation
├── ssl/            ← SimCLR, MoCo, BYOL, DINO
├── transformers/   ← ViT, Swin, DeiT
└── xai/            ← Grad-CAM, SHAP, IG, GNNExplainer
```

## Daily loop (the only thing you need to remember)

1. **Read** one paper (or skim two).
2. **Copy** `PAPER_NOTE_TEMPLATE.md` → `research-library/<topic>/<venue>_<author>_<year>.md`.
3. **Fill** the template (≈ 20–30 minutes).
4. **Append** one row to `papers.csv`.
5. **Commit.** Push when convenient (daily is fine).

## Stop / pass criteria
Per `complete roadmaps/phase_0.md`, Phase 0 is complete only when **all** of:
- [ ] 30–50 papers reviewed and recorded in `papers.csv` + `research-library/<topic>/`.
- [ ] `PROBLEM_FORMULATION.md` v3 finalized (revised after ≥ 10 and ≥ 25 papers).
- [ ] `DATASET_SURVEY.md` filled with ≥ 4 tumor + ≥ 2 anemia datasets.
- [ ] `LITERATURE_REVIEW_v1.md` compiled from paper-notes.
- [ ] Research questions frozen.
- [ ] Proposed methodology section drafted.
- [ ] Tag `phase-0-complete` cut on `main`.

Only then start Phase 1 (model code).