# Edge AI — Research Library

> Phase -1 topic scaffold for **Phase 14 (quantization, pruning, ONNX, TFLite)** literature.

## Reading order
1. Howard 2017 — *MobileNets* (P24) — **canonical mobile backbone** (depthwise-separable convs). Read first to understand *what* is being quantised in steps 2–5.
2. Jacob 2018 — *Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference*.
3. Krishnamoorthi 2018 — *Quantizing deep convolutional networks for efficient inference: a whitepaper*.
4. Han 2016 — *Deep Compression* — pruning + quantization + Huffman.
5. Hinton 2015 — *Distilling the Knowledge in a Neural Network*.
6. Sanh 2019 — *DistilBERT* (transferable recipe).
7. ONNX runtime paper 2019 — *ONNX: Open Neural Network Exchange*.

## Phase 14 plan
- Start from Phase 10 trained model.
- ONNX export → verify numerical parity.
- Apply post-training static quantization (INT8) via Olive.
- Optionally fine-tune QAT for 1 epoch.
- Convert to TFLite via ONNX → TF → TFLite, or directly via PyTorch → ONNX → TFLite (tf-onnx + onnx2tf).
- Measure size, latency (CPU/GPU/mobile), and accuracy drop.

## Status

**2026-07-22 — edge_ai track opens.**

- 1 paper-note added: `research-library/edge_ai/arxiv_howard_2017_mobilenets.md` — Howard et al. 2017 *MobileNets* (arXiv:1704.04861). Depthwise-separable convs (depthwise + 1×1 pointwise) give ~9× fewer FLOPs than VGG-16 at small accuracy loss; width multiplier α + resolution multiplier ρ are the two knobs. Canonical mobile backbone for every later edge-AI work — read first before the quantization papers below.
- `docs/phase_0/papers.csv` now has 25 rows (paper_id 24 = this entry); `references.bib` has 25 entries.
- **This closes the only "Open" known-issue in `PHASE_0_PROGRESS.md`** (edge-AI / TFLite-deployment papers — now ≥ 1, with ≥ 1 more to follow in Steps 4–5 to satisfy the M5 ≥ 2 threshold).
- Still needed for M5 gate: add ≥ 1 more edge-AI paper-note covering either INT8 QAT (Jacob 2018) or pruning (Han 2016) — planned for Step 4.
