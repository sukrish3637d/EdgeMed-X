# REPOSITORY_NOTES — Reproduction Logs

Per-repository reproduction logs live here. Each repo gets a single `LOG.md` with:
1. Exact commit SHA cloned.
2. Hardware + Python version used.
3. Smoke-test script (recorded output).
4. Public-result comparison (e.g. CIFAR-10 accuracy vs reported).
5. Issues / deviations / fixes.

High-level summaries for each repo's *purpose* live in `repositories/<repo>/NOTE.md` instead.

## Index
| Repo | Folder | Status | Smoke-test? |
|------|--------|--------|-------------|
| milesial / Pytorch-UNet | `repositories/unet/` | planned | ☐ |
| qubvel-org / segmentation_models.pytorch | `repositories/smp/` | installed (pip) | ☐ |
| huggingface / pytorch-image-models | `repositories/timm/` | installed (pip) | ☐ |
| jacobgil / pytorch-grad-cam | `repositories/pytorch-grad-cam/` | installed (pip) | ☐ |
| sthalles / SimCLR | `repositories/simclr/` | planned | ☐ |
| facebookresearch / moco-v3 | `repositories/moco-v3/` | planned | ☐ |
| microsoft / Swin-Transformer | `repositories/swin-transformer/` | planned | ☐ |
| facebookresearch / deit | `repositories/deit/` | planned | ☐ |
| pytorch-geometric / pyg | `repositories/pyg/` | installed (pip) | ☐ |

## Template

```markdown
# Reproduction Log: <repo>

## Cloned
- Commit: <short-sha>
- Date: <YYYY-MM-DD>
- Branch: <branch>
- URL: <repo-url>

## Environment
- OS: Windows 11
- Python: 3.11.x
- PyTorch: 2.4.x + CUDA 12.1
- GPU: NVIDIA RTX-3060 (8 GB) — or CPU only

## Smoke test
- Script: `<path>` or inline
- Command: `python ...`
- Output: <paste stdout / metric>

## Comparison vs reported result
- Reported: <paper / README>
- Ours: <number>
- Delta: <% gap, plausible range>

## Issues / fixes
1. <issue>: <fix>

## Verdict
- Reproduced? yes / partial / no
- Decision: <keep / replace / fork / drop>
```

## Status legend
- **planned** — discovered + READMEs noted; not cloned yet.
- **cloned** — `git clone` done; vendor code lives in `repositories/<repo>/`.
- **installed** — pip-installed (lock to version in `requirements.txt`).
- **smoke-tested** — forward pass + tiny training run succeeded.
- **reproduced** — hit the public metric within tolerance.