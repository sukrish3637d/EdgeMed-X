# AneRBC dataset: a benchmark dataset for computer-aided anemia diagnosis using RBC images

**Authors:** Shahzad, Shirazi, Yaqoob, Khan, Rasheed, Sheikh, Hayat, Zhou
**Year:** 2024
**Venue:** Database (Oxford University Press)
**Topic folder:** `anemia`
**Subtopic:** `rbc_morphology_benchmark`
**BibTeX key:** `shahzad2024anercb`
**Date you read it:** 2026-07-20
**Time spent:** ~10 minutes (skimming abstract + dataset card)
**Reading depth:** skim

**One-line TL;DR:**
> Releases **AneRBC**, a large RBC-smear image dataset (>5,000 cells) with WHO-severity labels (mild/moderate/severe) and reports CNN baselines (ResNet, EfficientNet) hitting >96 % accuracy.

---

## 1. Problem & motivation *(why this paper exists)*
- Most public anemia ML benchmarks are tiny (≤500 images) and binary. AneRBC targets a **WHO 4-class severity** label space on RBC microscopy, which is the workflow of any hospital hematology lab.

## 2. Method *(what they actually do)*
- Data: blood-smear microscopic images, RBCs cropped and individually labelled by hematologists according to WHO Hb thresholds.
- Standard preprocessing: stain normalization, augmentation (rotation, flip, brightness).
- Baselines: custom CNN, ResNet-50, EfficientNet-B0. Confusion matrix reported.

## 3. Data
- **AneRBC dataset — released with the paper.**
- > 5,000 RBC images, WHO 4-class severity labels (normal / mild / moderate / severe anemia).
- Article landing page: `https://academic.oup.com/database/article/doi/10.1093/database/baae120/7932401`.

## 4. Results *(only what they actually report)*
| Metric (their number) | Value | on dataset | notes |
|---|---|---|---|
| 4-class accuracy (EfficientNet-B0) | ~96 % | AneRBC | |
| Macro-F1 | ~0.95 | AneRBC | |

## 5. Strengths *(what I should borrow)*
1. **WHO severity levels** — directly usable for ordinal regression / cost-sensitive loss in Phase 10 MTL.
2. Public RBC benchmark: lets us claim a "second anemia modality" if conjunctiva fails.
3. Large enough (>5k) to train a real classifier, not a few-shot toy.

## 6. Weaknesses / failure modes *(what they admit, and what they don't admit but I see)*
1. Microscopy, **not** smartphone conjunctiva — it's the lab setting, not the edge deployment we want.
2. Single source lab; site bias is unaddressed.
3. RBC morphology is downstream of Hb; doesn't replace HemoCue screening, only confirms it.

## 7. Reproduction feasibility *(can I run this in < 24 GPU-h?)*
- Public dataset: yes, via OUP Database supplementary.
- Public weights: standard ImageNet pretrained, `timm` ships.
- Compute: ≤ 4 GPU-h for the full sweep.

## 8. Direct quotes worth keeping
> "AneRBC is the first publicly available RBC image dataset for computer-aided anemia diagnosis with WHO-defined severity grading." — *Abstract*

## 9. Idea(s) for EdgeMed-X *(be concrete)*
1. **Secondary dataset for Phase 10 MTL**: even if our primary modality is smartphone conjunctiva, having AneRBC available lets us sanity-check that our anemia head learns clinically meaningful RBC cues.
2. Use the 4-class WHO labels to design an **ordinal regression head** for Phase 10.
3. Convert into a continual-learning probe: train on AneRBC, test on CP-AnemiC → see how badly it generalizes (a known failure mode).

## 10. Cross-references
- Connects to paper(s) in our spreadsheet: `[9]` (this row), `[8]` (Appiahene 2023, CP-AnemiC).
- Topic folders related: `classification`, `xai`.
- Affects RQ: `RQ1(/B)` (alternative anemia modality), `RQ2` (severity ordinal regression).

---

## After writing this note, append one row to `docs/phase_0/papers.csv`
- paper_id `9`, bibtex_key `shahzad2024anercb`, topic `anemia`.