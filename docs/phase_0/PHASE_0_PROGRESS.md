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
| Papers in `papers.csv` | 30–50 | **23** (2 seed + 21 across commits 1–9; +2 Mitani 2020 retinal + Dimauro 2018 sclera in commit 9) | 77 % |
| Per-topic coverage (see distribution target in `RESEARCH_SPREADSHEET.md`) | matches 4–6–10 schema | `classification=4, transformers=4, segmentation=3, ssl=4, anemia=4, xai=2, gnn=2, edge_ai=0` | ✅ all RQ-relevant tracks ≥2; anemia ≥4 (M4 MET) |
| Tumor datasets detailed in `DATASET_SURVEY.md` §A | ≥ 4 | 5 documented (1 ✅ + 4 🟡) | ✅ |
| Anemia datasets detailed in `DATASET_SURVEY.md` §B | ≥ 2 | 3 detailed (B1 CP-AnemiC ✅, B2 AneRBC 🟡, B3 Yakimov fingernail-Hb 🟡) | ✅ M4 MET |
| Paper-notes in `research-library/*` | ≥ 30 | 21 across 7 tracks (19 prior + Mitani 2020 retinal + Dimauro 2018 sclera) | 70 % |
| Sections of `LITERATURE_REVIEW_v1.md` written | ≥ 8 | 0 (only `LITERATURE_REVIEW_OUTLINE.md` exists) | 0 % — pending M3 |
| BibTeX entries in `references.bib` | ≥ 25 | 23 (line-238 U+000B corruption fixed in `3f93607`; see "Known issues" §) | 92 % |
| RQ revisions of `PROBLEM_FORMULATION.md` | 1 (v0.1) → 2 (v0.2 at 10 papers) → 3 (at 25 papers) | v0.1 → **v0.2 this commit** (M1 ≥10 papers crossed) | ✅ |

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
- **Anemia dataset gap (partially closed 2026-07-21).** B1 (CP-AnemiC) ✅ and B2 (AneRBC) ✅ are now documented in `papers.csv` rows P08 + P09 and in two paper-notes under `research-library/anemia/`. B3 (RBC-image smartphone-acquired set, if it exists) is still a stub. The dataset-survey file `docs/phase_0/DATASET_SURVEY.md` has not been created yet — the `papers.csv` rows + paper-notes are standing in for it. RQ1(/B) is no longer fully blocked but still needs 2 more anemia papers to cross M4.
  - *Mitigation:* in Commit 9 add 2 anemia papers covering palette-extraction / ocular-image-processing baselines (e.g. `appiahene2022conj`, plus one nail-bed or palpebral non-CP-AnemiC paper), then create `DATASET_SURVEY.md` retroactively as a thin pointer page to those rows.

## Things deliberately *not* done in Phase 0
- No model code (lives in Phase 1).
- No training-run launches (lives in Phase 1).
- No dataset downloads (lives in Phase 1).
- The phase-0 tag (`phase-0-complete`) is **not** cut today — only `phase-0-scaffold` will be tagged from this commit.

---

## Known issues / deferred items
- **`docs/phase_0/references.bib` is corrupted on line 238** with two stray U+000B (vertical-tab) bytes. The file is still readable as plain text but most BibTeX parsers will reject those two entries (`kipf2017gcn`, `velickovic2018gat`). Restoration is parked as a separate, single-purpose commit so this doc refresh stays narrow. Tracked in `scripts/fix_bib_gnn.py` (currently untracked).
- **`scripts/append_references_bib_gnn.py` was authored before the bib-encoding bug surfaced.** Once the bib is restored, the script should be patched to write UTF-8 explicitly and re-invoked so any future paper-notes also land clean. New scripts authored under `scripts/` (created 2026-07-21 onwards) must write UTF-8 from day one.
- **Edge-AI / TFLite-deployment papers not yet in `papers.csv`.** RQ4 sweep needs ≥ 2 such reads before M5. Candidate searches: `"TFLite" "INT8 quantization" "medical imaging"` and `"EfficientNet-B0" "edge deployment" "FP16"`.
- **`research-library/anemia/notes.md` still lists B2 / B3 stubs (no CP-AnemiC + AneRBC update yet).** Low-priority; the M4 evidence is in `papers.csv` rows P08 + P09 and in the two paper-notes themselves. Will roll that status update into Commit 9 (anemia follow-up: palette extraction papers).
- **`docs/phase_0/DATASET_SURVEY.md` does not exist** despite being referenced here, in `PROBLEM_FORMULATION.md`, and in `RESEARCH_SPREADSHEET.md`. The `papers.csv` + paper-notes are functionally standing in for it. Create it as a thin pointer-page in Commit 9 alongside the 2 new anemia papers.
- **Anemia papers count is 2 vs. M4 threshold of 4.** Need 2 more by Commit 9. Candidate searches: `appiahene anemia conjunctiva app` (author self-cites), `palpebral conjunctiva CNN pediatric`, `nail-bed anemia smartphone`.
