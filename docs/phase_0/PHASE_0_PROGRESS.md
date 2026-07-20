# Phase 0 — Progress Tracker

> Mirror of `complete roadmaps/phase_0.md` §"Success Criteria" with live counters.
> Update this file **once per week**, not per paper (per-paper tracking lives in `papers.csv`).

**Phase status:** 🟢 in progress (scaffold shipped)
**Started:** 2026-07-20 (tag `phase--1-complete` cut the same day)
**Target finish:** ~4 weeks from start → tag `phase-0-complete`

---

## Live counters (run `wc -l docs/phase_0/papers.csv` to refresh)

| Quantity | Target | Current | % |
|---|---|---|---|
| Papers in `papers.csv` | 30–50 | **7** (2 seed + 5 backbone/SSL) | 20 % |
| Per-topic coverage (see distribution target in `RESEARCH_SPREADSHEET.md`) | matches 4–6–10 schema | `classification=2, segmentation=1, transformers=2, ssl=2, gnn=0, xai=0, edge_ai=0, anemia=0` | — |
| Tumor datasets detailed in `DATASET_SURVEY.md` §A | ≥ 4 | 5 documented (1 ✅ + 4 🟡) | ✅ |
| Anemia datasets detailed in `DATASET_SURVEY.md` §B | ≥ 2 | 0 detailed (3 stubs) | ❌ open work |
| Paper-notes in `research-library/*` | ≥ 30 | 5 (EffNet, ViT, Swin, SimCLR, MoCo-v2) | 17 % |
| Sections of `LITERATURE_REVIEW_v1.md` written | ≥ 8 | 0 (only `LITERATURE_REVIEW_OUTLINE.md` exists) | 0 % |
| BibTeX entries in `references.bib` | ≥ 25 | 7 | 28 % |
| RQ revisions of `PROBLEM_FORMULATION.md` | 1 (v0.1) → 2 (v0.2 at 10 papers) → 3 (at 25 papers) | v0.1 | — |

---

## Weekly cadence checklist

### Week n — checklist
- [ ] Read ≥ 5 new papers (or skims)
- [ ] Append ≥ 5 rows to `papers.csv`
- [ ] Write ≥ 5 paper-notes into `research-library/<topic>/`
- [ ] Refresh counters at top of this file
- [ ] If at a milestone (≥ 10 or ≥ 25 papers), revise `PROBLEM_FORMULATION.md` (commit msg: `docs(problem-formulation): v0.x — refresh after N papers`)
- [ ] If new dataset encountered, add row to `DATASET_SURVEY.md`
- [ ] Push before the week ends (so you can recover on another machine)

### Milestones
- [ ] **M1** (≥ 10 papers): revise Problem Formulation → v0.2
- [ ] **M2** (≥ 25 papers): revise Problem Formulation → v0.3
- [ ] **M3** (≥ 30 papers): start compiling `LITERATURE_REVIEW_v1.md`
- [ ] **M4** (≥ 4 anemia papers + B1 dataset identified): anemia sub-phase unblocked
- [ ] **M5** (= 50 OR first Lit Review v1 compiled): cut tag `phase-0-complete`

---

## Open risks / blockers
- **Anemia dataset gap (highest priority).** All three B1–B3 entries in `DATASET_SURVEY.md` are stubs. Without a named public anemia set, RQ1(/B) cannot move past Phase 1.
  - *Mitigation:* first reads this week must include the PubMed query `"conjunctiva" "anemia" "deep learning"` + the Google Scholar query `"conjunctiva pallor" machine learning`. Pin the first named dataset we hit.

## Things deliberately *not* done in Phase 0
- No model code (lives in Phase 1).
- No training-run launches (lives in Phase 1).
- No dataset downloads (lives in Phase 1).
- The phase-0 tag (`phase-0-complete`) is **not** cut today — only `phase-0-scaffold` will be tagged from this commit.