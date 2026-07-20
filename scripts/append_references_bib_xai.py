"""Append Grad-CAM + Grad-CAM++ BibTeX entries (commit 6)."""
from pathlib import Path

p = Path("docs/phase_0/references.bib")
entries = """
@inproceedings{selvaraju2017gradcam,
  title     = {Grad-CAM: Visual Explanations from Deep Networks via Gradient-based Localization},
  author    = {Selvaraju, Ramprasaath R. and Cogswell, Michael and Das, Abhishek and Vedantam, Ramakrishna and Parikh, Devi and Batra, Dhruv},
  booktitle = {IEEE International Conference on Computer Vision (ICCV)},
  year      = {2017},
  url       = {https://arxiv.org/abs/1610.02391},
  note      = {Also arXiv:1610.02391; foundational class-discriminative saliency method; drop-in via pytorch-grad-cam}
}

@inproceedings{chattopadhyay2018gradcampp,
  title     = {Grad-CAM++: Improved Visual Explanations for Deep Convolutional Networks},
  author    = {Chattopadhyay, Aditya and Sarkar, Anirban and Howlader, Prantik and Balasubramanian, Vineeth N.},
  booktitle = {IEEE Winter Conference on Applications of Computer Vision (WACV)},
  year      = {2018},
  url       = {https://arxiv.org/abs/1710.11063},
  note      = {Also arXiv:1710.11063; multi-instance extension of Grad-CAM via higher-order Taylor weight}
}
""".strip() + "\n"

with p.open("a", encoding="utf-8", newline="\n") as f:
    f.write("\n" + entries)

text = p.read_text(encoding="utf-8")
lines = text.splitlines()
print(f"Total lines now: {len(lines)}")
print(f"Total @ entries: {sum(1 for ln in lines if ln.startswith('@'))}")
print("Last 14 lines:")
for ln in lines[-14:]:
    print("  ", ln)