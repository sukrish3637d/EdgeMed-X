"""Append BYOL + MAE BibTeX entries to docs/phase_0/references.bib (commit 4)."""
from pathlib import Path

p = Path("docs/phase_0/references.bib")
entries = """
@inproceedings{grill2020byol,
  title     = {Bootstrap Your Own Latent: A New Approach to Self-Supervised Learning},
  author    = {Grill, Jean-Bastien and Strub, Florian and Altch{\'e}, Florent and Tallec, Corentin and Richemond, Pierre H. and Buchatskaya, Elena and Doersch, Carl and Avila Pires, Bernardo and Guo, Zhaohan Daniel and Azar, Mohammad Gheshlaghi and Piot, Bilal and Kavukcuoglu, Koray and Munos, R{\'e}mi and Valko, Michal},
  booktitle = {Advances in Neural Information Processing Systems (NeurIPS)},
  year      = {2020},
  url       = {https://arxiv.org/abs/2006.07733},
  note      = {Also arXiv:2006.07733; non-contrastive SSL with EMA teacher + predictor; no negatives required}
}

@inproceedings{he2022mae,
  title     = {Masked Autoencoders Are Scalable Vision Learners},
  author    = {He, Kaiming and Chen, Xinlei and Xie, Saining and Li, Yanghao and Doll{\'a}r, Piotr and Girshick, Ross},
  booktitle = {Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)},
  year      = {2022},
  url       = {https://arxiv.org/abs/2111.06377},
  note      = {Also arXiv:2111.06377; ViT-only masked image modeling with 75% mask ratio; pixel-MSE reconstruction}
}
""".strip() + "\n"

with p.open("a", encoding="utf-8", newline="\n") as f:
    f.write("\n" + entries)

text = p.read_text(encoding="utf-8")
lines = text.splitlines()
print(f"Total lines now: {len(lines)}")
print(f"Total @ entries: {sum(1 for ln in lines if ln.startswith('@'))}")
print("Last 18 lines:")
for ln in lines[-18:]:
    print("  ", ln)