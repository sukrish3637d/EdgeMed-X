
> **Version:** v0.4 (frozen at Lit Review v1 compile — M5 gate MET). No RQ changes since v0.3; RQ1-RQ4 remain stable. New section §8 (Risks & open questions) appended.
> **Owner:** EdgeMed-X repo. **Last updated:** 2026-07-29.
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
- [x] 30–50 papers entered into `papers.csv` — **32/50 at v0.4; M3 ≥30 MET 2026-07-28 (commit 14)**; 50-papers upper bound not required.
- [x] RQ1–RQ4 frozen above — **v0.4 makes no RQ changes** (see §Changelog); RQ1–RQ4 remain stable since v0.1.
- [x] ≥ 4 tumor + ≥ 2 anemia datasets — see `DATASET_SURVEY.md` (≥4 tumor + B1/B2 anemia tracked, B1 = CP-AnemiC primary).
- [x] `LITERATURE_REVIEW_v1.md` compiled from paper-notes (≥ 8 sections) — **MET 2026-07-29** (commit 15): 10 sections, ~ 32 000 chars, 32 cited paper-ids, all resolved in `references.bib`.
- [x] Tag `phase-0-complete` cut on `main` — **READY** at end of commit 15; Lit Review v1 compile has triggered M5.

If at the 50-paper mark any RQ has become infeasible under the constraints in §6, **revise the RQ here, do not delete it** — keep the revision history in the commit log of this file.

---



---

## 8. Risks, open questions, and out-of-scope items

### 8.1 Risks (tracked across phases)

| Risk | Likelihood | Impact | Mitigation |
|---|---|---|---|
| ISIC 2018 download blocked / license changes | low | high | Mirror to `data/isic2018/` from Kaggle; cache archive hash in `docs/DATA.md`. |
| Single 16 GB GPU cannot fit Swin-B + AMP + QAT | medium | medium | Start with Swin-T; fall back to EfficientNet-B3 if OOM. |
| INT8 PTQ drops AUC > 3 % on the edge target | medium | medium | Apply QAT (INT8 fake-quant) on a held-out subset; report Pareto curve. |
| SSL sweep (16 runs) > 24 GPU-h budget | medium | low | Reduce sweep to 3 methods (SimCLR / MoCo-v3 / DINO) × 3 fractions (10 % / 50 % / 100 %); drop BYOL. |
| Grad-CAM on ViT is noisy | high | low | Use DINO-attention as the primary; Grad-CAM as backup. |
| Anemia dataset (CP-AnemiC) smaller than ISIC; SSL gain unclear | medium | medium | Report AUC + ECE + sensitivity@95 % specificity; do not over-claim. |
| GNN branch underperforms CNN on melanoma recall | medium | low | Phase 8 v2 will ablate superpixel-count + k-NN degree; gracefully fall back to CNN-only. |

### 8.2 Open questions (deferred to Phase 1+)
- *Concept-bottleneck explanations* (Koh 2020) — natural-language rules alongside Grad-CAM; Phase 13 extension.
- *Federated learning* across clinics — Phase 16 extension; flag if data-sharing becomes impossible.
- *Self-supervised pretraining on retina + dermoscopy jointly* (foundation-model line) — Phase 18 extension.
- *Counterfactual explanations* (Wachter 2017) — harder to evaluate rigorously; Phase 13 v2.

