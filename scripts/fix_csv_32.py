"""Fix two issues in papers.csv: row 29 path typo + row 32 missing title quotes."""
from pathlib import Path

p = Path("docs/phase_0/papers.csv")
text = p.read_text(encoding="utf-8")
# Fix 1: path typo
text = text.replace(
    "research-library/neurls_hamilton_2017_graphsage.md",
    "research-library/gnn/neurips_hamilton_2017_graphsage.md",
)
# Fix 2: missing quotes around title for row 32
text = text.replace(
    "32,ssl,moco_v3_contrastive_vit,An Empirical Study of Training Self-Supervised Vision Transformers (MoCo-v3)",
    '32,ssl,moco_v3_contrastive_vit,"An Empirical Study of Training Self-Supervised Vision Transformers (MoCo-v3)"',
)
p.write_text(text, encoding="utf-8", newline="\n")
print("Fixed 2 issues. Total lines:", len(text.splitlines()))
# Verify
lines = text.splitlines()
print("Line 29 check:", lines[29][:80])
print("Line 32 check:", lines[32][:80])