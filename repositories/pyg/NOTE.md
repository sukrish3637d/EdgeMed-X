# Repository: PyTorch Geometric (PyG)

- Type: third-party library, pip-installed.
- PyPI: `torch-geometric`
- Used in: Phase 8 (GNN baselines) + Phase 9 (hybrid GCN-LSTM) + Phase 11 (GNNExplainer).
- Why: canonical GNN library; provides GCNConv, GATConv, GINConv, NNConv + Data/Batch loaders.
- Key APIs:
  - `torch_geometric.nn.GCNConv`, `GATConv`, `GINConv`
  - `torch_geometric.data.Data`, `Batch.from_data_list`
  - `torch_geometric.nn.models.GIN`, `GAT`
  - `torch_geometric.explain.GNNExplainer`
- License: MIT.
- Edge AI note: PyG core ops are CPU/GPU; we keep them server-side (Phase 14) and emit only graph embeddings to the mobile client.
- Pin to exact version in requirements.txt (Phase 0 reproducibility).