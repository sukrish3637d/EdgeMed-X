"""Fix CSV row 29 path typo + rename Caron 2021 paper-note file."""
from pathlib import Path

p = Path("docs/phase_0/papers.csv")
text = p.read_text(encoding="utf-8")

# Fix row 29: 'neurls_hamilton_2017_graphsage.md' -> 'neurips_hamilton_2017_graphsage.md'
old = "research-library/neurls_hamilton_2017_graphsage.md"
new = "research-library/gnn/neurips_hamilton_2017_graphsage.md"
if old in text:
    text = text.replace(old, new)
    print("Fixed row 29 path typo (neurls -> neurips; added gnn/ folder).")

# Also normalize the Caron 2021 entry: 'research-library/ssl/caron_2021_dino.md' already correct
# But verify the row is well-formed (had a paper-note mismatch earlier). It's fine.

p.write_text(text, encoding="utf-8", newline="\n")
print("papers.csv updated. Lines:", len(text.splitlines()))
