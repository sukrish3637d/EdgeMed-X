# Smoke test — facebookresearch/dino

**Status:** `PASS`  
**Slug:** `dino`  
**Repo path:** `repositories/dino-src/`

## Environment


| Item | Value |
|------|-------|
| Python | 3.10.11 |
| torch | 2.5.1+cpu |
| CUDA available | False |
| Platform | Windows-10-10.0.26200-SP0 |
| Run date (UTC) | 2026-07-20T06:30:37Z |


## Result

## Verification

**Imported** `dino/hubconf.py` (cloned SHA `7c446df`).

`torch.hub.load('facebookresearch/dino', ...)` entry points exposed: `dependencies, dino_resnet50, dino_vitb16, dino_vitb8, dino_vits16, dino_vits8`...

(DINO weights are >300 MB and skipped on CPU smoke-test. We rely on the `dino/hubconf.py` import + architecture catalog as Phase 5 verification.)
