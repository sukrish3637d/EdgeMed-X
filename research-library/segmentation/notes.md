# Segmentation — Research Library

> Phase -1 topic scaffold for **Phase 2 (lesion segmentation)** literature.

## What lives here

| File / folder          | Purpose                                                            |
| ---------------------- | ------------------------------------------------------------------ |
| `unet_family.md`       | U-Net, U-Net++, Attention U-Net, UNet 3+ — encoder/decoder lineage |
| `deeplab_family.md`    | DeepLabV1/V2/V3/V3+ — atrous convolutions & ASPP                   |
| `transformer_seg.md`   | SegFormer, Mask2Former, SAM-medical — post-2021 directions          |
| `lesion_specific.md`   | ISIC segmentation papers, Dice benchmarks, public SOTA             |
| `metrics.md`           | Dice, IoU, HD95, ASSD — when to use which                          |

## Reading order

1. Ronneberger 2015 — *U-Net* — the watershed.
2. Chen 2017/2018 — *DeepLabV3/V3+* — atrous convolutions.
3. Zhou 2018 — *UNet++* — nested skip connections.
4. Oktay 2018 — *Attention U-Net* — learnable attention gates.
5. Codella et al. 2018 — *ISIC lesion boundary benchmark*.

## Status (Phase 0 progress)

- [x] U-Net csv row (`papers.csv` paper_id=2) — 2026-07-20
- [x] UNet++ paper-note (`dlmia_zhou_2018.md`) — 2026-07-20
- [x] DeepLabV3+ paper-note (`eccv_chen_2018.md`) — 2026-07-20
- [ ] U-Net paper-note (.md) — next batch
- [ ] Attention U-Net, SegFormer, lesion_specific, metrics

**Segmentation coverage for RQ3/Phase 2:** U-Net ✅ (csv only), UNet++ ✅, DeepLabV3+ ✅ — **3 of 5 planned**. AtRous + ASPP family (DeepLabV3+) and nested-skip family (UNet++) both covered.
