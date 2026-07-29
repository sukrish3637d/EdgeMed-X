# How Powerful are Graph Neural Networks? (GIN)

> **Paper:** Xu, Hu, Leskovec, Jegelka. "How Powerful are Graph Neural Networks?" *ICLR 2019 (arXiv:1810.00826)*. URL: <https://arxiv.org/abs/1810.00826>
> **Status:** ✅ Read 2026-07-25
> **Topic:** gnn / expressiveness / WL-test / graph isomorphism
> **BibTeX key:** `xu2019gin`
> **Why it matters:** GIN is the **provably-most-expressive GNN architecture** under the neighborhood-aggregation framework — it distinguishes graphs that GCN (P13) and GraphSAGE-mean (P28) provably cannot. EdgeMed-X Phase-9 RQ3 (superpixel-graph branch) needs the upper bound on what a GNN *can* learn, even if the practical gain over GraphSAGE on small labeled fractions is small.

## One-line TL;DR
The paper shows that the expressiveness of neighborhood-aggregation GNNs is **at most** that of the **Weisfeiler-Leman (WL) graph-isomorphism test**, and that the GIN aggregator (`MLP(Σ h_{neighbor}) + ε · h_v`) achieves this upper bound. GCN and GraphSAGE-mean are *less* expressive because they use a *mean* aggregator, which loses information about the *degree* of the node's neighborhood.

## Why it matters for EdgeMed-X
- **RQ3 (superpixel-graph branch):** the SLIC+k-NN superpixel graph is a *non-regular* graph — node degree varies a lot. Mean aggregation throws away degree information; GIN's sum aggregation preserves it. In theory, GIN should give the strongest RQ3 baseline.
- **Phase 9 (RQ3 implementation):** add `torch_geometric.nn.GINConv` alongside GCN, GAT, and GraphSAGE — completes the 4-layer x 3-k-density sweep promised in §3.
- **Bridging practice and theory:** the RQ3 ablation can explicitly check whether the *theoretically stronger* GIN also gives stronger empirical AUC on the lesion-tile graph — a nice (negative-or-positive) result either way.

## Method in 60 seconds
- **Aggregator:** `h_v' = MLP( (1 + ε) · h_v + Σ_{u ∈ N(v)} h_u )`. `ε` is a learnable scalar (or 0).
- **MLP, not linear:** the paper proves that the MLP is essential — a linear projection cannot reach WL-expressiveness.
- **Readout:** sum the node embeddings at each layer, then concatenate across layers — gives a graph-level feature.
- **WL bound:** any neighborhood-aggregation GNN can be simulated by a WL-style iteration; the converse is true only for GIN (with MLP).

## Key numbers (approximate — verify against the paper)
| Dataset | GCN | GraphSAGE-mean | GIN |
|---|---|---|---|
| MUTAG (acc) | 85.6 +/- 7.0 | 85.1 +/- 7.6 | 89.4 +/- 5.6 |
| PROTEINS (acc) | 76.0 +/- 3.2 | 75.9 +/- 3.2 | 76.8 +/- 2.8 |
| IMDB-B (acc) | 74.0 +/- 4.0 | 72.3 +/- 5.3 | 75.1 +/- 5.1 |
| REDDIT-B (acc) | 89.9 +/- 1.9 | — | 92.4 +/- 2.5 |
| COLLAB (acc) | 79.0 +/- 1.8 | 80.9 +/- 1.0 | 80.2 +/- 1.9 |

GIN wins or ties on most standard benchmarks — consistent with the theoretical upper-bound result.

## How to integrate into EdgeMed-X
- **Phase 9 (RQ3):** add `torch_geometric.nn.GINConv` as the 4th GNN option. The k-NN graph construction is unchanged from the GCN / GAT / GraphSAGE cells.
- **Phase 9 ablation:** RQ3 ablation grid becomes `(GCN, GAT, GraphSAGE-mean, GIN) x (superpixel-k in {25, 50, 100}) x (layer-depth in {2, 3, 4})` — 36 cells. Manageable if the SLIC superpixel graph is cached.
- **GIN eps parameter:** leave it learnable (default) — small but consistent gain.

## Code pointers
- PyG: `torch_geometric.nn.GINConv(nn=MLP(in, hidden, out), eps=...)`
- `torch_geometric.nn.readout.global_add_pool` for the sum-readout.
- Original code: <https://github.com/weihua916/powerful-gnns>

## Limitations / open questions
- WL bound is for **anonymous** node features — if the SLIC superpixel features (RGB histograms) are very informative, GIN's *theoretical* advantage over GraphSAGE-mean may not translate.
- GIN's MLP aggregator is slower than GraphSAGE-mean's vectorised mean; budget for this in Phase-9 runtime estimates.
- GIN's edge features are not first-class — if we want edge features (e.g. inter-tile colour-difference), use `GINEConv` instead.

## Citation
```bibtex
@inproceedings{xu2019gin,
  title    = {How Powerful are Graph Neural Networks?},
  author   = {Xu, Keyulu and Hu, Weihua and Leskovec, Jure and Jegelka, Stefanie},
  booktitle= {ICLR},
  year     = {2019},
  url      = {https://arxiv.org/abs/1810.00826},
  note     = {arXiv:1810.00826; provably-maximum-expressive neighborhood-aggregation GNN; P32 for the RQ3 superpixel-graph sweep}
}