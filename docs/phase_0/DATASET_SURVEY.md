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
| B1 | **Eye-Image / Palpebral Conjunctiva (open)** | varies | Cls (anemic vs not) | 200–2000 imgs | partial | varies | ✅ target | — | Will list the *specific* dataset in v2 once literature scan identifies it. |
| B2 | Anemia screener app datasets | varies | Regression (Hb g/dL) | ~10–500 imgs | mostly ❌ | n/a | 🟡 background | — | Small private datasets dominate this field. We'll cite methodology, not numbers. |
| B3 | NIL anemia corpus | 2024 (TBD) | Multi-task | TBD | TBD | TBD | 🟡 background | — | To be confirmed once we find a suitable release. |

> **B1/B2/B3 entries are stubs.** Fill in real dataset names + download links during the anemia paper-reading sub-phase (target 5–10 papers). Add columns to the table as you learn them (camera model, lighting protocol, label procedure, ethics/IRB).

## C. Auxiliary / graph & SSL datasets

| # | Name | Year | Purpose | Use status | Notes |
|---|---|---|---|---|---|
| C1 | **ISIC 2018 superpixel graphs** (we build it) | — | Graph construction for GNN | ✅ target | Generated from A1 + SLIC; methodology defined in `complete roadmaps/phase_1.md`. |
| C2 | ImageNet-1k (subset) | various | SSL pretraining | ✅ target | Used in Phase 2/3 for SimCLR/MoCo/DINO pretraining. Download script in `toolbox/ssl/`. |

---

## Coverage targets (Phase 0 stop criterion: ≥ 4 tumor + ≥ 2 anemia)

- **Tumor (skin lesion)** — currently: 1 ✅ target (ISIC 2018) + 4 🟡 + 1 ❌ = **5 documented**. Need ≥ 4 detailed entries before Phase 1; we are already over the threshold.
- **Anemia** — currently: 0 detailed. Need **2 detailed before Phase 1**. This is the open work — start with the PubMed query `"conjunctiva anemia" deep learning` and pin the first dataset you find.