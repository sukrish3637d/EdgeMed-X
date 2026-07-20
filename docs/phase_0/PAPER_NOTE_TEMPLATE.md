# Paper-Note Template — copy this file to start a new paper-note

**Filename you SHOULD save as** (delete this header line first):
`research-library/<topic>/<venue-lower>_<author-surname>_<year>.md`
e.g. `research-library/classification/cvpr_he_2016.md`

---

# <Paper title — exact>

**Authors:** Surname1, Surname2, ... *et al.*
**Year:** 4-digit
**Venue:** Conference or Journal (`CVPR`, `MICCAI`, `Nature Med`, `arXiv`, ...)
**Topic folder:** `<anemia|classification|segmentation|transformers|ssl|graphs|gnn|xai|edge_ai>`
**Subtopic:** free-form, e.g. `attention_unet`, `grad_cam`, `efficientnet_b3`
**BibTeX key:** `<authorYYYYkeyword>` (lowercase, no spaces) — used in `papers.csv` and `references.bib`
**Date you read it:** YYYY-MM-DD
**Time spent:** ~ minutes
**Reading depth:** skim / standard / deep

**One-line TL;DR:**
> <What the paper does, in ≤ 30 words. Plain English, no marketing.>

---

## 1. Problem & motivation *(why this paper exists)*
- What gap does it fill? (1–2 sentences)
- What's the clinical / engineering motivation?

## 2. Method *(what they actually do)*
- Architecture / algorithm summary (≤ 5 sentences, no pseudocode)
- Loss function, augmentation, optimizer, schedule — anything non-default?
- Key equations or diagrams (paste as image link if needed)

## 3. Data
- Dataset(s) used. Size, classes, splits.
- Any new dataset released here? Note the download link.

## 4. Results *(only what they actually report)*
| Metric (their number) | Value | on dataset | notes |
|---|---|---|---|
|  |  |  |  |
|  |  |  |  |

## 5. Strengths *(what I should borrow)*
1.
2.

## 6. Weaknesses / failure modes *(what they admit, and what they don't admit but I see)*
1.
2.

## 7. Reproduction feasibility *(can I run this in < 24 GPU-h?)*
- Public code? Where?
- Public weights?
- Compute footprint
- Estimated wall-clock to run on 1 RTX-class GPU:

## 8. Direct quotes worth keeping
> "…" — *Section X*

## 9. Idea(s) for EdgeMed-X *(be concrete)*
1.
2.

## 10. Cross-references
- Connects to paper(s) in our spreadsheet: `[paper_id, paper_id, ...]`
- Topic folders related: `<list>`
- Affects RQ: `RQ1 / RQ2 / RQ3 / RQ4 / none`

---

## After writing this note, append one row to `docs/phase_0/papers.csv`
- Use the **exact** same `title`, `authors`, `year`, `venue`.
- Put the filename you saved this as into the `note_file` column.
- Set `date_added` to today.
- Add a `bibtex_key` (the same one above).