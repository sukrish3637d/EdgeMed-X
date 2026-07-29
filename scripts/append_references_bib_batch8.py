"""Append 7 missing BibTeX entries to references.bib (papers 26-32)."""
from pathlib import Path

p = Path("docs/phase_0/references.bib")
text = p.read_text(encoding="utf-8")

entries = """

% =============================
% 26. Deep Compression (Han et al. 2016)
% =============================
@inproceedings{han2016deepcompression,
  title     = {Deep Compression: Compressing Deep Neural Networks with Pruning, Trained Quantization and Huffman Coding},
  author    = {Han, Song and Mao, Huizi and Dally, William J.},
  booktitle = {International Conference on Learning Representations (ICLR)},
  year      = {2016},
  url       = {https://arxiv.org/abs/1510.00149},
  note      = {arXiv:1510.00149; 3-stage pruning + weight-sharing + Huffman; compresses AlexNet 35x, VGG-16 49x with no accuracy loss}
}

% =============================
% 27. INT8 QAT (Jacob et al. 2018)
% =============================
@inproceedings{jacob2018int8,
  title     = {Quantization and Training of Neural Networks for Efficient Integer-Arithmetic-Only Inference},
  author    = {Jacob, Benoit and Kligys, Skirmantas and Chen, Bo and Zhu, Menglong and Tang, Matthew and Howard, Andrew and Adam, Hartwig and Kalenichenko, Dmitry},
  booktitle = {Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR)},
  year      = {2018},
  url       = {https://arxiv.org/abs/1712.05877},
  note      = {arXiv:1712.05877; INT8 with INT32 accumulators; per-channel weight scale; QAT matches FP32 within 0.1%}
}

% =============================
% 28. GIN (Xu et al. 2019)
% =============================
@inproceedings{xu2019gin,
  title     = {How Powerful are Graph Neural Networks?},
  author    = {Xu, Keyulu and Hu, Weihua and Leskovec, Jure and Jegelka, Stefanie},
  booktitle = {International Conference on Learning Representations (ICLR)},
  year      = {2019},
  url       = {https://arxiv.org/abs/1810.00826},
  note      = {arXiv:1810.00826; GIN with MLP aggregator achieves 1-WL upper bound on graph expressiveness; MUTAG 89.4%}
}

% =============================
% 29. GraphSAGE (Hamilton et al. 2017)
% =============================
@inproceedings{hamilton2017graphsage,
  title     = {Inductive Representation Learning on Large Graphs},
  author    = {Hamilton, William L. and Ying, Rex and Leskovec, Jure},
  booktitle = {Advances in Neural Information Processing Systems (NeurIPS)},
  year      = {2017},
  url       = {https://arxiv.org/abs/1706.02216},
  note      = {arXiv:1706.02216; mean / LSTM / pool aggregator; inductive via learned aggregator function; neighbor sampling for mini-batches}
}

% =============================
% 30. Integrated Gradients (Sundararajan et al. 2017)
% =============================
@inproceedings{sundararajan2017ig,
  title     = {Axiomatic Attribution for Deep Networks},
  author    = {Sundararajan, Mukund and Taly, Ankur and Yan, Qiqi},
  booktitle = {Proceedings of the 34th International Conference on Machine Learning (ICML)},
  year      = {2017},
  url       = {https://arxiv.org/abs/1703.01365},
  note      = {arXiv:1703.01365; path integral from baseline to input; satisfies sensitivity + implementation invariance axioms}
}

% =============================
% 31. DINO (Caron et al. 2021)
% =============================
@inproceedings{caron2021dino,
  title     = {Emerging Properties in Self-Supervised Vision Transformers},
  author    = {Caron, Mathilde and Touvron, Hugo and Misra, Ishan and J{\'e}gou, Herv{\'e} and Mairal, Julien and Bojanowski, Piotr and Joulin, Armand},
  booktitle = {Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV)},
  year      = {2021},
  url       = {https://arxiv.org/abs/2104.14294},
  note      = {arXiv:2104.14294; self-distillation, no negatives; ViT-B/8 k-NN 82.8% on ImageNet; emergent attention segmentation}
}

% =============================
% 32. MoCo-v3 (Chen et al. 2021)
% =============================
@inproceedings{chen2021mocov3,
  title     = {An Empirical Study of Training Self-Supervised Vision Transformers},
  author    = {Chen, Xinlei and Xie, Saining and He, Kaiming},
  booktitle = {Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV)},
  year      = {2021},
  url       = {https://arxiv.org/abs/2104.02057},
  note      = {arXiv:2104.02057; updates MoCo for ViT backbone; symmetric loss with stop-grad; patch-projection freeze trick stabilizes}
}
"""

if "han2016deepcompression" not in text:
    text = text.rstrip() + "\n" + entries
    p.write_text(text, encoding="utf-8", newline="\n")
    print(f"Appended 7 BibTeX entries. Total lines: {len(text.splitlines())}")
else:
    print("Entries already present, no change.")
