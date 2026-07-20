# Smoke test — lightly-ai/lightly

**Status:** `PASS`  
**Slug:** `lightly`  
**Repo path:** `repositories/lightly-src/`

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

Cloned SHA `6b5e876`.

- Top-level `lightly/` package: `True`
- `lightly/api/` exists: `True`

We will **pip-install** `lightly==1.5.0` in Phase 5 and treat the cloned source as the reference for reading SSL internals. Skipping a CPU forward pass here keeps the smoke-test deterministic.
