"""Append BibTeX entries 10 (DenseNet) and 11 (ConvNeXt) to docs/phase_0/references.bib."""
from pathlib import Path

p = Path("docs/phase_0/references.bib")
new_entries = """

% =============================
% 10. DenseNet (Huang et al. 2017)
% =============================
@inproceedings{huang2017densenet,
  title     = {Densely Connected Convolutional Networks},
  author    = {Huang, Gao and Liu, Zhuang and van der Maaten, Laurens and Weinberger, Kilian Q.},
  booktitle = {Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR)},
  year      = {2017},
  note      = {arXiv:1608.06993; CVPR page numbers omitted intentionally to avoid fabrication - rely on arXiv link},
  url       = {https://arxiv.org/abs/1608.06993}
}

% =============================
% 11. ConvNeXt (Liu et al. 2022)
% =============================
@inproceedings{liu2022convnext,
  title     = {A ConvNet for the 2020s},
  author    = {Liu, Zhuang and Mao, Hanzi and Wu, Chao-Yuan and Feichtenhofer, Christoph and Darrell, Trevor and Xie, Saining},
  booktitle = {Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)},
  year      = {2022},
  note      = {arXiv:2201.03545; CVPR page numbers omitted intentionally to avoid fabrication - rely on arXiv link},
  url       = {https://arxiv.org/abs/2201.03545}
}
"""
with p.open("a", encoding="utf-8", newline="\n") as f:
    f.write(new_entries)
text = p.read_text(encoding="utf-8")
print(f"File length: {len(text)} chars, {len(text.splitlines())} lines")
print("New entry headers:")
for line in text.splitlines():
    if "huang2017densenet" in line or "liu2022convnext" in line:
        print("  ", line.strip())