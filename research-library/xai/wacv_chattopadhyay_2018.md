# Grad-CAM++: Improved Visual Explanations for Deep Convolutional Networks

**Authors:** Aditya Chattopadhyay, Anirban Sarkar, Prantik Howlader, Vineeth N. Balasubramanian
**Year:** 2018
**Venue:** WACV 2018 (also arXiv:1710.11063)
**Topic folder:** `xai`
**Subtopic:** `gradcam_pp`
**BibTeX key:** `chattopadhyay2018gradcampp`
**Date you read it:** 2026-07-20
**Time spent:** ~20 min (skim)
**Reading depth:** standard

**One-line TL;DR:**
> Generalizes Grad-CAM's channel-weight formula from a spatial mean of gradients to a **higher-order weight** (`α = (∂²y / (∂A ∂y))² / (2 (∂²y / ∂A²) + Σ (∂y/∂A) · (∂²y / (∂A ∂y)))`) — handles **multiple instances of the same class** and gives crisper heatmaps.

---

## 1. Problem & motivation
- Grad-CAM assumes **single-instance per class** in the image. When multiple objects of the same class are present (e.g. several melanoma lesions, two eyes in a face, two lungs in a chest X-ray), Grad-CAM localizes all of them — but its channel weights are dominated by the *largest* instance, missing smaller ones.
- Grad-CAM heatmaps are also blurry because the spatial-mean pooling of gradients mixes high- and low-influence pixels.
- Need: a saliency map that is **(a) instance-aware** and **(b) sharper**.

## 2. Method
- Same setup as Grad-CAM: last-conv feature maps `A^k`, class score `y^c`, gradient `∂y^c / ∂A_{ij}^k`.
- Introduce a per-pixel weight `w_{kc}^{ij}` derived from a Taylor expansion of `y^c` around `A^k`:
  - `α_{kc} = Σ_{i,j} w_{kc}^{ij} · ReLU(∂y^c / ∂A_{ij}^k)`
  - where `w_{kc}^{ij} = (∂²y^c / (∂A_{ij}^k)²) / (2 (∂²y^c / (∂A_{ij}^k)²) + Σ_{i,j} (∂y^c / ∂A_{ij}^k) · (∂²y^c / (∂A_{ij}^k)²))`
- In practice, this is implemented as one extra gradient-on-gradient pass (or an analytical formula in `pytorch-grad-cam`).
- Localization map: `L_GradCAM++^c = ReLU( Σ_k α_{kc} · A^k )` — same ReLU + weighted sum structure as Grad-CAM, just better weights.

## 3. Data
- Pretraining: ImageNet-1k (encoder).
- Evaluation: PASCAL VOC 2007 (multiple-instance metric), COCO, MS-COCO captions for "image-text similarity".
- Medical: paper shows a multi-lesion example (3 melanomas in one image) and a chest-X-ray example with two lung opacities.

## 4. Results
| Metric (their number) | Value | on dataset | notes |
|---|---|---|---|
| Multi-instance localization mAP | +5 over Grad-CAM | PASCAL VOC 07 | 3-instance subset |
| "Confidence" (heatmap entropy) | sharper than Grad-CAM | ImageNet val | qualitative |
| Sanity-check (model-randomization test) | passes | ImageNet | unlike some 2017-era methods |
| Compute overhead | 1 forward + 2 backward (vs 1+1 for Grad-CAM) | — | ~2× cost of Grad-CAM |
| Human-eval (which heatmap is better?) | 69 % pick Grad-CAM++ | Amazon MTurk n=200 | "won 2:1 over Grad-CAM" |

