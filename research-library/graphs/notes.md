# Graph Construction — Research Library

> Phase -1 topic scaffold for **Phase 7 (image-to-graph conversion)** literature.

## Reading order
1. Achanta 2012 — *SLIC Superpixels Compared to State-of-the-Art Superpixel Methods* — the de-facto default.
2. Felzenszwalb 2004 — *Efficient Graph-Based Image Segmentation*.
3. Berg 2005 — *STRING: a database of known and predicted protein–protein interactions* (inspiration, not direct use).
4. Xia 2014 — *Graph Construction from Images* — review of medical superpixel-graph methods.
5. Ankri 2020 — *Superpixels and Graph Neural Networks for Skin Lesion Classification* — closest paper to ours.

## Phase 7 plan
- Use `skimage.segmentation.slic` with compactness 10, n_segments 200.
- Each superpixel → node.
- Node features = mean (RGB, L\*a\*b\*), GLCM contrast/homogeneity/correlation/energy, superpixel area.
- Edges = 8-neighbour adjacency on the superpixel grid + 5 nearest superpixel-radius neighbours.

## Status

_(filled by Phase 0)_