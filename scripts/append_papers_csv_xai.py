"""Append rows 18 (Grad-CAM) and 19 (Grad-CAM++) for commit 6."""
from pathlib import Path

p = Path("docs/phase_0/papers.csv")
rows = [
    '18,xai,gradcam_baseline,"Grad-CAM: Visual Explanations from Deep Networks via Gradient-based Localization","Selvaraju, Cogswell, Das, Vedantam, Parikh, Batra",2017,ICCV,ImageNet val / PASCAL VOC 07,Grad-CAM (VGG-16 / ResNet-101),Guided-Grad-CAM mIoU,60.1%,"Channel weights = global-average-pool of gradient of class score w.r.t. last conv feature maps; ReLU of weighted sum; architecture-agnostic","Coarse (input/32) resolution; assumes single instance per class; no axiomatic guarantee","RQ5 baseline XAI method via pytorch-grad-cam; capture attribution.py",research-library/xai/iccv_selvaraju_2017.md,2026-07-20,selvaraju2017gradcam',
    '19,xai,gradcam_pp,"Grad-CAM++: Improved Visual Explanations for Deep Convolutional Networks","Chattopadhyay, Sarkar, Howlader, Balasubramanian",2018,WACV,PASCAL VOC 07 (multi-instance),Grad-CAM++ (VGG-16),mAP,+5 over Grad-CAM,"Higher-order Taylor weight alpha = (d2y/dA2)^2 / (2 d2y/dA2 + sum (dy/dA)*(d2y/dA2)); handles multiple instances of same class","2x backward cost vs Grad-CAM; numerical instability at zero denominator; same coarse resolution","RQ5 multi-instance XAI for ISIC + anemia; replace Grad-CAM for conjunctiva sub-task",research-library/xai/wacv_chattopadhyay_2018.md,2026-07-20,chattopadhyay2018gradcampp',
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