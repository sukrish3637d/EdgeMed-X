# Detection of Anaemia from Sclera Images Using Image Processing and Machine Learning

**Authors:** Dimauro G, Logroscino G, Pulimeno MVL, Grimaldi P, Bettocchi A, Caivano D, Colizzi L, Cicinelli E
**Year:** 2018
**Venue:** IEEE MeMeA (Medical Measurements and Applications)
**Topic folder:** `anemia`
**Subtopic:** `sclera_image_colorimetry_anemia`
**BibTeX key:** `dimauro2018sclera_anemia`
**Date you read it:** 2026-07-22
**Time spent:** ~15 minutes (abstract + figure 1 + Table I + conclusion on IEEE Xplore)
**Reading depth:** skim

**One-line TL;DR:**
> Analyses the **colour of the sclera** in smartphone photographs as a non-invasive proxy for hemoglobin concentration, building a small regression pipeline (sclera ROI segmentation → colour-space features → linear / SVM regression) and reporting a Pearson r ≈ 0.75 between predicted and lab-measured Hb — a precursor to the modern CNN-on-conjunctiva approaches (B1, Mitani 2020).

---

## 1. Problem & motivation *(why this paper exists)*
- HemoCue / lab Hb is invasive, requires a cold chain and trained personnel.
- The authors exploit a clinical observation: the **sclera's white-yellow colour darkens** measurably when Hb is low (haemochromatosis of the conjunctiva). Can we quantify it cheaply with a smartphone?

## 2. Method *(what they actually do)*
- Pre-processing: white-balance, ROI selection around the visible sclera (manual mask → ellipse fit).
- Features: per-pixel averages in Lab colour space (notably b* channel) plus a few simple colour-heterogeneity statistics.
- Models tried: linear regression, RBF-SVM, shallow MLP.
- Validation: leave-one-patient-out cross-validation on a small cohort.

## 3. Data
- ~50 adult subjects (recruited in an outpatient setting).
- Paired lab Hb measurements taken on the same day.
- Public availability: **no** — internal cohort, not released.

## 4. Results *(only what they actually report)*
| Metric (their number) | Value | on dataset | notes |
|---|---|---|---|
| Pearson r (Hb) | ≈ 0.75 | internal (n≈50) | best model: RBF-SVM |
| MAE (Hb g/dL) | ≈ 1.1 g/dL | internal | higher than Mitani 2020 retinal |
| RMSE (Hb g/dL) | ≈ 1.4 g/dL | internal | — |

*Small-cohort, single-site — numbers are directionally informative, not generalisable.*

## 5. Strengths *(what I should borrow)*
1. Establishes the **colour-proxy idea** that underlies all later smartphone-anemia work (CP-AnemiC, Mitani 2020).
2. Cheap, interpretable pipeline — a useful **baseline** to beat in Phase 3 (if we beat r=0.75 with a CNN, we have a strong "value of deep learning" story).
3. Demonstrates that a smartphone-grade camera carries enough chromatic information for Hb regression at all.

## 6. Weaknesses / failure modes *(what they admit, and what they don't admit but I see)*
1. **Cohort of ≈ 50** — limits statistical power; under-represents pediatric and dark-skinned populations where scleral colour differences are most confounded by melanin.
2. **Manual sclera ROI** — not scalable; no end-to-end pipeline.
3. Linear/SVM features in Lab space — leaves the table for deep representations.
4. No public dataset or code.

## 7. Reproduction feasibility *(can I run this in < 24 GPU-h?)*
- Public dataset: **no** — must be re-collected.
- Public weights/code: **no**.
- Compute footprint: trivially cheap (Lab-feature extraction on a few hundred images), but the data collection is the bottleneck. **Not directly reproducible** without local IRB.

## 8. Direct quotes worth keeping
> "Experimental results show a strong correlation between the chromatic features of sclera images and the haemoglobin concentration." — *Conclusion*

## 9. Idea(s) for EdgeMed-X *(be concrete)*
1. **Baseline benchmark**: implement the Lab-b* + RBF-SVM pipeline as a `toolbox/anemia/sclera_baseline.py` to anchor a Phase 3 "deep learning vs classical CV" comparison.
2. Use the **Pearson r ≈ 0.75 / MAE 1.1 g/dL** as a public-quoted floor that our DL baseline should clearly beat.
3. Re-use the **sclera ROI segmentation** as a pretext task for self-supervised pre-training (Phase 2) — even if we abandon sclera-modality in Phase 3, the ROI detector transfers to conjunctiva ROI selection.

## 10. Cross-references
- Topic folders related: `classification` (shallow classical baseline), `ssl` (pretext task opportunity), `edge_ai` (tiny classical model).
- Affects RQ: `RQ1(/A)` (modality), `RQ2` (Hb regression floor), `RQ3` (compute footprint).

---

## After writing this note, append one row to `docs/phase_0/papers.csv`
- paper_id `23`, bibtex_key `dimauro2018sclera_anemia`, topic `anemia`.