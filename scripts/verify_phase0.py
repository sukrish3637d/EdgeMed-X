"""Verify Phase 0 state - count papers, check files, summarize."""
import csv
import os
import re
from pathlib import Path
from collections import Counter

repo = Path(".")
csv_path = repo / "docs" / "phase_0" / "papers.csv"
notes_root = repo / "research-library"
bib_path = repo / "docs" / "phase_0" / "references.bib"

# Read CSV
rows = list(csv.DictReader(csv_path.open(encoding="utf-8")))
print(f"Total papers in CSV: {len(rows)}")
print(f"By topic: {dict(Counter(r['topic'] for r in rows))}")

# Check all note_file references exist
missing = []
for r in rows:
    nf = r["note_file"]
    p = repo / nf
    if not p.exists():
        missing.append((r["paper_id"], r["bibtex_key"], nf))
print(f"Missing note files: {len(missing)}")
for m in missing:
    print(f"  paper_id={m[0]} key={m[1]} path={m[2]}")

# Bib check
bib_text = bib_path.read_text(encoding="utf-8")
bib_keys_in_bib = [m.group(1) for m in re.finditer(r"@\w+\{([^,]+),", bib_text)]
print(f"Total bib entries: {len(bib_keys_in_bib)}")

csv_keys = [r["bibtex_key"] for r in rows]
missing_in_bib = [k for k in csv_keys if k not in bib_keys_in_bib]
print(f"Bib keys in CSV but not in bib file: {missing_in_bib}")

# Count paper-notes on disk (normalize paths to POSIX-style for comparison)
paper_notes = []
for d in notes_root.iterdir():
    if d.is_dir():
        for f in d.iterdir():
            if f.is_file() and f.suffix == ".md" and f.name != "notes.md":
                rel = str(f.relative_to(repo)).replace(os.sep, "/")
                paper_notes.append(rel)
print(f"Paper-note files on disk: {len(paper_notes)}")
csv_note_paths = [r["note_file"].replace(os.sep, "/") for r in rows]
extra = [n for n in paper_notes if n not in csv_note_paths]
print(f"On disk but not referenced in CSV: {extra}")
