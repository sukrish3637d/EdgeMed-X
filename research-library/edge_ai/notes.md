# Edge AI — Research Library

> Phase -1 topic scaffold for **Phase 14 (quantization, pruning, ONNX, TFLite)** literature.

## Reading order
1. Jacob 2018 — *Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference*.
2. Krishnamoorthi 2018 — *Quantizing deep convolutional networks for efficient inference: a whitepaper*.
3. Han 2016 — *Deep Compression* — pruning + quantization + Huffman.
4. Hinton 2015 — *Distilling the Knowledge in a Neural Network*.
5. Sanh 2019 — *DistilBERT* (transferable recipe).
6. ONNX runtime paper 2019 — *ONNX: Open Neural Network Exchange*.

## Phase 14 plan
- Start from Phase 10 trained model.
- ONNX export → verify numerical parity.
- Apply post-training static quantization (INT8) via Olive.
- Optionally fine-tune QAT for 1 epoch.
- Convert to TFLite via ONNX → TF → TFLite, or directly via PyTorch → ONNX → TFLite (tf-onnx + onnx2tf).
- Measure size, latency (CPU/GPU/mobile), and accuracy drop.

## Status

_(filled by Phase 0)_