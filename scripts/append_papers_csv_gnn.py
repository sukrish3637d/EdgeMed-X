"""Append rows 20 (GCN) and 21 (GAT) for commit 7."""
from pathlib import Path

p = Path("docs/phase_0/papers.csv")
rows = [
    '20,gnn,gcn,"Semi-Supervised Classification with Graph Convolutional Networks","Kipf, Welling",2017,ICLR,Cora / Citeseer / Pubmed / NELL,2-layer GCN,Node accuracy,81.5% (Cora),"Propagation rule: H'' = sigma( A_hat * H * W ) where A_hat = D^(-1/2) (A+I) D^(-1/2); first-order Chebyshev approx of spectral graph conv; transductive only","Oversmoothing beyond 3 layers; static graph; transductive only; heterophily blind; no edge features","RQ2 baseline GNN layer for Phase 8 ISIC superpixel graphs; one-line PyG drop-in",research-library/gnn/iclr_kipf_2017.md,2026-07-20,kipf2017gcn',
    '21,gnn,gat,"Graph Attention Networks","Veličković, Cucurull, Casanova, Romero, Liò, Bengio",2018,ICLR,Cora / Citeseer / Pubmed (transductive) + PPI (inductive),2-layer GAT 8-head,Node / graph accuracy,F1 97.3% (PPI),"Per-edge learned attention alpha_ij = softmax_j ( LeakyReLU( a^T [W h_i || W h_j] ) ); multi-head concat/avg; inductive by construction","2-3x compute vs GCN; memory scales with edges; overfits small graphs; order-invariant without PE","RQ2 primary GNN layer for Phase 8 + hybrid Phase 9; edge-attention XAI artifact for Phase 11",research-library/gnn/iclr_velickovic_2018.md,2026-07-20,velickovic2018gat',
]
with p.open("a", encoding="utf-8", newline="\n") as f:
    for r in rows:
        f.write(r + "\n")
print(f"Appended {len(rows)} rows -> {p}")
lines = p.read_text(encoding="utf-8").splitlines()
print(f"Total lines now: {len(lines)}")
print("Last 2:")
for line in lines[-2:]:
    print("  ", line[:120], "...")