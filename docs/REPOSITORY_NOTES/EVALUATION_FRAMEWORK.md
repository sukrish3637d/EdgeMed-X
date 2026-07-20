# Repository Evaluation Framework (D2)

> Deliverable D2 from `complete roadmaps/phase_-1.md`. Defines how we
> **score, choose, and onboard** every third-party repository used by
> EdgeMed-X.

---

## 1. Why this exists

EdgeMed-X integrates **many** third-party open-source repos (15+ by Phase 9).
Each one is a future maintenance liability and a potential research-direction
trap. We need an objective, reproducible rubric for:

* "Should we even use this repo, or roll our own?"
* "If we use it, in which form — clone + import, pip-install, or re-implement?"
* "How do we keep drift under control when the upstream changes?"

The framework below is the scoring sheet every new candidate must pass
before it lands in `repositories/`.

---

## 2. The five axes

Every repository is scored on a 0–3 scale across five axes. Total
score = `Σ axis_score`.  Maximum is 15.

| Axis | What it measures | 0 | 1 | 2 | 3 |
|------|------------------|---|---|---|---|
| **A. Maintenance health** | Recency, issue responsiveness, release cadence | Abandoned (>2 years stale) | Stale (1–2 years) | Slow but alive | Active releases, recent commits |
| **B. Code quality** | Type hints, tests, lint config, docs | Spaghetti script | Single-file, undocumented | Modular, partial tests | Production-grade, full tests, CI |
| **C. License compatibility** | Must be MIT/Apache-2.0/BSD-3/CC-BY-SA-4.0 | GPL/AGPL/proprietary | Dual-license with restrictions | Permissive, no copyleft | MIT/Apache-2.0 + clean NOTICE |
| **D. Dependency hygiene** | Heavy / conflicting deps | Locks Python<3.9 or TF<2.10 | Few pinned deps, no conflicts | Well-pinned, predictable | Minimal, `pip install` succeeds cold |
| **E. Re-implementability** | Can we shrink it into `toolbox/` if needed | Black box, >10k LoC, undocumented math | Long but paper has full derivation | Self-contained <2k LoC, paper + README | Tutorial-grade <500 LoC, exact paper formulas |

### Decision matrix

| Total | Decision |
|-------|----------|
| 0–5 | **Reject.** Roll our own in `toolbox/`. |
| 6–9 | **Clone as reference only.** Read the paper-equivalent code, re-implement in `toolbox/`. |
| 10–12 | **pip-install + wrap.** Use the package, wrap it with our own thin adapter. |
| 13–15 | **Clone + import.** Use directly inside our code; long-term dependency. |

---

## 3. Application log

| Repo | A | B | C | D | E | Total | Decision |
|------|---|---|---|---|---|-------|----------|
| `timm` | 3 | 3 | 3 | 3 | 2 | **14** | pip-install, wrap |
| `segmentation_models.pytorch` | 3 | 3 | 3 | 3 | 2 | **14** | pip-install, wrap |
| `albumentations` | 3 | 3 | 3 | 3 | 2 | **14** | pip-install (1.4.x), clone 2.x for reference |
| `captum` | 3 | 3 | 3 | 3 | 1 | **13** | clone + import |
| `lightly` | 3 | 2 | 3 | 2 | 2 | **12** | pip-install for runtime |
| `pytorch-grad-cam` | 2 | 2 | 3 | 2 | 2 | **11** | pip-install once Phase 7 begins |
| `milesial/Pytorch-UNet` | 1 | 2 | 3 | 3 | 3 | **12** | clone as reference; SMP is the runtime path |
| `sthalles/SimCLR` | 1 | 1 | 2 | 2 | 3 | **9** | clone as reference; re-implement in `toolbox/ssl/` |
| `facebookresearch/dino` | 2 | 2 | 2 | 2 | 1 | **9** | clone as reference; re-implement in `toolbox/ssl/` |
| `facebookresearch/deit` | 2 | 2 | 2 | 2 | 1 | **9** | clone as reference; timm has the deit3 builders |
| `facebookresearch/moco-v3` | 2 | 2 | 2 | 2 | 1 | **9** | clone as reference; re-implement in `toolbox/ssl/` |
| `microsoft/Swin-Transformer` | 2 | 2 | 2 | 1 | 1 | **8** | clone as reference; timm has Swin V2 |
| `pytorch_geometric` | 3 | 3 | 3 | 2 | 1 | **12** | pip-install for Phase 8 |
| `ISIC 2018` (dataset) | 2 | 3 | 4\* | 3 | n/a | **12** | dataset card, no score on E |

