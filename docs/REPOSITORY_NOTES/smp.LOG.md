# Smoke test — qubvel-org/segmentation_models.pytorch

**Status:** `PASS`  
**Slug:** `smp`  
**Repo path:** `repositories/smp-src/`

## Environment


| Item | Value |
|------|-------|
| Python | 3.10.11 |
| torch | 2.5.1+cpu |
| CUDA available | False |
| Platform | Windows-10-10.0.26200-SP0 |
| Run date (UTC) | 2026-07-20T06:30:34Z |


## Result

## Verification

`segmentation_models_pytorch==0.4.0` is pip-installed.

```
smp.Unet(resnet18, none-weights)  forward 1x3x128x128 -> (1, 1, 128, 128)
```

