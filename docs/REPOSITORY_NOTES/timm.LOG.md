# Smoke test — RWightman/timm

**Status:** `PASS`  
**Slug:** `timm`  
**Repo path:** `repositories/timm-src/`

## Environment


| Item | Value |
|------|-------|
| Python | 3.10.11 |
| torch | 2.5.1+cpu |
| CUDA available | False |
| Platform | Windows-10-10.0.26200-SP0 |
| Run date (UTC) | 2026-07-20T06:30:33Z |


## Result

## Verification

`timm` is installed via pip (not cloned). Smoke-tested three backbones used in Phase 1 & Phase 6:

| Model | Status | Forward output |
|-------|--------|----------------|
| resnet18 | OK | output=(1, 7) |
| efficientnet_b0 | OK | output=(1, 7) |
| densenet121 | OK | output=(1, 7) |
