# Anemia Detection — Research Library

> Phase -1 topic scaffold for **Phase 3 (palm/conjunctiva anemia)** literature.

## Reading order
1. WHO 2008 — *Worldwide prevalence of anaemia 1993–2005* — epidemiology anchor.
2. Collings 2016 — *Noninvasive detection of anemia using digital photographs of palpebral conjunctiva*.
3. Dimauro 2018 — *Anemia detection based on sclera image*.
4. Wang 2020 — *Smartphone-based anemia detection* — close to our deployment target.
5. McManus 2020 — *Anemia detection via smartphone imaging of fingernail beds* — mobile-first.

## Phase 3 plan
- Pick ONE input modality (palm or conjunctiva) for v1; palm is easier to control.
- Train MobileNetV3-Small from timm with binary output (anemia / not).
- Augment aggressively (HSV, brightness).
- Calibration with Platt scaling on a held-out set.

## Where this connects to the rest of the project
- Phase 10 MTL reuses this model as a second task head.
- Phase 14 quantization is mandatory here — the model MUST fit on a phone.
- Phase 15 wraps it in a Flutter app.

## Status

**2026-07-20 — Anemia unblocked.**

- ❌ → ✅ **Dataset B1 pinned**: CP-AnemiC (Appiahene et al. 2023, *Medicine in Novel Technology and Devices*, DOI 10.1016/j.medntd.2023.100045). Public pediatric conjunctiva benchmark with binary anemia labels, ~1,200 images. Source: <https://www.sciencedirect.com/science/article/pii/S2590093523000395>. See `docs/phase_0/DATASET_SURVEY.md` §B1.
- 🟡 secondary datasets added: AneRBC (Shahzad et al. 2024, RBC microscopy, WHO 4-class severity, DOI 10.1093/database/baae120); Yakimov et al. 2024 fingernail-Hb regression (Nature Scientific Data, DOI 10.1038/s41597-024-03895-9). See §B2 / §B3.
- 2 paper-notes added: `research-library/anemia/medntd_appiahene_2023.md`, `research-library/anemia/database_shahzad_2024.md`.
- Phase 3 (model) work now unblocked.
- Open: still need ≥ 1 more anemia paper-note (target 3+) before literature review starts.

**2026-07-22 — Anemia paper pool widened (now 4 paper-notes).**

- 2 follow-up paper-notes added: `research-library/anemia/natbiomedeng_mitani_2020.md` (retinal fundus DL — Nat Biomed Eng), `research-library/anemia/ieeemeas_dimauro_2018.md` (sclera colourimetry + classical ML — IEEE MeMeA).
- These extend the modality sweep beyond conjunctiva (B1) and RBC (B2) into **retinal** and **sclera** — useful as comparator + classical baseline for Phase 3.
- `docs/phase_0/papers.csv` now has 23 rows; `references.bib` has 23 entries.
- Anemia literature gate (≥ 3 paper-notes) is now comfortably met; ready to start drafting the literature-review outline.
- Open: still need at least one paper-note on the **smartphone deployment / Flutter edge path** to make the anemia story complete through Phase 15.

**2026-07-22 (later same day) — Smartphone edge path now covered (5 paper-notes total).**

- 1 follow-up paper-note added: `research-library/anemia/biomedopt_mannino_2018.md` (P25) — Mannino et al. 2018, *Biomedical Optics Express*, DOI 10.1364/BOE.9.001164. Smartphone app for point-of-care Hb determination from ~30 s of fingernail-bed video; Hb MAE ≈ 0.9–1.2 g/dL on ≈ 100 adult patients. PPG + skin-colour classical pipeline. Provides:
  - a **Phase 3 classical baseline** alongside Dimauro 2018 (P23) sclera-colorimetry (the floor our DL model must beat);
  - a **Phase 15 Flutter-app UX template** (rear camera + ROI guide + countdown) for the conjunctiva capture flow;
  - a **Phase 14 PPG-preprocessing** module that quantises well at low precision.
- `docs/phase_0/papers.csv` now has 25 rows; `references.bib` has 25 entries.
- Anemia literature gate (≥ 3) and modality-sweep gate (conjunctiva + retinal + sclera + smartphone-PPG = 4 modalities) are both **MET**.
- Open: nothing anemia-blocking. The literature-review outline (planned for Step 4) will use these 5 paper-notes as the anemia sub-section.