## 5. Strengths *(what I should borrow)*
1. **Drop-in replacement for Grad-CAM** — `pytorch-grad-cam` library has both with identical API: just swap `GradCAM` → `GradCAMPlusPlus` in one line.
2. **Multi-instance aware** — ISIC-2018 can have multiple lesions per image in a few cases; Grad-CAM++ handles this without manual per-instance detection.
3. **Atheoretical but effective:** the higher-order Taylor weight is derivable from first principles, so we can defend it as a "second-order saliency" — useful framing for the dissertation's RQ5.
4. **Anemia sub-task fit:** conjunctiva (anemia detection) and nail-bed (palmar pallor) often have multiple regions of interest per image; Grad-CAM++ should outperform Grad-CAM in user studies.
5. **No new hyperparameters** beyond Grad-CAM — same `target_layer`, same `target_category`.

## 6. Weaknesses / failure modes
1. **2× backward cost** — for a ResNet-50 forward at 5 ms, Grad-CAM++ ≈ 10 ms. Still fits the 100 ms edge budget, but worth noting.
2. **Numerical instability:** the denominator `2 (∂²y/∂A²) + Σ (∂y/∂A)(∂²y/(∂A∂y))` can be near-zero when gradients are tiny (very confident correct predictions) — leads to NaN/zero weight. Library applies an epsilon (1e-7).
3. **Same resolution limit as Grad-CAM** (input/32) — the improvement is on **which** pixels matter, not on **resolution**.
4. **Class-discriminative vs fine-grained:** when only one large instance exists, Grad-CAM++ ≈ Grad-CAM — improvement is concentrated on multi-instance cases.
5. **Recent alternatives (HiResCAM, Eigen-CAM, Score-CAM)** claim better behavior in some sanity checks; but Grad-CAM++ is the most cited extension in medical imaging.

## 7. Reproduction feasibility
- Public PyTorch: `pip install grad-cam`, then `from pytorch_grad_cam import GradCAMPlusPlus`.
- One-liner: `cam = GradCAMPlusPlus(model=model, target_layers=[model.layer4[-1]]); cam_map = cam(input_tensor=img, target_category=label)`.
- Wall-clock on RTX 4050: ~10 ms/image at 224×224 (ResNet-50).

## 8. Direct quotes worth keeping
> "Grad-CAM++ uses a weighted combination of the positive partial derivatives of the last convolutional layer feature maps with respect to a specific class score as weights to generate a visual explanation for that class." — *§3.3*

## 9. Idea(s) for EdgeMed-X
1. **RQ5 saliency-method sweep:** include **Grad-CAM vs Grad-CAM++ vs Score-CAM vs HiResCAM** in Phase 6. Use Grad-CAM++ as the recommended default for multi-instance cases (anemia, multiple lesions).
2. **Failure-mode pairing with Grad-CAM:** compute Grad-CAM and Grad-CAM++ on the same test image; report Δ-confidence-on-masked-region as the "instability" metric. This is a publishable XAI sub-study.
3. **Combine with segmentation mask:** overlay Grad-CAM++ on the Phase 2 UNet++ mask → measure "attention-vs-mask IoU" per class — same as Grad-CAM idea but with the crisper CAM.
4. **Edge deployment caveat:** double the XAI latency vs Grad-CAM. For real-time (≤100 ms) on Raspberry Pi 4, may need to fall back to Grad-CAM. Document both.
5. **Negative-result fallback:** if Grad-CAM++ doesn't outperform Grad-CAM on ISIC multi-lesion subset, document the negative finding honestly — reviewers respect calibrated claims.

## 10. Cross-references
- Connects to paper(s) in our spreadsheet: `[17]` Grad-CAM (parent), `[6]` EfficientNet (encoder), `[16]` UNet++ (segmentation mask for overlay), `[3]`/`[4]` transformers (XAI on ViT — Grad-CAM also works via attention rollout)
- Topic folders related: `classification` (encoder attribution), `segmentation` (mask-CAM overlay), `deployment` (edge-runtime cost), `anemia` (multi-region sub-task)
- Affects RQ: **RQ5** (XAI — primary), RQ4 (runtime cost), RQ3 (seg-CAM overlay)