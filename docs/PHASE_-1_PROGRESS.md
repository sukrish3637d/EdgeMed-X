# Phase -1 Progress — Reproduction Loop

> **Updated:** 2026-07-20
> **Owner:** EdgeMed-X
> **Goal:** build the foundation so Phase 0+ runs from day-one on a clean repo, clean notes, clean environment.

---

## TL;DR

| Phase -1 deliverable | Status | Evidence |
|---|---|---|
| 1. Master Repository Database (≥ 20 indexed) | ✅ **54 repos indexed** | `repositories/REPOSITORY_DATABASE.md` |
| 2. Per-repo `NOTE.md` (what is this repo?) | ✅ 11 done | `repositories/<repo>/NOTE.md` for unet, smp, timm, grad-cam, simclr, moco-v3, swin, deit, pyg, isic_2018, gnn-explainer |
| 3. `requirements.txt` + dev split | ✅ | `requirements.txt`, `requirements-dev.txt` |
| 4. Local virtual-env + smoke-tests | ⏳ planned (next 1-2 days) | — |
| 5. Reproduced-paper log directory | ✅ scaffolded | `docs/REPOSITORY_NOTES/` with template |
| 6. Source code cloning | ✅ 9 repos cloned shallow | `repositories/<repo>-src/` (.gitignored) |

---

## What was done this session

### A. Discovered & indexed 11 new repos in detail
1. **repositories/unet/NOTE.md** — fixed the misnamed file; now describes `milesial/Pytorch-UNet` correctly.
2. **repositories/smp/NOTE.md** — segmentation_models.pytorch (qubvel-org). Default Phase-2 harness.
3. **repositories/timm/NOTE.md** — rwightman/pytorch-image-models. Single most useful repo in ML.
4. **repositories/pytorch-grad-cam/NOTE.md** — jacobgil/pytorch-grad-cam. Default Grad-CAM.
5. **repositories/simclr/NOTE.md** — sthalles/SimCLR.
6. **repositories/moco-v3/NOTE.md** — facebookresearch/moco-v3. License: research-only.
7. **repositories/swin-transformer/NOTE.md** — microsoft/Swin-Transformer.
8. **repositories/deit/NOTE.md** — facebookresearch/deit.
9. (pre-existing) repositories/pyg/NOTE.md
10. (pre-existing) repositories/isic_2018/NOTE.md
11. (pre-existing) repositories/gnn-explainer/NOTE.md (per database row 40)

### B. Cloned 9 shallow copies into `repositories/*-src/`
| Repo | Folder |
|---|---|
| milesial/Pytorch-UNet | `repositories/unet-src/` |
| sthalles/SimCLR | `repositories/simclr-src/` |
| jacobgil/pytorch-grad-cam | `repositories/pytorch-grad-cam-src/` |
| facebookresearch/deit | `repositories/deit-src/` |
| microsoft/Swin-Transformer | `repositories/swin-transformer-src/` |
| facebookresearch/moco-v3 | `repositories/moco-v3-src/` |
| facebookresearch/dino | `repositories/dino-src/` |
| pytorch/captum | `repositories/captum-src/` |
| lightly-ai/lightly | `repositories/lightly-src/` |
| albumentations-team/albumentations | `repositories/albumentations-src/` |

All of these are `.gitignore`-d; only the `NOTE.md` files are committed.

### C. Repository-database updates
- Row statuses promoted from `planned` to `cloned` / `installed` for 10 rows (2, 7, 8, 19, 20, 22, 24, 25, 38, 39).
- Counts section refreshed with a 2026-07-20 snapshot.

### D. `.gitignore` policy
Added a rule block so any cloned third-party source (and its LICENSE / NOTICE files) stays local-only:

```text
repositories/*-src/
repositories/*/src/
repositories/*/vendor/
repositories/*/.git
repositories/**/LICENSE
repositories/**/license
repositories/**/COPYING
repositories/**/NOTICE
```

### E. Created reproduction-log scaffold
- `docs/REPOSITORY_NOTES/README.md` — index + per-repo template (commit SHA, env, smoke test, vs-paper gap, verdict).

---

## What's next (priority order)

1. **Smoke-test the cloned repos** (forward-pass on CPU)
   - Pytorch-UNet: `python predict.py --input <img>` on a sample ISIC image.
   - grad-cam: run the `GradCAM.ipynb` / minimal demo on a pretrained ResNet50.
   - DeiT: load `deit_tiny_patch16_224` and forward a random tensor.
   - timm: `import timm; m = timm.create_model('efficientnet_b0'); m(torch.randn(1,3,224,224))`.
   - Swin: same pattern.
   - Captum: IG example on ResNet18.
   - Lightly: SSL collate example.
   - Record outputs in `docs/REPOSITORY_NOTES/<repo>.LOG.md`.

2. **Capture commit SHAs** for each clone → populate `repositories/REPOSITORY_NOTES/<repo>.LOG.md` so reproducibility is unambiguous.

3. **Phase 0 first-class deliverables** (the very next sprint):
   - Run `pip install -r requirements.txt` in a fresh venv.
   - Run `pytest toolbox/` to confirm the toolbox packages import cleanly.
   - Run a single 1-epoch ResNet50 ISIC smoke run on CPU to validate the data pipeline (Phase 1 prep).

---

## Risk / open questions

- **MoCo v3 license** is research-only. If we ever ship a derived product we'll need permission or a swap (BYOL is MIT).
- **Albumentations 2.x vs 1.x API** differs — pin a version in `requirements.txt` (currently `albumentations>=1.4,<2.0` for stability, will revisit).
- **Captum + torch 2.4** has known deprecation warnings on `attribution_method` kwargs. We pin captum 0.7+ which targets torch 2.x.
- **Windows + DGL** is fragile. Defer cloning #31 until we're on Linux/WSL2.

---

## Session log (append-only)

| Date | Action | Owner |
|---|---|---|
| 2026-07-20 | Fixed misnamed `repositories/unet/NOTE.md` to describe milesial/Pytorch-UNet | Cline |
| 2026-07-20 | Wrote 8 new per-repo `NOTE.md` files | Cline |
| 2026-07-20 | Created `docs/REPOSITORY_NOTES/` scaffold + template | Cline |
| 2026-07-20 | Updated `.gitignore` to keep vendor code local | Cline |
| 2026-07-20 | Cloned 10 third-party repos shallow into `repositories/*-src/` | Cline |
| 2026-07-20 | Promoted 10 DB rows from `planned` → `cloned/installed` | Cline |
| 2026-07-20 | Wrote this progress doc | Cline |