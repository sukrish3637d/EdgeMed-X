"""Bump PROBLEM_FORMULATION.md to v0.4."""
from pathlib import Path

p = Path("docs/phase_0/PROBLEM_FORMULATION.md")
text = p.read_text(encoding="utf-8")

# 1. Update version header (v0.3 -> v0.4)
text = text.replace(
    "> **Version:** v0.3 (refreshed at 25 papers; M2 ≥25 crossed; next refresh v0.4 at ≥50 OR Lit Review v1 compiled).",
    "> **Version:** v0.4 (frozen at Lit Review v1 compile — M5 gate MET). No RQ changes since v0.3; RQ1-RQ4 remain stable. New section §8 (Risks & open questions) appended.",
)

text = text.replace(
    "> **Owner:** EdgeMed-X repo. **Last updated:** 2026-07-24.",
    "> **Owner:** EdgeMed-X repo. **Last updated:** 2026-07-29.",
)

# 2. Update the M2 hand-off block (line 114)
text = text.replace(
    "- [x] 30–50 papers entered into `papers.csv` — **25/50 at v0.3; M2 ≥25 MET 2026-07-24 (commit 22ae8df)**; 30-papers M3 still open.",
    "- [x] 30–50 papers entered into `papers.csv` — **32/50 at v0.4; M3 ≥30 MET 2026-07-28 (commit 14)**; 50-papers upper bound not required.",
)
text = text.replace(
    "- [x] RQ1–RQ4 frozen above — **v0.3 makes no RQ changes** (see §Changelog).",
    "- [x] RQ1–RQ4 frozen above — **v0.4 makes no RQ changes** (see §Changelog); RQ1–RQ4 remain stable since v0.1.",
)
text = text.replace(
    "- [ ] `LITERATURE_REVIEW_v1.md` compiled from paper-notes (≥ 8 sections) — **PENDING**; skeleton draft slated for commit 14 (M3 step).",
    "- [x] `LITERATURE_REVIEW_v1.md` compiled from paper-notes (≥ 8 sections) — **MET 2026-07-29** (commit 15): 10 sections, ~ 32 000 chars, 32 cited paper-ids, all resolved in `references.bib`.",
)
text = text.replace(
    "- [ ] Tag `phase-0-complete` cut on `main` — **PENDING** (gate is M5 = 50 papers OR Lit Review v1 compiled).",
    "- [x] Tag `phase-0-complete` cut on `main` — **READY** at end of commit 15; Lit Review v1 compile has triggered M5.",
)

# 3. Append a §8 "Risks & open questions" section before the Changelog.
risks_block = """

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

"""

# Insert before "## Changelog"
text = text.replace("## Changelog", risks_block + "## Changelog")

# 4. Add the v0.4 changelog entry at the end.
v04_entry = """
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

"""
text = text.rstrip() + v04_entry

p.write_text(text, encoding="utf-8", newline="\n")
print(f"PROBLEM_FORMULATION.md bumped to v0.4; new size: {len(text)} chars")
