# Research Spreadsheet — Format & Conventions

The single source of truth for every paper reviewed in Phase 0 is **`papers.csv`** in this folder. This document just explains the schema, the topic-folder mapping, and the conventions so the spreadsheet stays useful.

## File
- Path: `docs/phase_0/papers.csv`
- Encoding: UTF-8
- Line endings: LF (set `core.autocrlf=input` in your git config)
- Quoting: fields containing commas, double quotes, or newlines must be wrapped in double quotes; internal double quotes are escaped by doubling.

## Columns (header order is fixed)

| # | Column | Type | Required | Notes |
|---|---|---|---|---|
| 1 | `paper_id` | int | ✅ | Sequential, starts at 1, never re-used. The reference key for every other doc. |
| 2 | `topic` | enum | ✅ | One of: `anemia`, `classification`, `segmentation`, `transformers`, `ssl`, `graphs`, `gnn`, `xai`, `edge_ai` |
| 3 | `subtopic` | str | ✅ | Free-form, e.g. `EfficientNet`, `attention_unet`, `grad_cam`, `isic_2018`, `mobile_anemia` |
| 4 | `title` | str | ✅ | Exact paper title |
| 5 | `authors` | str | ✅ | "Surname1, Surname2, Surname3" (et al. omitted; keep first 3) |
| 6 | `year` | int | ✅ | 4-digit year |
| 7 | `venue` | str | ✅ | Conference or journal — `CVPR`, `MICCAI`, `Nature Medicine`, `arXiv`, etc. |
| 8 | `dataset_used` | str | ❌ | Comma-separated dataset tags, e.g. `ISIC2018,HAM10000` or `n/a` |
| 9 | `model_used` | str | ✅ | Model name(s), e.g. `EfficientNet-B3`, `U-Net++`, `Swin-T` |
| 10 | `primary_metric` | str | ❌ | "Accuracy", "AUC", "Dice", "MAE-Hb g/dL", etc. |
| 11 | `metric_value` | str | ❌ | Best reported value on primary metric, e.g. `0.912`, `91.2%`, `0.85 Dice` |
| 12 | `key_contribution` | str | ✅ | ≤ 1 sentence — what is genuinely new in this paper |
| 13 | `limitations` | str | ✅ | ≤ 1 sentence — what they admit is weak / undone |
| 14 | `ideas_for_edgemed` | str | ✅ | ≤ 1 sentence — concrete hook for our project |
| 15 | `note_file` | str | ✅ | Path relative to repo root, e.g. `research-library/classification/cvpr_he_2016.md` |
| 16 | `date_added` | date | ✅ | `YYYY-MM-DD`, the day you wrote the note |
| 17 | `bibtex_key` | str | ❌ | Optional — for LaTeX later, e.g. `he2016resnet` |

## Topic → folder mapping (must match)
| `topic` | Folder | Path prefix |
|---|---|---|
| `anemia` | `research-library/anemia/` | `research-library/anemia/` |
| `classification` | `research-library/classification/` | `research-library/classification/` |
| `segmentation` | `research-library/segmentation/` | `research-library/segmentation/` |
| `transformers` | `research-library/transformers/` | `research-library/transformers/` |
| `ssl` | `research-library/ssl/` | `research-library/ssl/` |
| `graphs` | `research-library/graphs/` | `research-library/graphs/` |
| `gnn` | `research-library/gnn/` | `research-library/gnn/` |
| `xai` | `research-library/xai/` | `research-library/xai/` |
| `edge_ai` | `research-library/edge_ai/` | `research-library/edge_ai/` |

## Filename convention for paper-notes
`<venue-lower>_<firstauthor-surname>_<year>.md`

Examples:
- `cvpr_he_2016.md` (ResNet)
- `miccai_ronneberger_2015.md` (U-Net)
- `icml_chen_2020a.md` (SimCLR — disambiguate with `a/b/c` if same year)

## Distribution targets (from `phase_0.md`)
Use this as a sanity check as the CSV fills up:

| Topic | Target |
|---|---|
| classification (CNN) | 6–8 |
| segmentation (U-Net etc.) | 4–6 |
| transformers (ViT/Swin/DeiT) | 3–5 |
| ssl (SimCLR/MoCo/DINO) | 3–5 |
| anemia | 5–10 |
| gnn | 5–10 |
| graphs (superpixel) | 2–3 |
| xai (Grad-CAM/SHAP/IG) | 3–5 |
| edge_ai | 3–5 |
| **Total** | **30–50** |

## Reading order suggestion (from `research-library/*/notes.md`)
Open the topic-folder's `notes.md` first — it already lists the recommended reading order (anchor papers first, then frontier).

## Filtering tips
Open in Excel / LibreOffice / VS Code Rainbow CSV. Useful pivot views:
- `topic × year` — coverage over time
- `dataset_used` — which datasets are over- and under-used
- `metric_value` — leaderboard per topic