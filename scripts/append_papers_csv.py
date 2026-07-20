"""Append rows 14 (BYOL) and 15 (MAE) to docs/phase_0/papers.csv for commit 4."""
from pathlib import Path

p = Path("docs/phase_0/papers.csv")
rows = [
    '14,ssl,non_contrastive_byol,"Bootstrap Your Own Latent: A New Approach to Self-Supervised Learning","Grill, Strub, Altche, Tallec, Richemond, Buchatskaya, Doersch, Avila Pires, Guo, Azar, Piot, Kavukcuoglu, Munos, Valko",2020,NeurIPS,ImageNet-1k (no labels),BYOL (ResNet-50),Linear-eval Top-1,74.3%,"Predict target projection with online predictor; teacher = EMA of student weights; no negatives, no contrastive loss, no batch-size sensitivity","Why it avoids collapse is not theoretically rigorous; sensitive to predictor+EMA hyperparameters; BN-in-target fragile","RQ2 SSL sweep for small-batch GPU; add MomentumEncoder wrapper to toolbox/ssl/",research-library/ssl/neurips_grill_2020.md,2026-07-20,grill2020byol',
    '15,ssl,masked_autoencoder_mae,"Masked Autoencoders Are Scalable Vision Learners","He, Chen, Xie, Li, Dollar, Girshick",2022,CVPR,ImageNet-1k (no labels),MAE ViT-B,Fine-tune Top-1,83.6%,"Mask 75 percent of ViT patches; encoder sees only visible 25 percent; lightweight decoder reconstructs pixels at masked positions; pixel-MSE loss","ViT-only (does not work for CNN backbones); pixel-MSE crude vs discrete-token alternatives like BEiT","Pretrain ViT-Tiny/Swin-T on ISIC training images (unlabelled) for RQ2; warm-start UperNet segmenter",research-library/ssl/cvpr_he_2022.md,2026-07-20,he2022mae',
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