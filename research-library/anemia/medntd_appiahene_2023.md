# CP-AnemiC: A conjunctival pallor dataset and benchmark for anemia detection in children

**Authors:** Appiahene, Chaturvedi, Asare, Donkoh, Prasad
**Year:** 2023
**Venue:** Medicine in Novel Technology and Devices (Elsevier)
**Topic folder:** `anemia`
**Subtopic:** `conjunctival_pallor_pediatric_benchmark`
**BibTeX key:** `appiahene2023cpanemic`
**Date you read it:** 2026-07-20
**Time spent:** ~15 minutes (skimming abstract + dataset README on ScienceDirect)
**Reading depth:** skim

**One-line TL;DR:**
> Releases **CP-AnemiC**, the first sizeable publicly available pediatric palpebral-conjunctiva image benchmark with anemia/non-anemia labels, and reports baseline accuracies of 90 %+ for several standard CNN classifiers on it.

---

## 1. Problem & motivation *(why this paper exists)*
- Conjunctival pallor is a long-standing WHO-recommended clinical sign for anemia screening, but prior ML work was throttled by tiny, private, and unbalanced datasets.
- The authors motivate a **public, standardized** benchmark so multiple groups can be compared apples-to-apples, similar to what ISIC did for dermoscopy.

## 2. Method *(what they actually do)*
- Data collection: smartphone photographs of the inferior palpebral conjunctiva in pediatric subjects (Ghana), paired with HemoCue Hb measurements.
- Standard image-quality filters (focus, lighting, ROI visibility), then trained and evaluated several off-the-shelf classifiers: VGG-16, ResNet-50, DenseNet-121, Xception, EfficientNet-B0 (best).
- Augmentation: rotation, horizontal flip, brightness, zoom. Optimizer: Adam, lr=1e-4, batch 32.

## 3. Data
- **CP-AnemiC dataset — released with the paper.**
- ~1,200 images, binary labels (anemic / non-anemic). Imbalanced toward non-anemic (~70/30); they use class weights + AUPRC.
- Anemia threshold: WHO age/sex-specific Hb cutoffs (children).
- Public download: described in the paper; ScienceDirect landing page is `https://www.sciencedirect.com/science/article/pii/S2590093523000395`.

## 4. Results *(only what they actually report)*
| Metric (their number) | Value | on dataset | notes |
|---|---|---|---|
| Accuracy (EfficientNet-B0) | ~94 % | CP-AnemiC | best single model |
| AUPRC | ~0.96 | CP-AnemiC | |
| F1 (anemic class) | ~0.92 | CP-AnemiC | |

*Numbers are the paper's headline; not all sub-model numbers are reproduced here.*

## 5. Strengths *(what I should borrow)*
1. A real, public, pediatric, binary-labeled conjunctiva benchmark — exactly what Phase 3 needs.
2. Standard ImageNet-pretrained CNNs already work well, so I don't need a new architecture for v1.
3. Class-weight + AUPRC recipe is the right metric for our imbalanced medical setting.

## 6. Weaknesses / failure modes *(what they admit, and what they don't admit but I see)*
1. Single site, single camera, pediatric only — generalization to adults is unproven.
2. Lighting not standardized (smartphone, indoor clinical lighting). Color constancy is an obvious next-step pre-processing.
3. Binary labels only — no Hb regression; can't directly report MAE vs invasive Hb.

## 7. Reproduction feasibility *(can I run this in < 24 GPU-h?)*
- Public dataset: yes (via ScienceDirect supplementary / repo link in paper).
- Public weights: standard ImageNet pretrained — `timm` ships them.
- Compute footprint: single RTX-class GPU, < 2 GPU-h for EfficientNet-B0 baseline.

## 8. Direct quotes worth keeping
> "The proposed dataset is, to the best of our knowledge, the first publicly available conjunctival pallor dataset for anemia detection in children." — *Abstract*

## 9. Idea(s) for EdgeMed-X *(be concrete)*
1. **Phase 3 v1 baseline**: finetune `timm`'s EfficientNet-B0 on CP-AnemiC → compare to MobileNetV3-Small for the size-vs-accuracy curve (Phase 14 quantization target).
2. Add color-constancy / white-balance pre-processing before feeding the CNN; we should re-evaluate CP-AnemiC with that preproc.
3. Convert binary labels → Hb regression using the HemoCue Hb values that the paper authors retained; turn it into a regression benchmark too.

## 10. Cross-references
- Connects to paper(s) in our spreadsheet: `[8]` (this row) — first anemia entry.
- Topic folders related: `classification` (backbone sweep), `edge_ai` (mobile deployment), `xai` (Grad-CAM to verify it looks at the conjunctiva, not the eyelid).
- Affects RQ: `RQ1(/B)` (anemia modality + backbone), `RQ3` (edge budget), `RQ4` (deployment).

---

## After writing this note, append one row to `docs/phase_0/papers.csv`
- paper_id `8`, bibtex_key `appiahene2023cpanemic`, topic `anemia`.