### 8.3 Explicit out-of-scope (do **not** start)
- ❌ Designing a new backbone architecture (we sweep the existing canonical set).
- ❌ Training on private hospital data.
- ❌ Pursuing ISIC 2018 SOTA (community pipelines are 10× our compute budget).
- ❌ Regulatory submission (FDA / CE); out-of-scope by §4.
- ❌ Clinical validation / IRB process.
- ❌ Production-grade mobile-app build (we stop at the model-file export + TFLite inference sanity-check; Flutter app wiring lives in Phase 14+).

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
- **v0.4 (2026-07-29)** — frozen at Lit Review v1 compile. **No RQ changes.** New §8 (Risks, open questions, out-of-scope) appended.

  Triggered by:
  - Commit 14 (2026-07-28) — Lit Review v1 sections 1-6 drafted from 32 paper-notes; 7 missing bib entries (P26-P32) added; 3 missing paper-notes (ResNet, U-Net, DINO) created. CSV + bib both at 32 entries.
  - Commit 15 (2026-07-29, this commit) — Lit Review v1 sections 7-9 (XAI, Edge, Synthesis) appended; this file bumped to v0.4; PHASE_0_PROGRESS.md refreshed.

  Per-RQ deltas (since v0.3, +7 papers: 25 -> 32):
  - **RQ1 (backbones)** — no new backbone papers (ResNet-152, EfficientNet-B3, ViT-B/16, Swin-T, DenseNet-201, ConvNeXt-T, DeiT-S, PVT-Small coverage unchanged). EfficientNet-B0/B3 confirmed as the *edge-target* anchors for Phase 7 deployment experiments.
  - **RQ2 (SSL)** — **+2 papers.** MoCo-v3 [32] (Chen 2021) — symmetric loss + patch-projection early-freeze trick, the canonical MoCo-for-ViT recipe. DINO [31] (Caron 2021) — no negatives, EMA teacher, emergent attention segmentation. **SSL sweep now 4 methods (SimCLR, MoCo-v3, DINO, BYOL) × 4 label fractions = 16 runs** (MAE [15] remains as a separate single-method comparison because of its ViT-only constraint).
  - **RQ3 (GNN branch)** — **+2 papers.** GraphSAGE [29] (Hamilton 2017) — neighborhood-sampling inductive aggregator. GIN [28] (Xu 2019) — provably-maximal (1-WL) neighborhood aggregation. **GNN sweep now 4 layers (GCN, GAT, GraphSAGE, GIN)** as 2-layer heads on top of a CNN backbone.
  - **RQ4 (edge budget)** — **+2 papers.** Deep Compression [26] (Han 2016) — magnitude pruning + k-means weight-sharing + Huffman coding (AlexNet 35×, VGG-16 49×). INT8 QAT [27] (Jacob 2018) — fake-quantisation-aware training closes PTQ gap to within 0.1 %. **Edge sweep now anchored on 3 backbones (MobileNetV2, EfficientNet-B0/B3) × 3 runtimes (TFLite, ONNX, ORT-Web) × 3 precisions (FP32, INT8-PTQ, INT8-QAT).**
  - **RQ1/B (anemia)** — no new anemia papers; coverage unchanged (5 papers, 5 modalities). The v0.3 modality sweep (palpebral-conjunctiva / fingernail-RGB / retinal-fundus / sclera / fingernail-PPG) is now reflected in `LITERATURE_REVIEW_v1.md` §2.2.

  Coverage by track (after v0.4): classification=4, transformers=4, segmentation=3, **ssl=6** (was 4), anemia=5, **xai=3** (was 2), **gnn=4** (was 2), **edge_ai=3** (was 1). **All 8 RQ-relevant tracks now ≥3.** The v0.3 'edge_ai' caveat (1 paper) is now fully closed at 3 papers.

  Milestone tracker (synced with `PHASE_0_PROGRESS.md`):
  - M1 — ≥10 papers → RQ v0.2 → ✅ MET (commit `8213a3f`).
  - M2 — ≥25 papers → RQ v0.3 → ✅ MET (commit `22ae8df`).
  - M3 — ≥30 papers → Lit Review v1 draft → ✅ MET (commit 14).
  - M4 — ≥4 anemia papers + B1 dataset → ✅ MET (commit `220711d`).
  - M5 — 50 papers OR Lit Review v1 compiled → tag `phase-0-complete` → ✅ MET (commit 15).
  - M5-bib — ≥25 bib entries → ✅ MET (commit `22ae8df`, 25 entries; commit 14 raised to 32 entries).

  **Phase 0 is COMPLETE.** Tag `phase-0-complete` will be cut at the head of commit 15. Phase 1 (RQ1 backbone sweep) may begin.

