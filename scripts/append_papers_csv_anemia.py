"""Append 2 anemia follow-up papers to docs/phase_0/papers.csv.

Run from repo root:  python scripts/append_papers_csv_anemia.py
Idempotent: skips rows whose paper_id is already present.
"""
from __future__ import annotations

import csv
import sys
from pathlib import Path

CSV_PATH = Path(__file__).resolve().parent.parent / "docs" / "phase_0" / "papers.csv"

# Two new rows: paper_id 22 (Mitani 2020 retinal), 23 (Dimauro 2018 sclera).
# All fields chosen to match the surrounding rows in the file.
NEW_ROWS = [
    {
        "paper_id": "22",
        "topic": "anemia",
        "subtopic": "retinal_fundus_dl_anemia",
        "title": "Detection of anaemia from retinal fundus images via deep learning",
        "authors": "Mitani, Huang, Venugopalan, Corrado, Yu, Ru, Walach, Peng, Webster, Hammel, Liu",
        "year": "2020",
        "venue": "Nature Biomedical Engineering",
        "dataset_used": "UK Biobank + EyePACS (both application-only)",
        "model_used": "Inception-v3 (multi-task: cls + Hb regression)",
        "primary_metric": "AUROC (anemia)",
        "metric_value": "0.88",
        "key_contribution": (
            "Multi-task CNN predicts anemia status (AUROC ~0.88) and "
            "Hb concentration (MAE ~0.67 g/dL) from retinal fundus "
            "photographs using UK Biobank training and external EyePACS "
            "validation; anchors the non-invasive-camera framing shared "
            "with CP-AnemiC (paper_id 8)."
        ),
        "limitations": (
            "UK Biobank + EyePACS both application-only (data access "
            "soft-blocks reproduction); cohort skews older non-anaemic "
            "diabetic populations (transfer to children / South-Asian "
            "untested); Hb MAE ~0.67 g/dL is borderline clinical; no "
            "attention-map analysis in the main paper."
        ),
        "ideas_for_edgemed": (
            "Add retinal-fi to the Phase 3 modality sweep as a comparator "
            "even if we cannot retrain; reuse Hb MAE 0.67 g/dL as a "
            "regression ceiling benchmark; reuse Grad-CAM++ (toolbox/xai/) "
            "on a future retinal backbone to fill the XAI gap (RQ4)."
        ),
        "note_file": "research-library/anemia/natbiomedeng_mitani_2020.md",
        "date_added": "2026-07-22",
        "bibtex_key": "mitani2020retinal_anemia",
    },
    {
        "paper_id": "23",
        "topic": "anemia",
        "subtopic": "sclera_image_colorimetry_anemia",
        "title": "Detection of Anaemia from Sclera Images Using Image Processing and Machine Learning",
        "authors": "Dimauro, Logroscino, Pulimeno, Grimaldi, Bettocchi, Caivano, Colizzi, Cicinelli",
        "year": "2018",
        "venue": "IEEE MeMeA (Medical Measurements and Applications)",
        "dataset_used": "internal cohort n~50 (private; not released)",
        "model_used": "RBF-SVM over Lab-colour b* channel + heterogeneity stats",
        "primary_metric": "Pearson r (Hb)",
        "metric_value": "0.75",
        "key_contribution": (
            "Establishes the colour-proxy idea underlying all later "
            "smartphone-anemia work: sclera b* channel in Lab colour "
            "space correlates with lab-measured Hb (r ~0.75, MAE ~1.1 "
            "g/dL) via smartphone photo + classical ML pipeline."
        ),
        "limitations": (
            "Small cohort (n~50) single-site; manual sclera ROI not "
            "scalable; no public dataset or code release; colour "
            "differences confounded by melanin in dark-skinned subjects."
        ),
        "ideas_for_edgemed": (
            "Implement as toolbox/anemia/sclera_baseline.py to anchor "
            "the Phase 3 'DL vs classical CV' comparison; treat r~0.75 "
            "/ MAE 1.1 g/dL as the public-quoted floor our DL baseline "
            "should beat; reuse the sclera ROI detector as an SSL "
            "pretext task for Phase 2."
        ),
        "note_file": "research-library/anemia/ieeemeas_dimauro_2018.md",
        "date_added": "2026-07-22",
        "bibtex_key": "dimauro2018sclera_anemia",
    },
]


def main() -> int:
    if not CSV_PATH.exists():
        print(f"ERROR: CSV not found at {CSV_PATH}", file=sys.stderr)
        return 1

    with CSV_PATH.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames
        existing_ids = {row["paper_id"] for row in reader}

    to_add = [r for r in NEW_ROWS if r["paper_id"] not in existing_ids]
    if not to_add:
        print("Nothing to add: all anemia paper_ids already present.")
        return 0

    # Use csv.QUOTE_MINIMAL so any field containing commas / quotes is
    # auto-quoted, matching the style of the surrounding rows.
    with CSV_PATH.open("a", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(
            f,
            fieldnames=fieldnames,
            quoting=csv.QUOTE_MINIMAL,
            lineterminator="\n",
        )
        for row in to_add:
            writer.writerow(row)
            print(f"appended paper_id={row['paper_id']} bibtex_key={row['bibtex_key']}")

    # Quick sanity check: re-read, count rows, ensure no control bytes.
    raw = CSV_PATH.read_bytes()
    if b"\x0b" in raw or b"\x00" in raw:
        print("ERROR: control bytes detected in CSV after append.", file=sys.stderr)
        return 2

    with CSV_PATH.open("r", encoding="utf-8", newline="") as f:
        final_rows = sum(1 for _ in csv.DictReader(f))
    print(f"papers.csv now has {final_rows} data rows.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())