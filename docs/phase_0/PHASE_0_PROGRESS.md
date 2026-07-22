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
- **Anemia dataset gap (closed 2026-07-21 in Commit 9, `220711d`).** B1 (CP-AnemiC) ✅, B2 (AneRBC) 🟡, and B3 (Yakimov fingernail-Hb) 🟡 are now documented in `papers.csv` rows P08 + P09 + P22 + P23 and in four paper-notes under `research-library/anemia/`. `docs/phase_0/DATASET_SURVEY.md` was created in Commit 9 as a thin pointer page (§A tumor: 1 ✅ + 4 🟡, §B anemia: 1 ✅ + 2 🟡). M4 (≥4 anemia papers + B1 dataset identified) is **MET**.
  - *Future mitigation (no longer urgent):* if B2/B3 are needed as loadable datasets later, audit licensing + access URLs in Phase 1 setup.

## Things deliberately *not* done in Phase 0
- No model code (lives in Phase 1).
- No training-run launches (lives in Phase 1).
- No dataset downloads (lives in Phase 1).
- The phase-0 tag (`phase-0-complete`) is **not** cut today — only `phase-0-scaffold` will be tagged from this commit.

---

## Known issues / deferred items

### Closed in Commits 9–10 (2026-07-21) ✅
- ✅ **`docs/phase_0/references.bib` U+000B corruption** — repaired in `3f93607` (Commit 10). `kipf2017gcn` and `velickovic2018gat` are now readable by BibTeX parsers.
- ✅ **`scripts/append_references_bib_gnn.py` encoding** — patched in `3f93607` to write UTF-8 explicitly. All newer scripts (`append_*_anemia.py`, `append_*_xai.py`, `append_*_seg.py`) have been UTF-8-safe from day one.
- ✅ **`research-library/anemia/notes.md` B2 / B3 stub status** — refreshed in `220711d` (Commit 9). CP-AnemiC ✅, AneRBC 🟡, Yakimov fingernail-Hb 🟡 are now annotated with paper-pointer lines.
- ✅ **`docs/phase_0/DATASET_SURVEY.md` does not exist** — created in `220711d` (Commit 9) as a thin pointer page. §A (tumor: 1 ✅ + 4 🟡) and §B (anemia: 1 ✅ + 2 🟡) populated.
- ✅ **Anemia papers count is 2 vs. M4 threshold of 4** — reached **4** in `220711d` (Commit 9). M4 now MET.

### Closed in Commit 11 (this commit) ✅
- ✅ **`?? CON` Windows reserved-name noise in `git status`** — added a Windows-reserved-names block (`CON`, `PRN`, `AUX`, `NUL`, `COM1`–`COM9`, `LPT1`–`LPT9`) to `.gitignore`. Stray `CON` at repo root also deleted via `cmd /c "del \\?\d:\projects\EdgeMed-X\CON"`.

### Open (deferred to later in Phase 0)
- ⏳ **Edge-AI / TFLite-deployment papers not yet in `papers.csv`.** RQ4 sweep needs ≥ 2 such reads before M5. Candidate searches: `"TFLite" "INT8 quantization" "medical imaging"` and `"EfficientNet-B0" "edge deployment" "FP16"`.

### Commit-numbering note (reviewer hint)
- **Commit 9 (`220711d`) was pushed *after* Commit 10 (`3f93607`).** This is intentional: Commit 10 was a mid-stream hotfix to repair the `references.bib` U+000B corruption (and add 2 GNN entries) that surfaced while preparing Commit 9. Commit 9 then landed cleanly once the bib was healthy. Both commits are independent and self-contained; the GitHub-pushed order matches the logical order (8 → 10 → 9).
