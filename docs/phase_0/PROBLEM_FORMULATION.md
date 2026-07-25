
> **Version:** v0.3 (refreshed at 25 papers; M2 ≥25 crossed; next refresh v0.4 at ≥50 OR Lit Review v1 compiled).
> **Owner:** EdgeMed-X repo. **Last updated:** 2026-07-24.
> **Source-of-truth roadmap:** `complete roadmaps/main_roadmap.md` §"Project Scope" + `phase_0.md`.

---

## 1. Domain motivation

Modern medical computer-vision is dominated by **cloud-only** deployment: dermatology support on a smartphone still routes the image to a GPU server. This is acceptable in a tertiary hospital, but **fails in rural and primary-care settings** for two reasons:
1. *No reliable network.* Many primary health centres lack uplink bandwidth. Latency and intermittent connectivity break inference pipelines.
2. *Privacy / patient consent friction.* Even when bandwidth exists, uploading identifying skin/eye photographs to remote servers routinely triggers consent gates that delay triage.

A more useful system is one that runs **on-device** (smartphone, embedded board, browser tab). Edge inference also enables a richer product: *real-time* camera-based feedback for self-screening (anemia, lesion triage) without round-tripping data anywhere.

This project addresses the engineering side of that vision: **can a clinically-meaningful medical-imaging CNN be trained and evaluated under resource budgets typical of a mobile-device deployment?**

---

## 2. Target application twin

We study **two** parallel classification problems on the same engineering scaffold — they share models, data-loaders, training loops, and export code, but differ in domain and metric. Doing both lets us show that the *system* generalises, not just the model on one dataset.

| Application | Input | Output | Primary dataset | Primary metric | Why it matters |
|---|---|---|---|---|---|
| **A. Skin-lesion triage** | Dermatoscope / phone RGB | 7-class lesion type (ISIC schema) | ISIC 2018 (Task 1) | Balanced accuracy + macro-F1 | Of all skin cancers, melanoma is curable if caught early. A phone-side triage model flags *"see a dermatologist now / by next month / cosmetic"* and is already a regulated product in the EU. |
| **B. Anemia screening** | Phone camera, palpebral conjunctiva | Binary (anemic / not) or regression (Hb g/dL) | TBD (anemia corpus, see `DATASET_SURVEY.md` B1) | MAE for Hb in g/dL; or ROC-AUC for binary | WHO estimates ~ 1.8 B people are anaemic; 50% of women + children in low-income settings have no affordable screening. Conjunctiva pallor is the WHO-endorsed clinical sign. A phone-side estimator brings Hb testing to < 1 USD per screen. |

Both applications inherit the same pipeline components: backbone CNN (ResNet / EfficientNet / Swin), optional SSL pretraining, optional segmentation of the lesion / eye ROI, optional GNN on superpixels, **and** TFLite / ONNX export for edge.

---

## 3. Research questions (RQ1–RQ4)

| ID | Question | How we will answer it |
|---|---|---|
| **RQ1** | What CNN / transformer backbone + training recipe matches the ISIC 2018 leaderboard on a **single consumer GPU** (16 GB) within a 24-h training budget, without external datasets? | Train ≥ 4 backbones (ResNet-50, EfficientNet-B3, Swin-T, ViT-B) under identical augmentation, optimizer, schedule. Log Pareto curves of `{params, latency, accuracy, Dice}.` |
| **RQ2** | Does **self-supervised pretraining** (SimCLR / MoCo-v3 / DINO) on lesion imagery close the gap when we shrink ISIC 2018 to a 1 k-image labelled subset, simulating the realistic world of small clinical datasets? | Run a labelled-size sweep (10 %, 25 %, 50 %, 100 % of labels) with both ImageNet-init and SSL-on-ISIC init. Measure AUC delta. |
| **RQ3** | Can a **superpixel-graph branch** (SLIC → k-NN → GCN/GAT) on top of a CNN backbone improve worst-class recall on minority lesion types (dermatofibroma, vascular)? | Add a GNN head; report confusion matrices; isolate minority-class AUC. |
| **RQ4** | What is the **end-to-end edge budget**: model size in MB, peak RAM, inference latency (warm/cold), and ROC-AUC loss after TFLite quantisation (FP32 → FP16 → INT8) on a phone-class CPU (Cortex-A76) / browser (WASM SIMD) / laptop (x86)? | Profile with `toolbox/deployment/export.py`, run a Quantisation-Aware Fine-Tune (QAF), report size-vs-AUC frontier. |

