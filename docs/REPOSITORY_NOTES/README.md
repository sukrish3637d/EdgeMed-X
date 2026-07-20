# Repository Notes — Phase -1 Index

Every clone and pip-installed dependency in this repository has a companion
`NOTE.md` (design review) and a `LOG.md` (runtime smoke-test) living under
`docs/REPOSITORY_NOTES/`.

This README is the **canonical index**. Re-run the smoke-test any time with:

```powershell
venv-phase-1\Scripts\python.exe docs\REPOSITORY_NOTES\smoke_phase_-1.py
```

The script rewrites all `*.LOG.md` files in place. The NOTE files are
hand-written and version-controlled.

---

## 1. Smoke-test results

Latest run: see [`smoke_phase-1.py`](smoke_phase-1.py). Each repo gets a
`LOG.md` named after its slug. Status line at the top of every log is
either `PASS` (verified at the chosen level) or `FAIL` (stack trace stored).

| Slug | Upstream | Status | Log |
|------|----------|--------|-----|
| `timm` | RWightman/timm | pip-installed | [timm.LOG.md](timm.LOG.md) |
| `unet` | milesial/Pytorch-UNet | cloned | [unet.LOG.md](unet.LOG.md) |
| `smp` | qubvel-org/segmentation_models.pytorch | pip-installed | [smp.LOG.md](smp.LOG.md) |
| `albumentations` | albumentations-team/albumentations | pip-installed (1.4.x) | [albumentations.LOG.md](albumentations.LOG.md) |
| `simclr` | sthalles/SimCLR | cloned, AST-verified | [simclr.LOG.md](simclr.LOG.md) |
| `pytorch-grad-cam` | jacobgil/pytorch-grad-cam | cloned, AST-verified | [pytorch-grad-cam.LOG.md](pytorch-grad-cam.LOG.md) |
| `captum` | pytorch/captum | cloned, imported + IG forward | [captum.LOG.md](captum.LOG.md) |
| `dino` | facebookresearch/dino | cloned, hubconf imported | [dino.LOG.md](dino.LOG.md) |
| `deit` | facebookresearch/deit | cloned, hubconf imported | [deit.LOG.md](deit.LOG.md) |
| `swin-transformer` | microsoft/Swin-Transformer | cloned, package imported | [swin-transformer.LOG.md](swin-transformer.LOG.md) |
| `moco-v3` | facebookresearch/moco-v3 | cloned, builder imported | [moco-v3.LOG.md](moco-v3.LOG.md) |
| `lightly` | lightly-ai/lightly | cloned, layout verified | [lightly.LOG.md](lightly.LOG.md) |

12 / 12 suites PASS.

---

## 2. Per-repo design notes

Each upstream has a hand-written `NOTE.md` next to its clone in
`repositories/<slug>/`. Those notes are the **thinking material** that feeds
into:

* the [Repository Evaluation Framework](EVALUATION_FRAMEWORK.md)
* the toolbox modules in `toolbox/<topic>/`
* the deep research write-ups in `research-library/<topic>/notes.md`

If a `NOTE.md` exists but has no `LOG.md` companion, it has not yet been
exercised at runtime — defer to the smoke-test for evidence.

---

## 3. Decision policy

1. **Cloned repo != installable dependency.**  Cloning is for reading; running
   the notebook & training code uses the pip-installed equivalent whenever
   possible (timm, smp, albumentations, captum, lightly).  Cloned source is
   the reference for paper-level reading.
2. **Heavier clones stay reference-only.**  Swin, DINO, DeiT, MoCo-v3, grad-cam
   and SimCLR each drag in >100 MB of pretrained weights or unusual deps
   (`ttach`, `tensorboard`, `timm>=1.0`).  We import them only when the
   smoke-test demands it.
3. **Version pinning is mandatory.**  Every pip dependency lives in
   `requirements.txt` (production) or `requirements-dev.txt` (notebooks &
   smoke-test only).  No `pip install …` outside of these files.

---

## 4. Failure recovery

When a suite fails:

1. Read the `LOG.md` (full traceback).
2. Decide: install missing dep, downgrade / pin, or change the smoke-test
   to use AST inspection instead of import.
3. Update `NOTE.md` with the chosen remediation and re-run.

No failure is considered acceptable for Phase -1 completion.