# Graph Neural Networks — Research Library

> Phase -1 topic scaffold for **Phase 8 (GNN)** + **Phase 9 (Hybrid GNN-LSTM)** literature.

## Reading order
1. Kipf 2017 — *Semi-Supervised Classification with GCN*.
2. Hamilton 2017 — *Inductive Representation Learning with GraphSAGE*.
3. Veličković 2018 — *Graph Attention Networks (GAT)*.
4. Xu 2019 — *How Powerful are Graph Neural Networks?* (GIN).
5. Ying 2019 — *GNNExplainer*.
6. Wu 2021 — *Demystifying Oversmoothing in GNNs*.

## Key concepts
- **Message passing** — node features aggregated from neighbours.
- **Heterophily** — nodes connect to dissimilar neighbours (skin lesions on dermoscopy).
- **Oversmoothing** — GNN depth collapses node features; addressed via residual + PairNorm.
- **Positional encodings** — Laplacian eigenvectors, random-walk structural encoding.

## For Phase 9 (hybrid)
- Search: "graph lstm medical image"
- Look for: GCN-LSTM, Graph-Conv-LSTM, ASTGNN.
- Most medical papers stop at GAT — leaving us room.

## Status

_(filled by Phase 0)_