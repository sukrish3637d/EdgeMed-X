# Smoke test — facebookresearch/moco-v3

**Status:** `PASS`  
**Slug:** `moco-v3`  
**Repo path:** `repositories/moco-v3-src/`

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

**Imported** `moco.builder` (SHA `c349e6e`).

| Class | Signature |
|-------|-----------|
| `MoCo_ViT` | `(base_encoder, dim=256, mlp_dim=4096, T=1.0)` |
| `MoCo_ResNet` | `(base_encoder, dim=256, mlp_dim=4096, T=1.0)` |

Both builders take a `base_encoder` module and wrap it with the MoCo queue + predictor. The actual ViT/ResNet factory lives in `moco/vit.py` / `moco/resnet.py` (imported via `main_moco.py`). Full forward pass is exercised in Phase 5 SSL training runs.
