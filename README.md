# EdgeMed-X

> End-to-end reproduction & on-device deployment of medical-imaging deep-learning models,
> covering both **skin-lesion triage** (ISIC 2018) and **anemia screening** (conjunctiva, TBD).

This repository is structured as a **20-phase, portfolio-grade, reproducibility-first** research project.
Every phase ends in a single tagged commit on `main` so any phase can be reviewed in isolation.

---

## Current phase

**Phase 0 — Literature Review & Research Foundation** (in progress; scaffold committed).

- Restore point: tag **`phase--1-complete`** → commit `c9d2c47`
- Phase 0 dashboard: [`docs/phase_0/00_README.md`](docs/phase_0/00_README.md)
- Phase 0 progress: [`docs/phase_0/PHASE_0_PROGRESS.md`](docs/phase_0/PHASE_0_PROGRESS.md)

---

## Repository map

```
.
├── README.md                       ← you are here
├── .gitignore
├── requirements.txt                ← runtime deps
├── requirements-dev.txt            ← dev / doc deps
├── SETUP.md                        ← environment bootstrap
├── ROADMAP_DEPENDENCIES.md         ← which phase depends on which artifact
│
├── docs/
│   ├── PORTFOLIO_PLAN.md           ← resume / portfolio framing
│   ├── PHASE_-1_PROGRESS.md        ← Phase -1 final report
│   ├── phase_0/                    ← Phase 0 dashboard, spreadsheet, dataset survey, problem formulation, literature-review outline, paper-note template
│   └── REPOSITORY_NOTES/           ← 17 per-repo NOTE.md + EVALUATION_FRAMEWORK.md + smoke_phase_-1.py
│
├── research-library/               ← paper-notes (one .md per paper), grouped by topic
│   ├── anemia/
│   ├── classification/
│   ├── edge_ai/
│   ├── gnn/
│   ├── graphs/
│   ├── segmentation/
│   ├── ssl/
│   ├── transformers/
│   └── xai/
│
├── repositories/                   ← cloned upstream repos + per-repo NOTE.md
│   └── <name>/NOTE.md
│
├── toolbox/                        ← reusable ML code (the project itself, not paper-notes)
│   ├── cnn/
│   ├── segmentation/
│   ├── ssl/
│   ├── vit/
│   ├── gnn/
│   ├── xai/
│   └── deployment/
│
└── complete roadmaps/              ← source-of-truth phase specs (mirror of docs/)
```

---

## Phase ledger

| Phase | Status | Tag | Commit |
|---|---|---|---|
| -1  Foundation & reproduction loop | ✅ complete | `phase--1-complete` | `c9d2c47` |
|  0  Literature Review & Research Foundation | 🟢 scaffold shipped, reading in progress | _phase-0-scaffold_ (this commit) | _TBD_ |
|  1  Data acquisition & preprocessing | ⏳ | | |
| … | | | |
| 19 | ⏳ | | |

See [`complete roadmaps/`](complete%20roadmaps/) for the full 20-phase spec.

---

## How to resume this work on another machine

```bash
git clone https://github.com/sukrish3637d/EdgeMed-X.git
cd EdgeMed-X
git checkout phase--1-complete     # exact Phase -1 snapshot
# OR
git checkout phase-0-scaffold     # exact Phase 0 scaffold (after this commit is pushed)