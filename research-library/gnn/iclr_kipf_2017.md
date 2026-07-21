# Semi-Supervised Classification with Graph Convolutional Networks

**Authors:** Thomas N. Kipf, Max Welling
**Year:** 2017
**Venue:** ICLR 2017 (also arXiv:1609.02907)
**Topic folder:** `gnn`
**Subtopic:** `gcn`
**BibTeX key:** `kipf2017gcn`
**Date you read it:** 2026-07-20
**Time spent:** ~15 min (skim)
**Reading depth:** standard

**One-line TL;DR:**
> Introduces the **Graph Convolutional Network (GCN)** — a first-order approximation of spectral graph convolutions; the de-facto baseline GNN layer used in essentially every downstream architecture including skin-lesion models.

---

## 1. Problem & motivation
- Standard CNNs operate on **grid-structured** data (images, audio). Many real-world signals live on **graphs** (citation networks, molecules, social networks, dermoscopic superpixels).
- Prior spectral approaches (Defferrard 2016, Bruna 2014) are expensive (`O(n²)` per layer) and over-parameterised.
- Need: a **simple, scalable, transductive** graph-conv layer that beats label-propagation baselines on citation networks (Cora, Citeseer, Pubmed).

## 2. Method
- Approximate spectral convolution with a first-order Chebyshev expansion:
  - **Propagation rule:** `H' = σ( Â · H · W )`
  - where `Â = D̃^(-1/2) (A + I) D̃^(-1/2)` is the symmetric-normalized adjacency with self-loops.
- 2-layer GCN used in semi-supervised node classification:
  - `Z = softmax( Â · ReLU( Â · X · W₀ ) · W₁ )`
- Trained with cross-entropy on **only the labelled nodes** (transductive) — labels propagate via the adjacency.
- Parameters per layer: `O(F · F')` — independent of graph size `n` → scales to large graphs.

## 3. Data (original paper)
| Dataset | Nodes | Edges | Classes |
|---|---|---|---|
| Cora | 2,708 | 5,429 | 7 |
| Citeseer | 3,327 | 4,732 | 6 |
| Pubmed | 19,717 | 44,338 | 3 |
| NELL | 65,755 | 266,999 | 210 |

For EdgeMed-X, the equivalent is the **ISIC superpixel graph** (constructed via SLIC on the dermoscopic image), where each superpixel is a node and edges connect spatial neighbours.

## 4. Results
| Metric | GCN (2-layer) | Best prior | Δ |
|---|---|---|---|
| Cora accuracy | **81.5%** | DeepWalk 67.2% | +14.3 |
| Citeseer accuracy | **70.3%** | Planetoid 64.7% | +5.6 |
| Pubmed accuracy | **79.0%** | Planetoid 75.7% | +3.3 |
| NELL accuracy | **66.0%** | 61.9% | +4.1 |
| Parameters (Cora) | ~22 K | Planetoid ~3 M | 100× smaller |

For Phase 8 we won't see this exact gain (ISIC is not a citation graph), but the relative ordering of **GCN < GAT < GIN** typically holds on skin-lesion superpixel graphs.

## 5. Strengths *(what I should borrow)*
1. **PyG drop-in:** `from torch_geometric.nn import GCNConv` — identical API to all other PyG convs; we can swap convs without changing the rest of the pipeline.
2. **Cheap and robust:** 2-layer GCN with 64 hidden dims trains on Cora in <1 s on a laptop GPU.
3. **Acts as a baseline GNN** for Phase 8: any new architecture we propose should at least match a vanilla GCN.
4. **Conceptually clean** — the propagation rule `H' = Â H W` is one line; defensible as "a learnable label-propagation smoother".
5. **Maps cleanly to skin lesions:** treat superpixels as nodes, edge weights from color / texture similarity → GCN is the natural first baseline.

## 6. Weaknesses / failure modes
1. **Transductive only** in the original paper — can't generalize to new nodes without retraining. (GraphSAGE 2017 fixes this.)
2. **Oversmoothing:** depth > 3 layers causes all node features to converge to the same value → accuracy collapses. Use residual + PairNorm (the latter per Wu 2021 in our reading list).
3. **Heterophily blind:** GCN assumes connected nodes have similar labels. On skin lesions where melanoma regions touch normal skin, this assumption breaks → GAT/GIN may do better.
4. **Static graph:** `Â` is fixed at the start of training. Dynamic or temporal graphs need re-computation.
5. **No edge features:** the original propagation only uses the **presence** of edges. Multi-modal edge features (color diff, distance) are silently dropped unless we augment the propagation rule.

## 7. Reproduction feasibility
- Public: original code by Kipf on GitHub (`tkipf/gcn`).
- PyG version: ~20 lines — node features `x`, edge_index, 2 × `GCNConv`, cross-entropy on train mask.
- Wall-clock on RTX 4050: <10 s for Cora (≈3 K nodes), <60 s for Pubmed (≈20 K nodes).
- ISIC version: SLIC → adjacency (k-nearest in RGB-XY space) → 2-layer GCN → AUC ≈ 0.80–0.85 (literature range).

## 8. Direct quotes worth keeping
> "We present a scalable approach for semi-supervised learning on graph-structured data that is based on an efficient variant of convolutional neural networks which operate directly on graphs." — *§1 Introduction*

## 9. Idea(s) for EdgeMed-X
1. **Phase 8 baseline:** vanilla 2-layer GCN on ISIC superpixel graphs (SLIC segments, k=300). Expected ISIC AUC ≈ 0.80. Document the gap to ResNet-50 (~0.92) honestly — GCNs are not magic on vision.
2. **Hybrid Phase 9:** feed ResNet-50 per-superpixel embeddings into the GCN layer (replace the random-init `X`) → "CNN-as-feature-extractor + GCN-as-refiner" pipeline. This is a publishable architecture.
3. **Edge case:** if GCN matches ResNet-50, we report the result neutrally (negative result). If GCN underperforms, that's also fine — the GNN value is in the **explainability**, not classification accuracy.
4. **Edge-budget angle:** GCN with 300 nodes and 64-dim features is <1 ms on Raspberry Pi 4 — viable for the 100 ms edge budget.
5. **Failure-mode pairing with XAI:** GCNExplainer on the GCN layer directly visualises which superpixels drive the prediction → pairs cleanly with Grad-CAM on the CNN branch for hybrid explainability.

## 10. Cross-references
- Connects to: `[22]` GAT (Veličković 2018 — attention variant), `[24]` GIN (Xu 2019 — expressive variant), `[25]` GNNExplainer (Ying 2019 — XAI for this layer), `[26]` Wu 2021 (oversmoothing fix), `[7]`/`[8]` ISIC superpixel graphs (data input)
- Topic folders related: `graphs` (construction of `Â`), `classification` (CNN-encoder backbone), `xai` (GNNExplainer), `deployment` (small-graph edge cost)
- Affects RQ: **RQ2** (architecture novelty), **RQ3** (explainability — hybrid pipeline), **RQ4** (edge runtime)