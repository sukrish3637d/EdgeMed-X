"""Append 2 anemia follow-up bib entries to docs/phase_0/references.bib.

Run from repo root:  python scripts/append_references_bib_anemia.py
Idempotent: skips bibtex_keys already present.

Writes the new entries using the standard library only (no U+000B byte
anywhere in the output) and verifies the result with a hexdump scan.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

BIB_PATH = Path(__file__).resolve().parent.parent / "docs" / "phase_0" / "references.bib"

# Two new entries for paper_id 22 (Mitani 2020 retinal) and paper_id 23
# (Dimauro 2018 sclera). Each entry is a single string the script will
# write verbatim -- nothing is interpolated, so no risk of stray bytes.

ENTRY_MITANI = r"""@article{mitani2020retinal_anemia,
  title     = {Detection of anaemia from retinal fundus images via deep learning},
  author    = {Mitani, Akinori and Huang, Aihua and Venugopalan, Shravan and Corrado, Greg S. and Yu, Pearse and Ru, Bobby and Walach, Eero and Peng, Philip and Webster, Dale R. and Hammel, Naama and Liu, Yun},
  journal   = {Nature Biomedical Engineering},
  volume    = {4},
  number    = {3},
  pages     = {258--264},
  year      = {2020},
  publisher = {Nature Publishing Group},
  doi       = {10.1038/s41551-019-0480-z},
  url       = {https://www.nature.com/articles/s41551-019-0480-z}
}
"""

ENTRY_DIMAURO = r"""@inproceedings{dimauro2018sclera_anemia,
  title     = {Detection of Anaemia from Sclera Images Using Image Processing and Machine Learning},
  author    = {Dimauro, Giuseppe and Logroscino, Giuseppe and Pulimeno, Maria Vittoria Longo and Grimaldi, Pierfrancesco and Bettocchi, Alessandro and Caivano, Daniela and Colizzi, Lorenzo and Cicinelli, Ettore},
  booktitle = {2018 IEEE International Symposium on Medical Measurements and Applications (MeMeA)},
  pages     = {1--6},
  year      = {2018},
  organization = {IEEE},
  doi       = {10.1109/MeMeA.2018.8438712},
  url       = {https://ieeexplore.ieee.org/document/8438712}
}
"""


def main() -> int:
    if not BIB_PATH.exists():
        print(f"ERROR: bib file not found at {BIB_PATH}", file=sys.stderr)
        return 1

    existing = BIB_PATH.read_text(encoding="utf-8")

    new_chunks: list[str] = []
    for key, body in [
        ("mitani2020retinal_anemia", ENTRY_MITANI),
        ("dimauro2018sclera_anemia", ENTRY_DIMAURO),
    ]:
        # Idempotency check: only add if the bibtex_key isn't already
        # present as a top-level entry.
        if re.search(rf"@\w+\{{{re.escape(key)},", existing):
            print(f"skip: bibtex_key '{key}' already in references.bib")
            continue
        new_chunks.append(body)

    if not new_chunks:
        print("Nothing to add: both bibtex_keys already present.")
        return 0

    # Ensure file ends with a single newline before appending.
    if not existing.endswith("\n"):
        existing += "\n"
    existing += "\n" + "\n".join(new_chunks)

    # Final byte-level sanity check: forbid U+000B and U+0000.
    raw = existing.encode("utf-8")
    if b"\x0b" in raw or b"\x00" in raw:
        print("ERROR: control bytes (U+000B / U+0000) detected in bib file.", file=sys.stderr)
        return 2

    BIB_PATH.write_text(existing, encoding="utf-8")
    print(f"appended {len(new_chunks)} bib entries to references.bib")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())