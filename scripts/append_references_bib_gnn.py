"""Append GCN + GAT BibTeX entries (commit 7)."""
from pathlib import Path

p = Path("docs/phase_0/references.bib")
entries = """
@inproceedings{kipf2017gcn,
  title     = {Semi-Supervised Classification with Graph Convolutional Networks},
  author    = {Kipf, Thomas N. and Welling, Max},
  booktitle = {International Conference on Learning Representations (ICLR)},
  year      = {2017},
  url       = {https://arxiv.org/abs/1609.02907},
  note      = {Also arXiv:1609.02907; foundational GCN; first-order Chebyshev approximation of spectral graph convolution; Phase 8 baseline}
}

@inproceedings{velickovic2018gat,
  title     = {Graph Attention Networks},
  author    = {Veli{\v{c}}kovi{\'c}, Petar and Cucurull, Guillem and Casanova, Arantxa and Romero, Adriana and Li{\`o}, Pietro and Bengio, Yoshua},
  booktitle = {International Conference on Learning Representations (ICLR)},
  year      = {2018},
  url       = {https://arxiv.org/abs/1710.10903},
  note      = {Also arXiv:1710.10903; learned per-edge attention; inductive; Phase 8 primary GNN + hybrid Phase 9}
}
""".strip() + "\n"

with p.open("a", encoding="utf-8", newline="\n") as f:
    f.write("\n" + entries)

text = p.read_text(encoding="utf-8")
lines = text.splitlines()
print(f"Total lines now: {len(lines)}")
print(f"Total @ entries: {sum(1 for ln in lines if ln.startswith('@'))}")
print("Last 14 lines:")
for ln in lines[-14:]:
    print("  ", ln)