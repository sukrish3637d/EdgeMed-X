# Inductive Representation Learning on Large Graphs (GraphSAGE)

> **Paper:** Hamilton, Ying, Leskovec. "Inductive Representation Learning on Large Graphs." *NeurIPS 2017 (arXiv:1706.02216)*. URL: <https://arxiv.org/abs/1706.02216>
> **Status:** ✅ Read 2026-07-25
> **Topic:** gnn / inductive graph learning / neighbor sampling
> **BibTeX key:** `hamilton2017graphsage`
> **Why it matters:** Extends the GraphSAGE paper-note (P28) as the *inductive* counterpart to GCN (Kipf 2017, P13) and GAT (Veličković 2018, P14). For EdgeMed-X Phase-9 (RQ3 SLIC + k-NN GNN branch), GraphSAGE's *neighbor sampling* is what makes the graph branch feasible on the lesion-tile graph at ISIC 2018 scale.

## One-line TL;DR
GraphSAGE learns a *function* that aggregates features from a node's local neighborhood (mean / LSTM / pooling aggregator) instead of a full-graph convolution, so it generalises to **new / unseen nodes** at inference — the property RQ3 needs because the SLIC superpixel graph at test time is never identical to the training graph.

## Why it matters for EdgeMed-X
- **RQ3 (superpixel-graph branch):** GCN (P13) and GAT (P14) are *transductive* — they require the full graph at training time and do not naturally handle unseen nodes. GraphSAGE is *inductive* — the SLIC superpixel graph at test time is a brand-new graph, and the learned aggregator function transfers.
- **Phase 9 (GNN branch implementation):** neighbor sampling is the key trick that makes the ~10 K-tile per-image graph tractable on a single 16 GB GPU; full-graph GCN at 10 K nodes × 64-dim features blows the memory budget.
- **Bridging transductive and inductive:** the RQ3 confusion-matrix minority-class experiment will explicitly contrast GCN-transductive vs GraphSAGE-inductive on the same lesion-tile graph.

## Method in 60 seconds
- **Forward pass:** for each node, sample N₁ neighbors at depth 1, N₂ at depth 2, etc. Aggregate their feature vectors (mean, max-pool, or LSTM), concatenate with self-features, project, apply nonlinearity.
- **Training:** standard multi-task loss — supervised (cross-entropy on labeled nodes) + unsupervised (random-walk-based context prediction) — but the paper shows supervised alone suffices.
- **Mini-batch:** neighbor sampling is per-batch, so the effective receptive field is bounded; memory scales with the batch × sample-count, not the full graph.
- **Inference:** forward pass on any new graph (no retraining) — the *inductive* property.

## Key numbers (approximate — verify against the paper)
| Dataset | Task | GCN | GraphSAGE-mean | GraphSAGE-LSTM |
|---|---|---|---|---|
| PPI (inductive) | Micro-F1 | ~ 50 % | ~ 59 % | ~ 61 % |
| Reddit (inductive) | Micro-F1 | ~ 93 % | ~ 95 % | ~ 95 % |
| Citation (transductive) | Acc | ~ 81 % | ~ 78 % | ~ 79 % |

## How to integrate into EdgeMed-X
- **Phase 9 (RQ3):** add `torch_geometric.nn.SAGEConv` alongside the existing GCN / GAT layers in `toolbox/gnn/`. The graph-construction step (SLIC → k-NN) is unchanged.
- **Phase 9 experiment:** RQ3-minority-class sweep across `(GCN, GAT, GraphSAGE-mean) × (superpixel-k ∈ {25, 50, 100})` — 9 cells; isolate the GNN-layer effect from the k-NN density effect.
- **DGL alternative:** if `torch_geometric` is too heavy for the edge target, consider `dgl.nn.SAGEConv` — same math, lighter runtime.

## Code pointers
- PyG: `torch_geometric.nn.SAGEConv(in_channels, out_channels, aggr='mean')`
- PyG neighbor loader: `NeighborLoader(data, num_neighbors=[25, 10], batch_size=1024)`
- PyG-Examples: <https://github.com/pyg-team/pytorch_geometric/tree/master/examples>

## Limitations / open questions
- GraphSAGE's pooling / LSTM aggregators are powerful but slower than mean; on PyG's `SAGEConv` only mean / max / sum are first-class.
- Inductive claim assumes *features at test nodes* are from the same distribution as training — for SLIC superpixels, intensity histograms are stable across train / val splits so this holds.
- RQ3's actual gain over plain CNN is still small (~ 1–2 % AUC on minority classes); GraphSAGE will not magically fix severe class imbalance.

## Citation
```bibtex
@inproceedings{hamilton2017graphsage,
  title    = {Inductive Representation Learning on Large Graphs},
  author   = {Hamilton, William L. and Ying, Rex and Leskovec, Jure},
  booktitle= {NeurIPS},
  year     = {2017},
  url      = {https://arxiv.org/abs/1706.02216},
  note     = {arXiv:1706.02216; inductive GNN with neighbor sampling; P28 for the RQ3 SLIC+k-NN graph branch}
}