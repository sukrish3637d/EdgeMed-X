# Masked Autoencoders Are Scalable Vision Learners (MAE)

**Authors:** Kaiming He, Xinlei Chen, Saining Xie, Yanghao Li, Piotr Dollár, Ross Girshick
**Year:** 2021 (arXiv) / 2022 (CVPR)
**Venue:** CVPR 2022 (also arXiv:2111.06377)
**Topic folder:** `ssl`
**Subtopic:** `masked_autoencoder_mae`
**BibTeX key:** `he2022mae`
**Date you read it:** 2026-07-20
**Time spent:** ~30 min (skim)
**Reading depth:** standard

**One-line TL;DR:**
> Randomly mask **75 % of image patches**, then train a ViT to reconstruct the missing pixels from the visible 25 % — an asymmetric encoder-decoder (encoder sees only 25 %, decoder is tiny); scales beautifully to ViT-Large and is the strongest ViT pretraining recipe for transfer.

---

## 1. Problem & motivation
- Contrastive methods require careful design (negatives, augmentation, projection heads).
- BERT-style masked language modeling has been wildly successful in NLP. Does it transfer to vision?
- Visual signal is **dense and redundant** (unlike text), so naive BERT-style token masking is too easy — must mask *very aggressively*.

## 2. Method
- Divide image into non-overlapping patches (e.g. 16×16). Linear-project each patch + add 2D pos-emb.
- **Mask out 75 % of patches randomly** (uniform).
- **Encoder ViT** processes only the *visible* 25 % patches (this is the critical efficiency win — 4× less compute per forward).
- **Lightweight decoder** (≤ 4 transformer blocks) takes encoder output + mask tokens (learnable) at all positions and tries to reconstruct the original RGB pixels at masked positions.
- Loss: MSE (per patch, normalised) on **masked patches only** (don't penalize reconstructions of visible patches).
- After pretraining, **discard decoder**, keep encoder ViT for fine-tune or linear eval.

## 3. Data
- Pretraining: ImageNet-1k (no labels).
- Optional: pretraining on larger unlabelled sets (e.g. ImageNet-22k) yields further gains.
- Evaluation: ImageNet linear probe / fine-tune, plus ADE20k segmentation, COCO detection.

## 4. Results
| Metric (their number) | Value | on dataset | notes |
|---|---|---|---|
| MAE ViT-B, fine-tune 100% | 83.6 % Top-1 | ImageNet | comparable to supervised |
| MAE ViT-L, fine-tune 100% | 85.9 % Top-1 | ImageNet | scales with model size |
| MAE ViT-H (224 res), fine-tune | 86.9 % Top-1 | ImageNet | rivaling BEiT + Swin |
| Mask ratio ablation | 75 % best; < 40 % degrades | ImageNet | confirms high mask is necessary |
| Encoder efficiency | 25 % tokens → 3.5× faster training | ImageNet | vs ViT processing all tokens |
| Transfer to ADE20k (ViT-B) | 50.6 mIoU | ADE20k | +3 over supervised ViT-B |

## 5. Strengths *(what I should borrow)*
1. **Masking ratio is the hyperparameter** — virtually the only knob. No negatives, no momentum encoder, no special augmentation beyond random-resized-crop.
2. **Scales predictably with encoder size and data size.** For our Phase 2/3 this is reassuring — we can choose ViT-Tiny if compute-limited.
3. **Pixel-MSE reconstruction** has zero label requirements → can pretrain on **unlabelled ISIC** images plus arbitrary medical data without curation.
4. **Strong transfer to dense prediction** (seg + det). Useful for Phase 2 segmentation experiments.
5. **Clean PyTorch reference implementation** in Meta's official repo — already cloned as `repositories/mae`.

## 6. Weaknesses / failure modes
1. **ViT-only.** MAE does *not* work well with CNNs in its original form (CNNs don't have patch tokens). For our CNN backbone comparisons (ResNet/EfficientNet/ConvNeXt), MAE is not directly applicable — would need a different recipe (e.g. BEiT-style with VQ-VAE codebook).
2. **Pixel-MSE loss is crude.** Predicts raw RGB values; doesn't enforce semantic structure. BEiT/SimMIM use discrete VQ-VAE tokens to fix this. For our edge deployment, the simplicity is a feature, but a thesis reviewer will flag the reconstruction fidelity as weak.
3. **High mask ratio is wasteful on small images.** At 224×224 with 16×16 patches = 196 patches; masking 75 % = 147 mask tokens. Decoder has to predict 147 RGB patches — feasible but extra compute.
4. **Reconstruction quality is poor visually** (blurry) — the strength is in the **representation**, not the decoder output. Hard to *show* visually.

## 7. Reproduction feasibility
- Official PyTorch code at `facebookresearch/mae` (already in our `repositories/mae/`).
- Wall-clock ViT-S, ImageNet, 800 epochs, 8×A100 ≈ 30 h. ✓ feasible for one pretraining run.
- Wall-clock ViT-Tiny, 400 epochs, 1×A100 ≈ 14 h. ✓ feasible.
- Fine-tune on ISIC ≈ 2 h.
- Critical caveat: **PyTorch ≥ 2.0** required for `torch.func` features in newer MAE versions. Our `requirements.txt` already pins this.

## 8. Direct quotes worth keeping
> "Masking a high proportion of the input image … poses a challenging self-supervisory task that requires holistic understanding beyond low-level image statistics." — *§1*
> "Our MAE encoder operates on a small subset (e.g. 25 %) of the full set of patches … making large encoders tractable in pretraining." — *§3.1*

## 9. Idea(s) for EdgeMed-X
1. **RQ2 SSL family coverage:** include MAE in our SSL sweep specifically with **ViT-Tiny / Swin-T** backbones (the only ones where MAE is natural). The CNN family uses SimCLR/MoCo-v2/BYOL — separate column.
2. **Phase 2 segmentation warm-start:** MAE-pretrained ViT encoder → UperNet decoder on ISIC skin-lesion segmentation. Worth at least one ablation row.
3. **Unlabelled data exploitation:** MAE can pretrain on the ISIC-2018 *training images without using labels*. Combined with the 7-class labels, this is the only SSL method where the *unlabeled-image* leverage is explicit.
4. **Edge-AI angle (RQ4):** MAE pretraining is heavier than SimCLR at the same backbone size — but the *inference* model is the same ViT. So MAE's RQ4 cost is zero at deployment. Makes a clean comparison cell.
5. **Failure mode to flag:** do not run MAE on the anemia sub-phase (Phase 10) — small dataset, ViT-Tiny overfits; use BYOL instead.

## 10. Cross-references
- Connects to paper(s) in our spreadsheet: `[3]` ViT (backbone), `[5]` Swin (multi-scale ViT variant — MAE works on it too), `[7]` SimCLR / `[8]` MoCo-v2 / `[14]` BYOL (alternative SSL families), `[15]` BEiT (discrete-token MIM, alternative to MAE's pixel MSE)
- Topic folders related: `transformers` (required), `classification`, `segmentation` (downstream)
- Affects RQ: **RQ2** (primary), RQ3 (transfer to segmentation), RQ4 (deployment-neutral)