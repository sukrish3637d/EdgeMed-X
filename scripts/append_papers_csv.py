"""Append rows 10 and 11 to docs/phase_0/papers.csv for commit 2 (DenseNet + ConvNeXt)."""
from pathlib import Path

p = Path("docs/phase_0/papers.csv")
rows = [
    '10,classification,densenet_dense_connectivity,"Densely Connected Convolutional Networks","Huang, Liu, van der Maaten, Weinberger",2017,CVPR,ImageNet,DenseNet-201,Top-5 error,6.34%,"Dense feature reuse via concatenation inside dense blocks; achieves ResNet-152 accuracy with significantly fewer parameters","Higher memory usage during training due to feature concatenation","Include DenseNet-121 in EdgeMed backbone benchmark",research-library/classification/cvpr_huang_2017.md,2026-07-20,huang2017densenet',
    '11,classification,modernized_cnn_2020s,"A ConvNet for the 2020s","Liu, Mao, Wu, Feichtenhofer, Darrell, Xie",2022,CVPR,"ImageNet-1k; ImageNet-22k",ConvNeXt-T,Top-1 accuracy,82.1%,"Modernized ConvNet design matching transformer performance while remaining CNN-based","Higher activation memory than EfficientNet","Benchmark ConvNeXt-T against Swin-T for medical image classification",research-library/classification/cvpr_liu_2022.md,2026-07-20,liu2022convnext',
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