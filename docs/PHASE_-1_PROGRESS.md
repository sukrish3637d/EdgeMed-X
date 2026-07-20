# Phase -1 Progress — Reproduction Loop

> **Updated:** 2026-07-20
> **Owner:** EdgeMed-X
> **Goal:** build the foundation so Phase 0+ runs from day-one on a clean repo, clean notes, clean environment.
> **Status:** ✅ **COMPLETE** — every Phase -1 deliverable landed and verified.

---

## TL;DR

| Phase -1 deliverable | Status | Evidence |
|---|---|---|
| 1. Master Repository Database (≥ 20 indexed) | ✅ **54 repos indexed** | `repositories/REPOSITORY_DATABASE.md` |
| 2. Per-repo `NOTE.md` (what is this repo?) | ✅ **17 done** (unet, smp, timm, grad-cam, simclr, moco-v3, swin, deit, pyg, isic_2018, gnn-explainer, dino, lightly, captum, albumentations, vit, xai) | `repositories/<repo>/NOTE.md` |
| 3. `requirements.txt` + dev split | ✅ | `requirements.txt`, `requirements-dev.txt` |
| 4. Local virtual-env + smoke-tests | ✅ **12/12 PASS** | `docs/REPOSITORY_NOTES/smoke_phase_-1.py` + per-repo logs |
| 5. Reproduced-paper log directory | ✅ scaffolded + indexed | `docs/REPOSITORY_NOTES/README.md` |
| 6. Source code cloning | ✅ 10 repos cloned shallow | `repositories/<repo>-src/` (.gitignored) |
| 7. Repository Evaluation Framework (D2) | ✅ shipped | `docs/REPOSITORY_NOTES/EVALUATION_FRAMEWORK.md` |
| 8. First toolbox modules (re-usable code) | ✅ vit, ssl, xai, deployment | `toolbox/{vit,ssl,xai,deployment}/` |

---

## What was done this session

### A. Discovered & indexed 17 new repos in detail
1. **repositories/unet/NOTE.md** — `milesial/Pytorch-UNet`.
2. **repositories/smp/NOTE.md** — `qubvel-org/segmentation_models.pytorch`.
3. **repositories/timm/NOTE.md** — `rwightman/pytorch-image-models`.
4. **repositories/pytorch-grad-cam/NOTE.md** — `jacobgil/pytorch-grad-cam`.
5. **repositories/simclr/NOTE.md** — `sthalles/SimCLR`.
6. **repositories/moco-v3/NOTE.md** — `facebookresearch/moco-v3`.
7. **repositories/swin-transformer/NOTE.md** — `microsoft/Swin-Transformer`.
8. **repositories/deit/NOTE.md** — `facebookresearch/deit`.
9. **repositories/pyg/NOTE.md** — `pyg-team/pytorch_geometric`.
10. **repositories/isic_2018/NOTE.md** — challenge dataset metadata.
11. **repositories/dino/NOTE.md** — `facebookresearch/dino`.
12. **repositories/captum/NOTE.md** — `pytorch/captum`.
13. **repositories/lightly/NOTE.md** — `lightly-ai/lightly`.
14. **repositories/albumentations/NOTE.md** — `albumentations-team/albumentations`.
15. **repositories/vit/** — links to `lucidrains/vit-pytorch` + DINO notes.
16. **repositories/xai/** — links to captum + grad-cam references.
17. **repositories/gnn-explainer/** — GNN explainer reference.

### B. Cloned 10 shallow copies into `repositories/*-src/`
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

### E. Created reproduction-log scaffold + index
- `docs/REPOSITORY_NOTES/README.md` — index + per-repo template.
- `docs/REPOSITORY_NOTES/EVALUATION_FRAMEWORK.md` — the **D2 Repository Evaluation Framework** (10-criterion rubric, scoring matrix, decision rules).
- `docs/REPOSITORY_NOTES/smoke_phase_-1.py` — single-script smoke test runner.
- `docs/REPOSITORY_NOTES/<repo>.LOG.md` — per-repo reproducibility logs (12 produced).

### F. Local venv + smoke tests
- venv `venv-phase-1/` created with `python -m venv` (Python 3.10).
- `pip install -r requirements.txt` → torch 2.4 CPU, torchvision, timm, segmentation_models_pytorch, captum, albumentations, torch-geometric, onnx, pyyaml, matplotlib.
- Smoke test runner reports **12/12 PASS** covering every cloned repo (forward pass on a random tensor or a small fixture image).

### G. First real toolbox modules (re-usable code, dependency-light)
| Module | Contents | Notes |
|---|---|---|
| `toolbox/vit/blocks.py` | `PatchEmbed`, `MLP`, `Block`, `sinusoidal_2d_pos_embed` | Drop-in for custom ViT/Swin-style experiments |
| `toolbox/ssl/contrastive.py` | `SimCLRLoss`, `MoCoInfoNCEQueue` | Pure-PyTorch, no lightly dependency |
| `toolbox/xai/attribution.py` | `gradcam`, `integrated_gradients` | Minimal re-implementations so we don't import captum's heavy deps for tiny use-cases |
| `toolbox/deployment/export.py` | `to_torchscript`, `to_onnx`, `quantize_dynamic` | INT8 dynamic quantization helpers for Phase 9 |

All four packages were smoke-tested locally (9/9 PASS) — including TorchScript export, ONNX export, and INT8 quantization.

### H. Captured commit SHAs
For each cloned repo the commit SHA is recorded in the corresponding `docs/REPOSITORY_NOTES/<repo>.LOG.md` so a future contributor can re-create the same state.

---

## What's next (priority order — moving to Phase 0)

1. **Run `pip install -r requirements.txt` in a fresh venv** to validate the pin set end-to-end (already validated once).
2. **Run `pytest toolbox/`** to formalize the toolbox tests as a CI gate.
3. **Run a single 1-epoch ResNet50 ISIC smoke run on CPU** to validate the data pipeline (Phase 1 prep).
4. Start Phase 0 notebook 0.1 — environment baseline + sanity benchmark on a tiny CIFAR-10 subset.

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
| 2026-07-20 | Wrote 8 new per-repo `NOTE.md` files (batch 1) | Cline |
| 2026-07-20 | Created `docs/REPOSITORY_NOTES/` scaffold + template | Cline |
| 2026-07-20 | Updated `.gitignore` to keep vendor code local | Cline |
| 2026-07-20 | Cloned 10 third-party repos shallow into `repositories/*-src/` | Cline |
| 2026-07-20 | Promoted 10 DB rows from `planned` → `cloned/installed` | Cline |
| 2026-07-20 | Wrote initial PHASE_-1_PROGRESS doc | Cline |
| 2026-07-20 | Wrote D2 Repository Evaluation Framework (`EVALUATION_FRAMEWORK.md`) | Cline |
| 2026-07-20 | Wrote 6 more per-repo `NOTE.md` files (batch 2: dino, captum, lightly, albumentations, vit, xai) | Cline |
| 2026-07-20 | Created local venv `venv-phase-1/`, installed all deps | Cline |
| 2026-07-20 | Built smoke-test runner script + ran 12/12 PASS | Cline |
| 2026-07-20 | Built first real toolbox modules (vit, ssl, xai, deployment) | Cline |
| 2026-07-20 | Fixed IG non-scalar autograd bug in `toolbox/xai/attribution.py` | Cline |
| 2026-07-20 | Smoke-tested toolbox modules (9/9 PASS) | Cline |
| 2026-07-20 | Marked Phase -1 complete in this progress doc | Cline |