> These four RQs are deliberately **measurable in < 50 GPU-hours**, **answerable with publicly available datasets**, and **transparent in the failure mode** so the next researcher doesn't have to repeat our dead-ends.

---

## 4. Objectives & non-objectives

### In-scope objectives
1. Reproduce **at least one paper's headline number** on ISIC 2018 to validate the scaffold (per `docs/REPOSITORY_NOTES/EVALUATION_FRAMEWORK.md`).
2. Train ≥ 4 backbones; produce **Pareto frontier plots** (size × latency × accuracy × worst-class AUC).
3. Demonstrate an **on-device deployment** with measured latency (TFLite + ONNX + optionally PyTorch-LiteRT/EdgeTPU).
4. Add XAI overlays (Grad-CAM, IG, GNNExplainer) on ≥ 1 model, reviewed qualitatively.
5. Reproducible `python -m edgemed.<task>` entry-points + a one-line `docs/RUN.md` per task.

### Non-objectives (explicit exclusions)
- ❌ NOT aiming for SOTA on ISIC 2018 (community pipeline is much larger).
- ❌ NOT doing a clinical trial / IRB process.
- ❌ NOT designing new backbone architectures.
- ❌ NOT training on private hospital data.
- ❌ NOT claiming regulatory (FDA / CE) clearance.

---

## 5. Proposed methodology (high-level)

```
                  ┌──────────────────────────────┐
   raw image ───▶ │  preprocessing + aug (Imp.)  │  albumentations
                  └──────────────┬───────────────┘
                                 ▼
                  ┌──────────────────────────────┐
                  │   optional SSL pretraining   │  SimCLR / MoCo-v3 / DINO
                  │   (ImageNet-1k subset + ISIC)│  on unlabelled pool
                  └──────────────┬───────────────┘
                                 ▼
                  ┌──────────────────────────────┐
                  │   supervised backbone        │  ResNet/EffNet/Swin/ViT
                  │   (ISIC 2018 / anemia)       │
                  └──────────────┬───────────────┘
                                 ▼
                  ┌──────────────────────────────┐
                  │   optional GNN branch        │  SLIC superpixel + GAT
                  │   (RQ3 only)                 │  via torch-geometric
                  └──────────────┬───────────────┘
                                 ▼
                  ┌──────────────────────────────┐
                  │   XAI overlay (Grad-CAM etc.)│  Captum + Grad-CAM
                  └──────────────┬───────────────┘
                                 ▼
                  ┌──────────────────────────────┐
                  │   export + quantisation      │  TFLite / ONNX / FP16 / INT8
                  │   + on-device benchmark      │  latency, RAM, AUC drop
                  └──────────────────────────────┘
```

---

## 6. Engineering constraints (must be respected throughout)

| Constraint | Value | Where enforced |
|---|---|---|
| Single consumer GPU | ≤ 16 GB VRAM | batch-size sweep |
| Pretraining budget | ≤ 24 GPU-h | `toolbox/ssl/` time-budget assertions |
| Edge target | ≤ 25 MB FP32, ≤ 12 MB INT8 | `toolbox/deployment/export.py` size gate |
| Training reproducibility | 3 deterministic seeds; report mean ± std | `toolbox/<task>/seed.py` |
| Consent / privacy | No PHI, public datasets only | `.gitignore` data dirs, `docs/DATA_POLICY.md` (TBD) |
| License | All third-party code must be compatible with MIT/Apache-2 | `requirements*.txt` pinning + `repositories/<each>/NOTE.md` |

---

## 7. Success criteria for Phase 0 → Phase 1 hand-off

