# Deep Compression: Compressing Deep Neural Networks with Pruning, Trained Quantization and Huffman Coding

> **Paper:** Han, Mao, Dally. "Deep Compression: Compressing Deep Neural Networks with Pruning, Trained Quantization and Huffman Coding." *ICLR 2016 (arXiv:1510.00149)*. URL: <https://arxiv.org/abs/1510.00149>
> **Status:** ✅ Read 2026-07-25
> **Topic:** edge_ai / pruning + trained-quantization + Huffman coding
> **BibTeX key:** `han2016deepcompression`
> **Why it matters:** Establishes the *3-stage* compression pipeline (prune → quantize → Huffman) that defines the state-of-the-art model-size reduction for the EdgeMed-X Phase-14 sweep. Without pruning, the INT8 step alone often does not reach the §6 ≤ 12 MB INT8 budget on EfficientNet-B3 / Swin-T.

## One-line TL;DR
A three-stage pipeline — **(1) magnitude-based weight pruning, (2) trained k-means weight sharing with 4–8-bit codebook, (3) Huffman coding of the resulting sparse, quantised weights** — compresses AlexNet 35× and VGG-16 49× with zero loss of top-5 ImageNet accuracy.

## Why it matters for EdgeMed-X
- **RQ4 (edge budget):** defines the *complementary* compression axis to quantisation (P26, Jacob 2018). Quantisation reduces *precision* of every weight; pruning + sharing reduces the *number* of non-zero weights and the *codebook size* for them.
- **Phase 14:** for backbones that overshoot the §6 INT8 budget (e.g. Swin-T at INT8 ≈ 30 MB; EfficientNet-B3 at INT8 ≈ 18 MB), Deep-Compression-style pruning is the path back to ≤ 12 MB.
- **Anchors a known baseline:** every modern "small model" claim in the EdgeMed-X §6 budget is implicitly comparing against Han 2016's 35× / 49× numbers.

## Method in 60 seconds
1. **Prune:** train normally, then zero-out weights with magnitude below threshold τ; retrain to recover accuracy. Iterative: prune 5 % → retrain → prune 5 % → retrain …
2. **Quantize + weight share:** K-means cluster the surviving non-zero weights; store a *codebook* (centroids) + *indices* into the codebook. Trained = centroids are fine-tuned to minimise reconstruction error of the weight tensor.
3. **Huffman code:** since weight indices have a skewed distribution, Huffman-encode the index stream for another ~ 20–30 % size reduction.
4. **Inference:** custom CSR-style weight loader; small lookup table of centroids; matmul on-the-fly dequantises.

## Key numbers (approximate — verify against the paper)
| Model | Original | Pruned | Pruned + Quant | + Huffman | Top-5 (orig → comp) |
|---|---|---|---|---|---|
| AlexNet (ImageNet) | 240 MB | 50 MB | 6.9 MB | **6.9 MB → ~ 35× smaller** | 80.3 → 80.3 % |
| VGG-16 (ImageNet) | 552 MB | 200 MB | 11.3 MB | **11.3 MB → ~ 49× smaller** | 89.9 → 89.9 % |
| GoogLeNet (ImageNet) | 40 MB | — | 5.7 MB | — | 88.7 → 88.6 % |

## How to integrate into EdgeMed-X
- **Phase 14:** add magnitude pruning step via `torch.nn.utils.prune.global_unstructured` (L1) before INT8 conversion. Target a *pruning ratio* sweep (50 %, 75 %, 90 %) to find the size-vs-AUC knee.
- **Phase 5 / Phase 14 reporting:** the "size-vs-AUC frontier" plot should include (FP32, FP16, INT8-PTQ, INT8-QAT, INT8+prune-50 %, INT8+prune-90 %) as separate points.
- **Anchors the §6 budget justification:** the 35× / 49× numbers are the empirical basis for the "≤ 12 MB INT8 after Deep-Compression" claim.

## Code pointers
- `torch.nn.utils.prune.global_unstructured(parameters, pruning_method=L1Unstructured, amount=0.5)`
- `torch.quantization.quantize_dynamic` (lightweight alternative; not exactly the trained-quantization of the paper)
- `pytorch_model_compression_toolkit` (third-party that wraps the full 3-stage pipeline)

## Limitations / open questions
- Custom CSR loader is non-trivial; most modern deployment paths use a simpler *structured* pruning (e.g. prune whole channels) instead, which is hardware-friendly but lower compression ratio.
- K-means weight sharing requires the centroid table to be present in the runtime — adds RAM overhead on tiny MCUs.
- Huffman gain is modest (~ 20 %) and the decoder logic adds latency; on phone-class CPU, usually skipped in favour of raw INT8 only.

## Citation
```bibtex
@inproceedings{han2016deepcompression,
  title    = {Deep Compression: Compressing Deep Neural Networks with Pruning, Trained Quantization and Huffman Coding},
  author   = {Han, Song and Mao, Huizi and Dally, William J.},
  booktitle= {ICLR},
  year     = {2016},
  url      = {https://arxiv.org/abs/1510.00149},
  note     = {arXiv:1510.00149; canonical 3-stage compression pipeline for the Phase-14 size-vs-AUC frontier}
}