\* Public-domain dataset with CC-BY-NC-SA on metadata (acceptable for
non-commercial training; for commercial deployment we re-license via
synthetic-generation pipeline).

---

## 4. Decision policy per axis

### A. Maintenance health — measurement

* Look at the most recent commit date on `main`.
* Open issues with `good-first-issue` label → signal of healthy contributor funnel.
* Releases in the last 12 months → green flag.
* For datasets: last update on the hosting site (Zenodo, kaggle, …).

### B. Code quality — measurement

* `pip install` then `python -c "import X; help(X)"` should produce docs.
* Tests: presence of `tests/` or `pytest` config.
* CI: GitHub Actions / GitLab CI in `.github/workflows/`.
* `pyproject.toml` or `setup.cfg` with `ruff`/`black`/`mypy` config.

### C. License compatibility — measurement

* Inspect `LICENSE` file. Permissive list: MIT, BSD-2-Clause, BSD-3-Clause,
  Apache-2.0, MPL-2.0, CC-BY-4.0, CC-BY-SA-4.0, Unlicense, Public Domain.
* Forbidden list: GPL-2.0+, AGPL-3.0, SSPL, BUSL, custom commercial.
* Edge cases (LGPL, CDDL, EPL) require a per-dependency legal review.

### D. Dependency hygiene — measurement

```bash
pip install --dry-run --quiet <package>  # cold-test without prior venv
```

* `ResolutionImpossible` → score 0.
* Pulls >5 GB transitive → score 1.
* Pins upper bounds → score 3.

### E. Re-implementability — measurement

`LoC` measured as `cloc <repo>` excluding `tests/` and `docs/`.

* `> 10,000` LoC AND no paper-derived equations in README → score 0–1.
* `< 2,000` LoC AND clean equations in README → score 2–3.
* Reference impl <500 LoC matching paper equations → score 3.

---

## 5. Onboarding checklist

When a new repo passes the decision matrix:

1. `git clone … repositories/<slug>-src` (shallow: `--depth 1`).
2. Hand-write `repositories/<slug>/NOTE.md` with the score table above.
3. Add a smoke-test entry to `docs/REPOSITORY_NOTES/smoke_phase_-1.py`.
4. Run the smoke-test; verify `PASS` (or rewrite to AST verification).
5. If pip-install path: pin in `requirements.txt` or `requirements-dev.txt`.
6. If re-implement: open a `toolbox/<topic>/__init__.py` stub.
7. Cross-link from `docs/REPOSITORY_NOTES/README.md`.

---

## 6. Drift control

Once onboarded, we re-score every repo:

* On every minor upstream release.
* At the boundary between roadmap phases.
* Whenever a Phase notebook imports the repo in a new way.

Score changes are recorded in `repositories/<slug>/NOTE.md` under a
"Drift history" section.

---

## 7. Exceptions policy

Scoring is a tool, not a law. Edge cases (e.g., dataset cards, literature
references, "reference clones of abandoned code") may override the matrix
with a written rationale in `NOTE.md`. The override must be approved by
the project owner before commit.

---

## 8. What this is **not**

* Not a code-review tool for first-party code (we use `ruff` + `pytest`
  for that).
* Not a license audit of model weights (handled in `model-cards/`).
* Not a security audit of CVEs (handled by `pip-audit` in CI when added).