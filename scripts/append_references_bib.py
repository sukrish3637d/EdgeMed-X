"""Append DeiT + PVT BibTeX entries to docs/phase_0/references.bib for commit 3."""
from pathlib import Path

p = Path("docs/phase_0/references.bib")
entries = '''

% =============================
% 12. DeiT (Touvron et al. 2021)
% =============================
@inproceedings{touvron2021deit,
  title     = {Training data-efficient image transformers \& distillation through attention},
  author    = {Touvron, Hugo and Cord, Matthieu and Douze, Matthijs and Massa, Francisco and Sablayrolles, Alexandre and J{\\'e}gou, Herv{\\'e}},
  booktitle = {Proceedings of the 38th International Conference on Machine Learning (ICML)},
  year      = {2021},
  note      = {arXiv:2012.12877; PMLR page numbers omitted intentionally to avoid fabrication - rely on arXiv link},
  url       = {https://arxiv.org/abs/2012.12877}
}

% =============================
% 13. PVT (Wang et al. 2021)
% =============================
@inproceedings{wang2021pvt,
  title     = {Pyramid Vision Transformer: A Versatile Backbone for Dense Prediction without Convolutions},
  author    = {Wang, Wenhai and Xie, Enze and Li, Xiang and Fan, Deng-Ping and Song, Kaitao and Liang, Ding and Lu, Tong and Luo, Ping and Shao, Ling},
  booktitle = {Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV)},
  year      = {2021},
  note      = {arXiv:2102.12122; ICCV page numbers omitted intentionally to avoid fabrication - rely on arXiv link},
  url       = {https://arxiv.org/abs/2102.12122}
}
'''
with p.open("a", encoding="utf-8") as f:
    f.write(entries)
print(f"Appended DeiT + PVT entries -> {p}")
# verify
text = p.read_text(encoding="utf-8")
print(f"Total BibTeX entries (@inproceedings+@article): {text.count('@')}")
print("Tail:")
print("\n".join(text.splitlines()[-22:]))