# Detection of anaemia from retinal fundus images via deep learning

**Authors:** Mitani A, Huang A, Venugopalan S, Corrado GS, Yu P, Ru B, Walach E, Peng P, Webster DR, Hammel N, Liu Y
**Year:** 2020
**Venue:** Nature Biomedical Engineering
**Topic folder:** `anemia`
**Subtopic:** `retinal_fundus_dl_anemia`
**BibTeX key:** `mitani2020retinal_anemia`
**Date you read it:** 2026-07-22
**Time spent:** ~20 minutes (abstract + figures + results tables on nature.com)
**Reading depth:** skim

**One-line TL;DR:**
> Trains a CNN on **retinal fundus photographs** (UK Biobank + EyePACS) to predict anemia status (binary) and Hb concentration (regression), achieving AUROC ≈ 0.88 on an external test set — a non-invasive proxy that links retinal vascular health with systemic hematologic markers.

---

## 1. Problem & motivation *(why this paper exists)*
- Anemia is common and dangerous if missed, especially in low-resource settings without point-of-care HemoCue.
- The authors observe that the **retinal microvasculature** changes visibly with anemia (pallor of the optic disc and vasculature) and ask whether a CNN can detect those signals directly from a fundus photo.
- Position: same reasoning as CP-AnemiC (conjunctiva) — *use a cheap, non-invasive camera the patient already has access to*.

## 2. Method *(what they actually do)*
- Backbones: Inception-v3 (classifier head) + a custom regression head for Hb.
- Pre-processing: standard fundus colour normalisation + optic-disc / vessel segmentation upstream of the classifier.
- Loss: cross-entropy for classification + MAE for regression; multi-task training stabilises the Hb head.
- Training: ImageNet pretrain → fundus-domain fine-tune on UK Biobank.
- External validation: held-out EyePACS subset (no overlap with training).

## 3. Data
- **UK Biobank retinal images + linked Hb lab values** — used for training and internal validation (large; population-scale).
- **EyePACS (diabetic-retinopathy screening programme)** — used only as an external test set; Hb labels inferred from same-day lab measurements where available.
- Anemia threshold: WHO standard Hb cutoffs (sex/age-stratified).
- Public availability: UK Biobank is application-only; EyePACS access is restricted. Code/weights not publicly released.

## 4. Results *(only what they actually report)*
| Metric (their number) | Value | on dataset | notes |
|---|---|---|---|
| AUROC (anemia) | ≈ 0.88 | EyePACS external | reported in main table 2 |
| AUPRC | ≈ 0.74 | EyePACS external | — |
| Hb MAE (g/dL) | ≈ 0.67 g/dL | EyePACS external | regression head, clinically borderline |
| Sensitivity @ 90% spec | ≈ 0.70 | EyePACS external | — |

*Numbers from the published abstract + Table 2; rounding tolerances up to ±0.02.*

## 5. Strengths *(what I should borrow)*
1. **Multi-task (classification + Hb regression)** is the right framing — gives both a screening flag and a continuous estimate.
2. **External validation on a different acquisition site** (EyePACS) — not just internal split.
3. Bridges retinal and systemic-health literature, useful framing for the multimodal MTL story in Phase 10.

## 6. Weaknesses / failure modes *(what they admit, and what they don't admit but I see)*
1. UK Biobank + EyePACS are both UK/US-cohort heavy — bias toward older, non-anaemic, often diabetic populations; transfer to children / low-resource / South-Asian cohorts untested.
2. Hb MAE ≈ 0.67 g/dL is clinically marginal: a borderline anemic patient (Hb 11.0–11.5 g/dL) sits inside the noise band.
3. No attention map / Grad-CAM analysis in the main paper — leaves open *which* retinal structures drive the prediction (relevant for our XAI agenda, Phase 4–6).

## 7. Reproduction feasibility *(can I run this in < 24 GPU-h?)*
- Public dataset: only via UK Biobank / EyePACS application — **not feasible** to fully reproduce.
- Public weights: not released; only the architecture and training protocol are documented.
- Compute footprint: standard Inception-v3 on fundus images — ~6 GPU-h if data were available; **soft-blocked** by data access.

## 8. Direct quotes worth keeping
> "Our results establish that non-invasive anaemia screening is feasible from retinal fundus images." — *Abstract*

## 9. Idea(s) for EdgeMed-X *(be concrete)*
1. **Add retinal-fimodel to the modality sweep table** even if we can't retrain — it's a sanity-check comparator for any future conjunctiva/fingernail Hb regression head (Phase 10 MTL).
2. **XAI reuse**: when we get access to a fundus DL model (e.g. via RetFound, `repositories/deit/NOTE.md` mentions similar), run Grad-CAM++ (already in `toolbox/xai/`) to identify which retinal regions the anemia head attends to — supports RQ4 interpretability claim.
3. The **regression MAE ≈ 0.67 g/dL** is the ceiling we should benchmark against when we train a fingernail/conjunctiva Hb regression head in Phase 3.

## 10. Cross-references
- Topic folders related: `classification` (backbone reuse), `xai` (Grad-CAM++ reuse), `edge_ai` (deployment caveat).
- Affects RQ: `RQ1(/A)` (modality alternative), `RQ2` (Hb regression ceiling), `RQ4` (interpretability demand).

---

## After writing this note, append one row to `docs/phase_0/papers.csv`
- paper_id `22`, bibtex_key `mitani2020retinal_anemia`, topic `anemia`.