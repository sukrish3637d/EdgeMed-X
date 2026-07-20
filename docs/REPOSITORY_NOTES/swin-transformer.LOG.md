# Smoke test — microsoft/Swin-Transformer

**Status:** `PASS`  
**Slug:** `swin-transformer`  
**Repo path:** `repositories/swin-transformer-src/`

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

**Imported** `models` package (Swin, cloned SHA `f82860b`).

Entry points `models.build_model`, `models.swin_transformer.SwinTransformer` are importable. Full transformer forward pass is skipped here to avoid downloading the >800 MB ImageNet checkpoint during smoke-test.
