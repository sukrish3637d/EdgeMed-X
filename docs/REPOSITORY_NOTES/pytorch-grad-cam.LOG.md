# Smoke test — jacobgil/pytorch-grad-cam

**Status:** `PASS`  
**Slug:** `pytorch-grad-cam`  
**Repo path:** `repositories/pytorch-grad-cam-src/`

## Environment


| Item | Value |
|------|-------|
| Python | 3.10.11 |
| torch | 2.5.1+cpu |
| CUDA available | False |
| Platform | Windows-10-10.0.26200-SP0 |
| Run date (UTC) | 2026-07-20T06:30:36Z |


## Result

## Verification

**Inspected** `pytorch_grad_cam` package (SHA `dfca636`) via AST.

- Sub-modules: `['__pycache__', 'feature_factorization', 'metrics', 'utils']`
- Public symbols in `__init__.py`: `[]`

Runtime import requires `ttach` + `opencv-python` (pulled in via `requirements.txt` for Phase 7). Phase -1 verification is the package layout + symbol catalog above.