Phase 0 (literature review) is **complete** only when:
- [x] 30–50 papers entered into `papers.csv` — **25/50 at v0.3; M2 ≥25 MET 2026-07-24 (commit 22ae8df)**; 30-papers M3 still open.
- [x] RQ1–RQ4 frozen above — **v0.3 makes no RQ changes** (see §Changelog).
- [x] ≥ 4 tumor + ≥ 2 anemia datasets — see `DATASET_SURVEY.md` (≥4 tumor + B1/B2 anemia tracked, B1 = CP-AnemiC primary).
- [ ] `LITERATURE_REVIEW_v1.md` compiled from paper-notes (≥ 8 sections) — **PENDING**; skeleton draft slated for commit 14 (M3 step).
- [ ] Tag `phase-0-complete` cut on `main` — **PENDING** (gate is M5 = 50 papers OR Lit Review v1 compiled).

If at the 50-paper mark any RQ has become infeasible under the constraints in §6, **revise the RQ here, do not delete it** — keep the revision history in the commit log of this file.

---

## Changelog

- **v0.1 (2026-07-20)** — initial draft. 7 papers seeded in `papers.csv` (He ResNet, Ronneberger U-Net, Tan EfficientNet, Dosovitskiy ViT, Liu Swin, Chen SimCLR, Chen MoCo-v2). RQ1–RQ4 frozen.

- **v0.2 (2026-07-21, this commit)** — refresh at M1 threshold (≥10 papers; current state 21 papers). **No RQ changes** — RQ1–RQ4 remain stable. Coverage notes added per RQ reflecting the 19 new rows in `papers.csv`:
  - **RQ1 (backbones)** — backbones covered: ResNet-152, EfficientNet-B3, ViT-B/16, Swin-T, DenseNet-201, ConvNeXt-T, DeiT-S, PVT-Small. *Edge budget caveat:* ViT-B/16 FP32 is ≈344 MB and exceeds the §6 ≤ 25 MB FP32 budget without quantisation. RQ4 will need to evaluate a smaller ViT variant (ViT-Tiny/DeiT-Tiny) or QAT-aware training before claiming edge-viability.
  - **RQ2 (SSL)** — SSL methods covered: SimCLR, MoCo-v2, BYOL, MAE. *Labelled-size sweep* (§3 RQ2) is now defined across 4 methods × 4 label fractions = 16 training runs in Phase 2.
  - **RQ3 (GNN branch)** — GNN layers covered: GCN, GAT. SLIC superpixel + k-NN graph construction is still TBD in code; PyG drop-in confirmed by paper-note for both. *Over-smoothing:* GCN paper-note flags 3-layer ceiling as a hard limit on Cora-class graphs.
  - **RQ4 (edge budget)** — covered indirectly via paper-notes (MoCo-v2 single-16GB-GPU batch, BYOL batch-insensitive, MBConv INT8-friendly). No dedicated TFLite/INT8 deployment paper yet — flagged as a known gap to close before M5 (see `PHASE_0_PROGRESS.md` "Known issues"). **New anchor (commit 12):** MobileNets (Howard 2017, `arxiv_howard_2017_mobilenets.md`) — depthwise-separable convolutions + width-multiplier / resolution-multiplier trade-off. This now formally **opens** the `edge_ai` track at 1 paper-note and gives RQ4 a *directly relevant* citation for the MBConv / quantisation-friendly block choice. Still TBD before M5: ≥1 dedicated TFLite/INT8 QAT-style paper (e.g., Jacob 2018 or Han 2016 deep-compression).
  - **RQ1/B (anemia)** — sub-phase **no longer fully blocked**. B1 (CP-AnemiC, Appiahene 2023) and B2 (AneRBC, Shahzad 2024) identified. RQ1(/B) primary dataset now candidates: CP-AnemiC for binary classification (Phase 3 v1 baseline), AneRBC for 4-class severity (Phase 10 ordinal regression). M4 still requires 2 more anemia papers before Phase 1 can begin (tracked in `PHASE_0_PROGRESS.md`).

  Coverage by track (after v0.2): classification=4, transformers=4, segmentation=3, ssl=4, anemia=2, xai=2, gnn=2, edge_ai=0. All RQ-relevant tracks ≥ 2 except `edge_ai` (acknowledged gap).

