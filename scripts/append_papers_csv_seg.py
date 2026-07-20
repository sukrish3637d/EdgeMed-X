"""Append rows 16 (UNet++) and 17 (DeepLabV3+) for commit 5."""
from pathlib import Path

p = Path("docs/phase_0/papers.csv")
rows = [
    '16,segmentation,medical_unet_pp,"UNet++: A Nested U-Net Architecture for Medical Image Segmentation","Zhou, Siddiquee, Tajbakhsh, Liang",2018,DLMIA (MICCAI workshop),polyp/liver/lung/cell (small),UNet++ (Xception),IoU,80.4%,"Dense skip connections between encoder/decoder at every resolution; equivalent to wiring U-Nets of depths 1-4; deep-supervision enables pruning","+3-6 IoU vs vanilla U-Net only on small datasets; deep-supervision adds loss-weight tuning; no native attention","RQ3 segmentation sweep via smp.UnetPlusPlus; deep-supervision pruning study for RQ4",research-library/segmentation/dlmia_zhou_2018.md,2026-07-20,zhou2018unetpp',
    '17,segmentation,deeplab_v3p,"Encoder-Decoder with Atrous Separable Convolution for Semantic Image Segmentation","Chen, Zhu, Papandreou, Schroff, Adam",2018,ECCV,PASCAL VOC 2012,DeepLabV3+ Xception-71,mIoU,89.5%,"Atrous spatial pyramid pooling + lightweight decoder; depthwise-separable atrous cuts compute 5x; output stride 16","MobileNetV2 backbone less accurate than ResNet-101; ASPP dilation rates sensitive to small objects","RQ3 segmentation sweep via smp.DeepLabV3Plus; RQ4 latency table with MobileNetV2/ResNet-18/ResNet-34/EfficientNet-B0",research-library/segmentation/eccv_chen_2018.md,2026-07-20,chen2018deeplabv3p',
]
with p.open("a", encoding="utf-8", newline="\n") as f:
    for r in rows:
        f.write(r + "\n")
print(f"Appended {len(rows)} rows -> {p}")
lines = p.read_text(encoding="utf-8").splitlines()
print(f"Total lines now: {len(lines)}")
print("Last 2:")
for line in lines[-2:]:
    print("  ", line[:120], "...")