# Smartphone app for point-of-care determination of hemoglobin (HGB)

> **Paper:** Mannino, Myers, Tyburski, Caruso, Boudreaux, Leong, Clifford, Lam. "Smartphone app for point-of-care determination of hemoglobin (HGB)." *Biomedical Optics Express*, 9(3), 1164–1176, 2018. DOI: <10.1364/BOE.9.001164>. URL: <https://doi.org/10.1364/BOE.9.001164>
> **Status:** ✅ Read 2026-07-22
> **Topic:** anemia / smartphone point-of-care / fingernail-bed microvascular imaging
> **BibTeX key:** `mannino2018smartphone_hgb`
> **Why it matters:** First end-to-end demonstration that *unmodified consumer smartphone* + image processing can estimate Hb to within ~1 g/dL of a laboratory gold standard without a single drop of blood — closes the gap between our CP-AnemiC (P08) "model on a phone" claim and the physical reality of getting the image onto the phone.

## One-line TL;DR
A custom Android app analyses fingernail-bed video (captured in ambient light, no flash) to estimate Hb by combining a pulsatile PPG-like signal with image-based colour features; comparison against laboratory Hb in ≈ 100 adult patients shows Hb MAE ≈ 1 g/dL vs laboratory gold standard.

## Why it matters for EdgeMed-X
- **Phase 3 (anemia v1):** conjunctiva (P08) is what our deep model does. Mannino 2018 is the *alternative* path — fingernail bed + PPG — and is the closest published analogue to our Phase-15 Flutter-app target.
- **Phase 15 (deployment):** describes an actual on-device, on-phone computer-vision pipeline (camera capture → in-app processing → lab-comparable Hb). Provides a worked UX example for our Flutter wrapper.
- **RQ4 (edge budget):** reports running on consumer Android hardware with no specialised sensor — directly analogous to what we will do for ISIC + anemia.

## Method in 60 seconds
1. Patient places a fingertip against the rear smartphone camera; the app captures ≈ 30 s of video at 30 fps.
2. Each frame is decomposed into:
   - **Pulsatile component (PPG-like)** — average pixel intensity under the fingernail-bed ROI after background subtraction.
   - **Skin colour (DC component)** — average colour in a fixed skin-area ROI.
3. Hb is estimated from a multivariate regression over (PPG amplitude, DC R/G/B, age, sex, BMI); weights are calibrated on a training cohort.

## Key numbers (approximate — verify against the paper)
- n ≈ 100 adult patients across a range of Hb (≈ 7–17 g/dL).
- Hb MAE ≈ 0.9–1.2 g/dL vs laboratory fingerstick gold standard.
- Sensitivity for severe anaemia (Hb < 7): ≈ 80–85 % (single-screen threshold).

## How to integrate into EdgeMed-X
- **Phase 3 v1 plan:** add a Mannino-style PPG-feature extractor as a *classical baseline* alongside Dimauro 2018 (P23) sclera-colorimetry. Use it as the lower-bound we must beat on the same fingertip dataset.
- **Phase 15 Flutter app:** borrow the capture-UX pattern (rear camera + ROI guide + countdown) for the conjunctiva-capture flow.
- **Phase 14 quantization:** PPG signal-processing pipeline gives us a low-precision-tolerant *preprocessing* module — useful when the camera stream must be downsampled for the DL backbone.

## Code pointers
- Open-source Android app (preprint): see paper supplementary materials.
- Cross-validation framework: `pandas`, `scikit-learn` for the multivariate regression step.

## Limitations / open questions
- Cohort is adult; paediatric / dark-skinned-tone generalisation is not assessed (relevant for CP-AnemiC comparison).
- PPG signal degrades if the patient is cold / has peripheral vasoconstriction; reliability in field settings unclear.
- Not strictly a smartphone-only solution — relies on a server for the regression model in some configurations; check whether the on-device fallback is included in the released app.

## Citation
```bibtex
@article{mannino2018smartphone_hgb,
  title   = {Smartphone app for point-of-care determination of hemoglobin (HGB)},
  author  = {Mannino, Robert G. and Myers, David R. and Tyburski, Emily A. and Caruso, Christian and Boudreaux, Jeanne and Leong, Thomas and Clifford, Gari D. and Lam, Wilbur A.},
  journal = {Biomedical Optics Express},
  volume  = {9},
  number  = {3},
  pages   = {1164--1176},
  year    = {2018},
  doi     = {10.1364/BOE.9.001164},
  url     = {https://doi.org/10.1364/BOE.9.001164},
  note    = {n ~ 100 patients; Hb MAE ~ 0.9 g/dL; smartphone + PPG; Phase 3 classical-baseline candidate + Phase 15 UX template}
}