- **v0.3 (2026-07-24)** — refresh at M2 threshold (≥25 papers; current state 25 papers, **M2 + M5-bib both MET**). Triggered by commits `220711d` (anemia P22, P23), `22ae8df` (edge-AI P24 + anemia P25). **No RQ changes** — RQ1–RQ4 remain stable. All four RQs still answerable under the §6 constraints.

  Per-RQ deltas (since v0.2, +4 papers):
  - **RQ1 (backbones)** — no new backbone papers. Coverage unchanged (ResNet-152, EfficientNet-B3, ViT-B/16, Swin-T, DenseNet-201, ConvNeXt-T, DeiT-S, PVT-Small). The v0.2 caveat about ViT-B/16 exceeding the 25 MB edge budget remains open and is now backed by MobileNets (RQ4) as the smallest viable alternative for the edge-target sweep.
  - **RQ2 (SSL)** — no new SSL papers. SimCLR / MoCo-v2 / BYOL / MAE remain the 4-method sweep for the Phase 2 labelled-size study.
  - **RQ3 (GNN branch)** — no new GNN papers. GCN + GAT still the only 2 covered; SLIC + k-NN graph construction still TBD in code.
  - **RQ4 (edge budget)** — **+1 paper.** MobileNets (Howard 2017, P24, `arxiv_howard_2017_mobilenets.md`) — depthwise-separable convolution + width-multiplier (α ∈ {1.0, 0.75, 0.5, 0.25}) + resolution-multiplier (ρ). Now formally anchors the §6 edge-target ≤25 MB FP32 / ≤12 MB INT8 envelope for the Phase 5 quantisation sweep. RQ4 also gains a *concrete* paper-note to cite in the eventual exported-model card.
  - **RQ1/B (anemia)** — **+3 papers** (P22, P23, P25) → 5 anemia papers total; **+1 modality** (fingernail-PPG via Mannino 2018, P25, `biomedopt_mannino_2018.md`) → **5 modalities** now: (i) palpebral conjunctiva RGB, (ii) fingernail RGB, (iii) retinal fundus, (iv) sclera, plus now (v) fingernail-PPG. **M4 (≥4 anemia papers + B1) MET 2026-07-22 (commit `220711d`)**. The anemia sub-phase is no longer blocked; Phase 1 tooling may begin. CP-AnemiC (B1, Appiahene 2023) remains the binary-classification primary; AneRBC (B2, Shahzad 2024) remains the 4-class-severity primary; Mannino 2018 / palm-PPG variants will be evaluated as a Phase 10+ extension if a public dataset surfaces.

  Coverage by track (after v0.3): classification=4, transformers=4, segmentation=3, ssl=4, **anemia=5**, xai=2, gnn=2, **edge_ai=1**. **All 8 RQ-relevant tracks now ≥1**, and 7/8 are ≥2. The `edge_ai` track is no longer at 0 but is still light (1 paper); flagged as a *partial* close, not full — ≥1 dedicated TFLite/INT8 QAT paper still pending before M5 (see PHASE_0_PROGRESS.md "Known issues").

  Milestone tracker (synced with `PHASE_0_PROGRESS.md`):
  - M1 — ≥10 papers → RQ v0.2 → ✅ MET (commit `8213a3f`).
  - M2 — ≥25 papers → RQ v0.3 → ✅ MET (this commit).
  - M3 — ≥30 papers → Lit Review v1 draft → ⏳ PENDING (next batch of 5 papers).
  - M4 — ≥4 anemia papers + B1 dataset → ✅ MET (commit `220711d`).
  - M5 — 50 papers OR Lit Review v1 compiled → tag `phase-0-complete` → ⏳ PENDING.
  - M5-bib — ≥25 bib entries → ✅ MET (commit `22ae8df`, 25 entries; used here as a *phased* sub-gate to keep the bibliography always 1:1 with `papers.csv`).
