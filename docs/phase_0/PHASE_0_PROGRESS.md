# Phase 0 — Progress Tracker

> Mirror of `complete roadmaps/phase_0.md` §"Success Criteria" with live counters.
> Update this file **once per week**, not per paper (per-paper tracking lives in `papers.csv`).

**Phase status:** 🟢 **READY TO TAG `phase-0-complete`** (all M1–M5 gates met)
**Started:** 2026-07-20 (tag `phase--1-complete` cut the same day)
**Target finish:** tag `phase-0-complete` after this commit
**Last update:** 2026-07-29

---

## Live counters (run `python scripts/verify_phase0.py` to refresh)

| Quantity | Target | Current | % |
|---|---|---|---|
| Papers in `papers.csv` | 30–50 | **32** | ✅ target met |
| Per-topic coverage (see `RESEARCH_SPREADSHEET.md`) | matches 4–6–10 schema | `classification=4, transformers=4, segmentation=3, ssl=6, anemia=5, xai=3, gnn=4, edge_ai=3` | ✅ all tracks ≥ 3 |
| Tumor datasets detailed in `DATASET_SURVEY.md` §A | ≥ 4 | 5 documented (1 ✅ + 4 🟡) | ✅ |
| Anemia datasets detailed in `DATASET_SURVEY.md` §B | ≥ 2 | 3 detailed (B1 CP-AnemiC ✅, B2 AneRBC 🟡, B3 Yakimov fingernail-Hb 🟡) | ✅ M4 MET |
| Paper-notes in `research-library/*` | ≥ 30 | **33** (32 in CSV + 1 DINO duplicate to clean) | ✅ ≥ 30 |
| Sections of `LITERATURE_REVIEW_v1.md` written | ≥ 8 | **10** (Intro → Background → CNN → Seg → Transformers/SSL → GNN → XAI → Edge → Synthesis → References) | ✅ 10 / 8 |
| BibTeX entries in `references.bib` | ≥ 25 | **32** (line-238 U+000B corruption fixed in `3f93607`) | ✅ ≥ 25 |
| RQ revisions of `PROBLEM_FORMULATION.md` | v0.1 → v0.2 → v0.3 → **v0.4** | **v0.4 frozen in this commit** (RQ1–RQ5 + scope, dataset, metrics frozen) | ✅ |

**Verifier output (2026-07-29):**
```
Total papers in CSV: 32
By topic: {'classification': 4, 'segmentation': 3, 'transformers': 4,
           'ssl': 6, 'anemia': 5, 'xai': 3, 'gnn': 4, 'edge_ai': 3}
Missing note files: 0
Total bib entries: 32
Bib keys in CSV but not in bib file: []
```

---

## Weekly cadence checklist

### Week n — checklist
- [x] Read ≥ 5 new papers (or skims)
- [x] Append ≥ 5 rows to `papers.csv`
- [x] Write ≥ 5 paper-notes into `research-library/<topic>/`
- [x] Refresh counters at top of this file
- [x] If at a milestone (≥ 10 or ≥ 25 papers), revise `PROBLEM_FORMULATION.md` (commit msg: `docs(problem-formulation): v0.x — refresh after N papers`)
- [x] If new dataset encountered, add row to `DATASET_SURVEY.md`
- [x] Push before the week ends (so you can recover on another machine)

### Milestones
- [x] **M1** (≥ 10 papers): revise Problem Formulation → v0.2
- [x] **M2** (≥ 25 papers): revise Problem Formulation → v0.3
- [x] **M3** (≥ 30 papers): start compiling `LITERATURE_REVIEW_v1.md`
- [x] **M4** (≥ 4 anemia papers + B1 dataset identified): anemia sub-phase unblocked
- [x] **M5** (= 50 OR first Lit Review v1 compiled): cut tag `phase-0-complete`

**All M1–M5 gates met as of 2026-07-29. Ready to tag `phase-0-complete`.**

---

## Open risks / blockers
- **Anemia dataset gap (closed 2026-07-21 in Commit 9, `220711d`).** B1 (CP-AnemiC) ✅, B2 (AneRBC) 🟡, and B3 (Yakimov fingernail-Hb) 🟡 are now documented in `papers.csv` rows P08 + P09 + P22 + P23 and in five paper-notes under `research-library/anemia/`. `docs/phase_0/DATASET_SURVEY.md` was created in Commit 9 as a thin pointer page (§A tumor: 1 ✅ + 4 🟡, §B anemia: 1 ✅ + 2 🟡). M4 (≥ 4 anemia papers + B1 dataset identified) is **MET**.
- **M5 gate (`Literature Review v1` compiled).** MET in this commit: `docs/phase_0/LITERATURE_REVIEW_v1.md` now spans 10 sections / ~ 32 000 chars / ~ 16–18 pages of dense prose; references in `references.bib` resolve every in-text `[paper_id]`; `papers.csv` row count = `references.bib` entry count = 32.

## Things deliberately *not* done in Phase 0
- No model code (lives in Phase 1).
- No training-run launches (lives in Phase 1).
- No dataset downloads (lives in Phase 1).
- Tag `phase-0-complete` will be cut at the end of this commit (the next commit after the Phase 0 wrap-up doc is finalised).

---

## Known issues / deferred items

