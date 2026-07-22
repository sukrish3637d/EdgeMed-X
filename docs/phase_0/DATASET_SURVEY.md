# Dataset Survey — Tumor + Anemia

Live inventory of every dataset touched or considered in Phase 0+. Update after each new dataset is encountered.

**Legend for use status:**
- ✅ = planned to train/evaluate on (target)
- 🟡 = background only (cited, not used)
- ❌ = considered then rejected (write reason in *why not*)

---

## A. Skin-lesion / dermatology datasets (tumor-classification + segmentation)

| # | Name | Year | Task | Size | Public? | License | Use status | Why not (if ❌) | Notes |
|---|---|---|---|---|---|---|---|---|---|
| A1 | **ISIC 2018 (Challenge)** | 2018 | Cls (7-way) + Seg | 10 015 imgs + 2594 masks | ✅ | CC-BY-NC | ✅ target | — | Task 1: lesion classification (HAM10000 derived). Task 2: lesion segmentation. Task 3: lesion attributes. We will use **Task 1** (cls) + **Task 2** (seg). Repository entry already in `repositories/isic_2018/NOTE.md`. |
| A2 | HAM10000 | 2018 | Cls (7-way) | 10 015 imgs | ✅ | CC-BY-NC | 🟡 background | — | ISIC 2018's underlying source. Cite but don't double-count. |
| A3 | PH2 Dataset | 2013 | Cls (3-way) + seg | 200 imgs | ✅ (request) | research-only | 🟡 background | — | Small but high-quality, useful for few-shot / external validation. |
| A4 | Derm7pt | 2019 | Cls + 7 criteria | ~2000 imgs | ✅ (request) | research-only | ❌ | Too small + 7-point checklist format differs from ISIC; not worth dual labelling. | Useful only as a sanity-check external set. |
| A5 | ISIC 2020 (SLAT) | 2020 | Binary melanoma | 33 126 imgs | ✅ | CC-BY-NC | 🟡 background | — | Larger but binary only — incompatible with our 7-way ISIC 2018 plan. Cite for melanoma-focused SOTA. |
| A6 | Fitzpatrick17k | 2022 | Cls with FST label | 17 000 imgs | ✅ | research-only | 🟡 background | — | Use later for **bias audit** (Phase 5 fairness). |

## B. Conjunctiva / anemia (Hb estimation) datasets

| # | Name | Year | Task | Size | Public? | License | Use status | Why not (if ❌) | Notes |
|---|---|---|---|---|---|---|---|---|---|
| B1 | **CP-AnemiC** (Appiahene et al.) | 2023 | Cls (anemic vs not) | ~1,200 imgs | ✅ | research-only (paper supplementary) | ✅ target | — | Pediatric palpebral-conjunctiva images from Ghana; paired HemoCue Hb labels; WHO age/sex cutoffs. Paper: *CP-AnemiC: A conjunctival pallor dataset and benchmark for anemia detection in children*, **DOI 10.1016/j.medntd.2023.100045**. Landing page: <https://www.sciencedirect.com/science/article/pii/S2590093523000395>. Single site, single camera, pediatric only — generalize with care. |
| B2 | AneRBC (Shahzad et al.) | 2024 | 4-cls WHO severity (normal / mild / moderate / severe) | >5,000 RBC imgs | ✅ | OUP Database (open) | 🟡 secondary | — | RBC-smear microscopy — NOT a smartphone conjunctiva benchmark, so doesn't replace B1, but useful as a second modality and for ordinal-regression MTL head design. Paper: *AneRBC dataset: a benchmark dataset for computer-aided anemia diagnosis using RBC images*, **DOI 10.1093/database/baae120**. Landing page: <https://academic.oup.com/database/article/doi/10.1093/database/baae120/7932401>. |
| B3 | Human Skin & Fingernails (Yakimov et al.) | 2024 | Regression (Hb g/dL) from fingernail photos | ~300 imgs | ✅ | Nature Scientific Data (open) | 🟡 secondary | — | Smaller than B1; paired Hb labels (g/dL) — useful as a **regression** benchmark to complement B1's binary task. **DOI 10.1038/s41597-024-03895-9**. Landing page: <https://www.nature.com/articles/s41597-024-03895-9>. |

> **B1 is now pinned (2026-07-20).** B2 and B3 added as secondary; both verified via Bohrium queries and URL-checked manually. Next: extend the table with camera model, lighting protocol, label procedure, and ethics/IRB columns once the actual dataset cards are opened in Phase 3.
>
> Companion literature (added 2026-07-22): P22 Mitani 2020 retinal (`research-library/anemia/natbiomedeng_mitani_2020.md`, Nat Biomed Eng) — retinal comparator / Hb-regression ceiling for B3; P23 Dimauro 2018 sclera (`research-library/anemia/ieeemeas_dimauro_2018.md`, IEEE MeMeA) — sclera classical-ML baseline anchoring the colour-proxy idea behind B1 conjunctiva pallor.

## C. Auxiliary / graph & SSL datasets

| # | Name | Year | Purpose | Use status | Notes |
|---|---|---|---|---|---|
| C1 | **ISIC 2018 superpixel graphs** (we build it) | — | Graph construction for GNN | ✅ target | Generated from A1 + SLIC; methodology defined in `complete roadmaps/phase_1.md`. |
| C2 | ImageNet-1k (subset) | various | SSL pretraining | ✅ target | Used in Phase 2/3 for SimCLR/MoCo/DINO pretraining. Download script in `toolbox/ssl/`. |

---

## Coverage targets (Phase 0 stop criterion: ≥ 4 tumor + ≥ 2 anemia)

- **Tumor (skin lesion)** — currently: 1 ✅ target (ISIC 2018) + 4 🟡 + 1 ❌ = **5 documented**. Need ≥ 4 detailed entries before Phase 1; we are already over the threshold.
- **Anemia** — currently: 0 detailed. Need **2 detailed before Phase 1**. This is the open work — start with the PubMed query `"conjunctiva anemia" deep learning` and pin the first dataset you find.