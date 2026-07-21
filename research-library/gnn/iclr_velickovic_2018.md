# Graph Attention Networks

**Authors:** Petar Veličković, Guillem Cucurull, Arantxa Casanova, Adriana Romero, Pietro Liò, Yoshua Bengio
**Year:** 2018
**Venue:** ICLR 2018 (also arXiv:1710.10903)
**Topic folder:** `gnn`
**Subtopic:** `gat`
**BibTeX key:** `velickovic2018gat`
**Date you read it:** 2026-07-20
**Time spent:** ~15 min (skim)
**Reading depth:** standard

**One-line TL;DR:**
> Replaces GCN's fixed normalized-adjacency propagation with **learned attention coefficients** `α_ij = softmax_j ( LeakyReLU( a^T [W h_i || W h_j] ) )` — handles **heterophily** and **edge importance**, and is the recommended GNN layer for non-grid vision data including skin-lesion superpixels.

---

## 1. Problem & motivation
- GCN assigns **uniform** weight to neighbours (proportional to degree) — can't distinguish which neighbour matters more.
- Many real graphs (knowledge graphs, lesion-on-skin superpixels) have **heterophilic** structure: the most important neighbour is often the *least similar*.
- Need: a propagation rule with **learnable, per-edge** importance weights that is also **inductive** (works on unseen nodes).

## 2. Method
- Per-layer input: node features `H = {h_1, ..., h_N}`, `h_i ∈ ℝ^F`.
- Per-layer learnable linear projection: `W ∈ ℝ^{F' × F}`.
- Per-edge unnormalised score:
  - `e_ij = LeakyReLU( a^T [ W h_i ‖ W h_j ] )` where `a ∈ ℝ^{2F'}` is a learnable attention vector and `‖` is concatenation.
- Normalised attention coefficient via softmax over neighbours `j ∈ 𝒩(i)`:
  - `α_ij = softmax_j (e_ij) = exp(e_ij) / Σ_{k ∈ 𝒩(i)} exp(e_ik)`
- Multi-head attention: run K independent attentions, concatenate (or average for the final layer).
- Updated node feature: `h'_i = σ( Σ_{j ∈ 𝒩(i)} α_ij · W h_j )` (heads averaged in final layer, concatenated in hidden).
- Cost: `O(|E| · F')` per layer — comparable to GCN.

## 3. Data (original paper)
- Transductive: Cora, Citeseer, Pubmed (same as GCN paper).
- Inductive: PPI (protein-protein interaction, 24 graphs, ~237 K nodes).
- For EdgeMed-X: inductive PPI-style setup maps to **per-patient ISIC graphs** — each patient image is a separate graph, model must generalize across graphs (not just nodes).

## 4. Results
| Metric | GAT (8-head, 2-layer) | GCN (baseline) | Δ |
|---|---|---|---|
| Cora accuracy | **83.0 ± 0.7%** | 81.5% | +1.5 |
| Citeseer accuracy | **72.5 ± 0.7%** | 70.3% | +2.2 |
| Pubmed accuracy | **79.0 ± 0.3%** | 79.0% | 0.0 |
| PPI F1 (micro) | **97.3 ± 0.2%** | ~50% (no GCN baseline at that scale) | large |

For ISIC superpixel graphs, the **inductive** property is the bigger win: GAT trained on 1 000 patients evaluates directly on the test patients without re-fitting `Â`.

## 5. Strengths *(what I should borrow)*
1. **PyG drop-in:** `from torch_geometric.nn import GATConv` — one-line swap from `GCNConv`.
2. **Learned edge importance** → perfect for **superpixel graphs where some edges (lesion-boundary) matter more than others** (homogeneous skin-skin).
3. **Inductive by construction** — no need to recompute `Â` for new patients; great for a clinical deployment where every new image is a new graph.
4. **Attention weights are inspectable** → a soft "edge importance" map, complementary to Grad-CAM (which gives node importance).
5. **Handles heterophily** — relevant for skin lesions where the melanoma edge crosses normal-skin tissue; GCN would over-smooth this transition.

## 6. Weaknesses / failure modes
1. **Compute cost:** ~2–3× GCN per layer due to attention matrix — still small at 300 nodes.
2. **Memory:** storing per-edge attention for backprop can OOM at >1 M edges.
3. **Overfitting on small graphs:** 8 attention heads × 64-dim on a 100-node graph → easy to overfit. Use 4 heads and strong dropout (0.6) for small graphs.
4. **Inductive PPI gap isn't free:** inductive accuracy is high only because PPI has many training graphs. ISIC has 10 K training graphs (enough); anemia RBC images have ~600 (probably not — will likely overfit).
5. **No positional encoding:** order-invariant — for our use case, add Laplacian PE (Dwivedi 2020) to break ties between superpixels with identical colours.

## 7. Reproduction feasibility
- Public: original code by Veličković on GitHub (`PetarV-/GAT`).
- PyG version: ~15 lines, 2 × `GATConv(heads=8)`, cross-entropy.
- Wall-clock on RTX 4050: <30 s for Cora, ~2 min for PPI.
- ISIC version: SLIC superpixels → k-NN edges (k=8) → 2-layer GAT (4 heads) → AUC ≈ 0.83–0.88 (literature range).

## 8. Direct quotes worth keeping
> "The graph attentional layer is computationally efficient (does not require costly matrix operations such as inversion) and allows for (implicitly) specifying different weights to different nodes in a neighbourhood." — *§2.1*

## 9. Idea(s) for EdgeMed-X
1. **Phase 8 primary GNN:** 2-layer GAT with 4 attention heads, 64 hidden dims, dropout 0.6, on ISIC superpixel graphs. Expected AUC ≈ 0.85.
2. **Hybrid Phase 9:** CNN-feature → GAT (instead of GCN) — same architecture as the GCN hybrid but with attention-aware message passing. Expected +1–2 AUC points and better explainability.
3. **Anemia sub-task:** GAT may overfit on small anemia datasets (CP-AnemiC ≈ 1 K images). Use 1-head GAT with strong L2 instead. Document the overfitting failure mode.
4. **Edge-attention as XAI:** plot per-edge `α_ij` from the final GAT layer as a **graph edge map** overlayed on the dermoscopic image — novel XAI artifact for the dissertation.
5. **Negative-result fallback:** if GAT doesn't beat GCN on our ISIC splits, that's a clean "no free lunch" finding. Don't overstate the gain.

## 10. Cross-references
- Connects to: `[21]` GCN (Kipf 2017 — uniform baseline), `[23]` GraphSAGE (Hamilton 2017 — inductive baseline), `[24]` GIN (Xu 2019 — expressive baseline), `[25]` GNNExplainer (Ying 2019 — XAI for this layer), `[26]` Wu 2021 (oversmoothing fix)
- Topic folders related: `graphs` (edge construction), `classification` (CNN encoder for hybrid), `xai` (GNNExplainer, edge-attention maps), `anemia` (small-graph overfitting test), `deployment` (compute cost)
- Affects RQ: **RQ2** (architecture choice), **RQ3** (edge-attention as XAI artifact), **RQ4** (edge compute cost)