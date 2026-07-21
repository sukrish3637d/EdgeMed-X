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

## Status (Phase 0 progress)

- [x] GCN paper-note (`iclr_kipf_2017.md`) — 2026-07-20
- [x] GAT paper-note (`iclr_velickovic_2018.md`) — 2026-07-20
- [ ] GraphSAGE, GIN, GNNExplainer, Wu 2021 oversmoothing paper-notes

**GNN coverage for RQ2/Phase 8:** GCN ✅ (transductive baseline), GAT ✅ (inductive + attention primary) — **2 of 6 planned**. The two foundational conv layers needed for the Phase 8 baseline and the Phase 9 hybrid are now covered; the remaining four (SAGE, GIN, GNNExplainer, oversmoothing) feed Phase 11 XAI and are non-blocking.
