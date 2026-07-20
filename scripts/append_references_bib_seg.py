"""Append UNet++ + DeepLabV3+ BibTeX entries (commit 5)."""
from pathlib import Path

p = Path("docs/phase_0/references.bib")
entries = """
@inproceedings{zhou2018unetpp,
  title     = {UNet++: A Nested U-Net Architecture for Medical Image Segmentation},
  author    = {Zhou, Zongwei and Siddiquee, Md Mahfuzur Rahman and Tajbakhsh, Nima and Liang, Jianming},
  booktitle = {Deep Learning in Medical Image Analysis (DLMIA) and Multimodal Learning for Clinical Decision Support (ML-CDS), held in conjunction with MICCAI},
  year      = {2018},
  url       = {https://arxiv.org/abs/1807.10165},
  note      = {Also arXiv:1807.10165; dense skip connections + deep supervision; drop-in via smp.UnetPlusPlus}
}

@inproceedings{chen2018deeplabv3p,
  title     = {Encoder-Decoder with Atrous Separable Convolution for Semantic Image Segmentation},
  author    = {Chen, Liang-Chieh and Zhu, Yukun and Papandreou, George and Schroff, Florian and Adam, Hartwig},
  booktitle = {European Conference on Computer Vision (ECCV)},
  year      = {2018},
  url       = {https://arxiv.org/abs/1802.02611},
  note      = {Also arXiv:1802.02611; DeepLabV3 with a small decoder; ASPP + atrous separable conv; MobileNetV2 variant for edge}
}
""".strip() + "\n"

with p.open("a", encoding="utf-8", newline="\n") as f:
    f.write("\n" + entries)

text = p.read_text(encoding="utf-8")
lines = text.splitlines()
print(f"Total lines now: {len(lines)}")
print(f"Total @ entries: {sum(1 for ln in lines if ln.startswith('@'))}")
print("Last 16 lines:")
for ln in lines[-16:]:
    print("  ", ln)