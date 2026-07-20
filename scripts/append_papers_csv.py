"""Append rows 12 and 13 to docs/phase_0/papers.csv for commit 3 (DeiT + PVT)."""
from pathlib import Path

p = Path("docs/phase_0/papers.csv")
rows = [
    '12,transformers,data_efficient_transformer_distillation,"Training data-efficient image transformers & distillation through attention","Touvron, Cord, Douze, Massa, Sablayrolles, Jegou",2021,ICML,ImageNet-1k,DeiT-S,Top-1 accuracy,79.8%,"Adds a distillation token so a CNN teacher (RegNet) can supervise a pure-transformer student; enables data-efficient ViT training without JFT scale","Single 14x14 feature map so no pyramid for dense prediction; DeiT-B at 86M params has same edge budget as ViT-B","Add DeiT-S to EdgeMed backbone benchmark",research-library/transformers/icml_touvron_2021.md,2026-07-20,touvron2021deit',
    '13,transformers,pyramid_vision_transformer,"Pyramid Vision Transformer: A Versatile Backbone for Dense Prediction without Convolutions","Wang, Xie, Li, Fan, Song, Liang, Lu, Luo, Shao",2021,ICCV,ImageNet-1k,PVT-Small,Top-1 accuracy,79.8%,"Pure-attention backbone emitting multi-scale feature pyramids via spatial-reduction attention; first transformer compatible with FPN/U-Net decoders","Positional embeddings need re-interpolation for non-standard resolutions; SRA attends globally losing locality that Swin recovers via shifted windows","Backbone for Phase 2 segmentation; compare PVT-Tiny to ResNet-50 size and Swin-T",research-library/transformers/iccv_wang_2021.md,2026-07-20,wang2021pvt',
]
with p.open("a", encoding="utf-8", newline="\n") as f:
    for r in rows:
        f.write(r + "\n")
print(f"Appended {len(rows)} rows -> {p}")
# verify
lines = p.read_text(encoding="utf-8").splitlines()
print(f"Total lines now: {len(lines)}")
print("Last 2 lines:")
for line in lines[-2:]:
    print("  ", line[:120], "...")