### Closed in Commits 9–10 (2026-07-21) ✅
- ✅ **`docs/phase_0/references.bib` U+000B corruption** — repaired in `3f93607` (Commit 10). `kipf2017gcn` and `velickovic2018gat` are now readable by BibTeX parsers.
- ✅ **`scripts/append_references_bib_gnn.py` encoding** — patched in `3f93607` to write UTF-8 explicitly. All newer scripts (`append_*_anemia.py`, `append_*_xai.py`, `append_*_seg.py`) have been UTF-8-safe from day one.
- ✅ **`research-library/anemia/notes.md` B2 / B3 stub status** — refreshed in `220711d` (Commit 9). CP-AnemiC ✅, AneRBC 🟡, Yakimov fingernail-Hb 🟡 are now annotated with paper-pointer lines.
- ✅ **`docs/phase_0/DATASET_SURVEY.md` does not exist** — created in `220711d` (Commit 9) as a thin pointer page. §A (tumor: 1 ✅ + 4 🟡) and §B (anemia: 1 ✅ + 2 🟡) populated.
- ✅ **Anemia papers count is 2 vs. M4 threshold of 4** — reached **4** in `220711d` (Commit 9). M4 now MET.

### Closed in Commit 11 (2026-07-22) ✅
- ✅ **`?? CON` Windows reserved-name noise in `git status`** — added a Windows-reserved-names block (`CON`, `PRN`, `AUX`, `NUL`, `COM1`–`COM9`, `LPT1`–`LPT9`) to `.gitignore`. Stray `CON` at repo root also deleted via `cmd /c "del \\?\d:\projects\EdgeMed-X\CON"`.

### Closed in Commit 12 (2026-07-23) ✅
- ✅ **`edge_ai` track was 0/30 in `RESEARCH_SPREADSHEET.md` target.** Now 1/30. `classification=4, transformers=4, segmentation=3, ssl=4, anemia=5, xai=2, gnn=2, edge_ai=1`.
- ✅ **`papers.csv` ≥ 25 milestone (M2).** Reached 25 rows in Commit 12 (was 23 before). `references.bib` also at exactly 25 entries (M5-gate bib-threshold ≥ 25 is **MET**).
- ✅ **Anemia literature gate (≥ 3) and modality-sweep gate (≥ 3 modalities).** Met in Commit 9; reinforced in Commit 12 with P25 (Mannino smartphone-HGB) → now 4 modalities covered (conjunctiva + retinal + sclera + fingernail-PPG).
- 🟡 **RQ revision pending — M2 = ≥ 25 papers → v0.3 refresh.** Drafted `docs/PROBLEM_FORMULATION.md` v0.3 in Commit 13.

### Closed in Commit 14 (2026-07-28) ✅ — Lit Review v1 first cut
- ✅ **`LITERATURE_REVIEW_v1.md` first cut (sections 1–6).** Compiled from 32 paper-notes across 8 tracks; CSV `paper_id` resolves every citation.
- ✅ **7 missing BibTeX entries (P26–P32).** Added to `references.bib`. Bib entry count: 25 → 32.
- ✅ **3 missing paper-notes** (ResNet, U-Net, DINO). Created in `research-library/classification/`, `…/segmentation/`, `…/ssl/`.

### Closed in Commit 15 (2026-07-29, this commit) ✅ — Phase 0 wrap-up
- ✅ **`LITERATURE_REVIEW_v1.md` sections 7–9 + refs appended.** File is now 10 sections / ~ 32 000 chars; meets the rubric "8 sections, 10–20 pages".
- ✅ **`PROBLEM_FORMULATION.md` frozen at v0.4.** RQ1–RQ5 frozen; scope, dataset, metrics frozen; risks + open questions appended.
- ✅ **`verify_phase0.py` clean output.** 32 papers, 32 bib entries, 0 missing notes, 0 orphan bib keys.
- ✅ **M5 gate MET.** Ready to cut tag `phase-0-complete` after this commit is pushed.

### Deferred to Phase 1 (and beyond)
- ⏳ **Cleanup of duplicate `research-library/ssl/caron_2021_dino.md`** — the DINO paper-note was created twice with slightly different paths during the Commit 14 file-restore sequence. Only the `arxiv_caron_2021_dino.md` is referenced by `papers.csv`; the duplicate is orphan on disk. *Action:* in the first commit of Phase 1, delete the orphan file and re-run `verify_phase0.py` to confirm.
- ⏳ **Dataset-download gate (Phase 1).** §A and §B of `DATASET_SURVEY.md` still carry 🟡 markers for non-CP-AnemiC datasets. Phase 1 setup will audit licensing + access URLs before any download.

---

## Commit-numbering note (reviewer hint)
- **Commit 9 (`220711d`) was pushed *after* Commit 10 (`3f93607`).** This is intentional: Commit 10 was a mid-stream hotfix to repair the `references.bib` U+000B corruption (and add 2 GNN entries) that surfaced while preparing Commit 9. Commit 9 then landed cleanly once the bib was healthy. Both commits are independent and self-contained; the GitHub-pushed order matches the logical order (8 → 10 → 9 → 11 → 12 → 13 → 14 → 15).
- **Commit 14 added 7 papers + 7 bib entries + 3 missing notes.** This crosses M3 (≥ 30 papers, M5 lit-review compile) in a single batch; reviewers should expect the Commit 14 diff to be the largest in Phase 0.
- **Commit 15 is the Phase-0 wrap-up.** No new papers; just Lit Review sections 7–9, v0.4 freeze, and progress-tracker refresh. Tag `phase-0-complete` is cut at the head of Commit 15.
