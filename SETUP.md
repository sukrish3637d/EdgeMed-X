# EdgeMed-X — Setup Guide

> How to recreate this development environment from scratch on any machine.
> Phase -1 deliverable. Read this **before** running any training code.

---

## 1. Prerequisites

| Tool        | Minimum version | Notes                                                            |
| ----------- | --------------- | ---------------------------------------------------------------- |
| OS          | Windows 11 22H2 / Ubuntu 22.04 / macOS 14 | Tested primarily on Windows 11         |
| Python      | **3.11.x**      | 3.12 may work but PyG wheels lag. Avoid 3.13 for now.            |
| Git         | 2.40+           | `git --version`                                                  |
| NVIDIA GPU  | RTX 30-series or newer | RTX 4050 is the local target. CUDA 12.1+ driver required.   |
| VRAM        | 6 GB+           | 8 GB+ recommended for ViT/GNN experiments.                       |
| Disk        | 50 GB free      | Datasets (ISIC ≈ 15 GB after unpack) + checkpoints.              |

### 1.1 Verify NVIDIA driver & CUDA

```bash
nvidia-smi                       # should show your GPU + CUDA driver version (≥ 12.1)
nvcc --version                   # optional: shows toolkit version
```

If `nvidia-smi` fails: install the latest NVIDIA Studio/GameReady driver from
<https://www.nvidia.com/drivers>.

---

## 2. Create the virtual environment

### 2.1 Windows (PowerShell or cmd)

```bat
cd d:\projects\EdgeMed-X
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip setuptools wheel
```

### 2.2 Linux / macOS

```bash
cd ~/projects/EdgeMed-X
python3.11 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip setuptools wheel
```

You should now see `(.venv)` in your shell prompt.

---

## 3. Install dependencies

### 3.1 PyTorch first (CUDA 12.1 build)

```bash
pip install torch==2.5.1 torchvision==0.20.1 torchaudio==2.5.1 \
            --index-url https://download.pytorch.org/whl/cu121
```

If you ever switch to CPU-only (e.g. on a laptop without NVIDIA GPU), use:

```bash
pip install torch==2.5.1 torchvision==0.20.1 torchaudio==2.5.1 \
            --index-url https://download.pytorch.org/whl/cpu
```

### 3.2 PyTorch Geometric extensions (must match torch + CUDA + Python)

```bash
pip install torch-geometric==2.6.1
pip install torch-scatter==2.1.2 -f https://data.pyg.org/whl/torch-2.5.1+cu121.html
pip install torch-sparse==0.6.18  -f https://data.pyg.org/whl/torch-2.5.1+cu121.html
pip install torch-cluster==1.6.3  -f https://data.pyg.org/whl/torch-2.5.1+cu121.html
pip install torch-spline-conv==1.2.2 -f https://data.pyg.org/whl/torch-2.5.1+cu121.html
```

> Replace `cu121` with `cpu` on a non-NVIDIA machine, and match the torch version
> (`torch-2.5.1+cu121`) in the URL.

### 3.3 Everything else

```bash
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

### 3.4 Verify the install

```python
# In an activated venv:
python - <<'EOF'
import torch, torchvision, timm, segmentation_models_pytorch as smp
import torch_geometric
import albumentations, cv2
print("torch          ", torch.__version__)
print("torch.cuda     ", torch.cuda.is_available(), torch.cuda.get_device_name(0) if torch.cuda.is_available() else "")
print("torchvision    ", torchvision.__version__)
print("timm           ", timm.__version__)
print("smp            ", smp.__version__)
print("torch_geometric", torch_geometric.__version__)
print("albumentations ", albumentations.__version__)
print("cv2            ", cv2.__version__)
EOF
```

Expected: every line prints, `torch.cuda` is `True` with your GPU name.

---

## 4. Pre-commit hooks (optional but recommended)

```bash
pre-commit install
```

This runs `black`, `ruff`, and a few safety checks on every commit.

---

## 5. Jupyter kernel registration

```bash
python -m ipykernel install --user --name edgemed-x --display-name "Python (EdgeMed-X)"
```

Then in JupyterLab / VS Code, pick **Python (EdgeMed-X)** as the kernel.

---

## 6. Cloud workflow (Colab / Kaggle / Lightning / Vast.ai)

The same `requirements.txt` works on every cloud platform. Pattern:

```python
# In a fresh Colab cell:
!git clone https://github.com/sukrish3637d/EdgeMed-X.git   # public later; local-only for now
%cd EdgeMed-X
!pip install -r requirements.txt                            # CUDA build auto-detected
```

For free-tier Colab: switch to **Colab Pro** or **Kaggle (30 h/week GPU)** for the
heavier phases (Phase 5 SSL pretraining, Phase 9 hybrid training).

---

## 7. Where things go

```
EdgeMed-X/
├── .venv/                  ← your isolated Python (never committed)
├── data/                   ← datasets go here (NOT committed; .gitignored)
│   ├── raw/                ← original downloads (ISIC 2018, anemia dataset, …)
│   ├── interim/            ← preprocessed (resized, normalized)
│   └── processed/          ← graph datasets, train/val/test splits
├── experiments/            ← one folder per experiment run (timestamps + configs)
│   └── <phase>_<date>_<tag>/
│       ├── config.yaml
│       ├── checkpoints/    ← *.pt files (gitignored)
│       ├── logs/           ← TensorBoard
│       └── results.json
├── repositories/           ← clones of external repos we'll study (gitignored)
│   └── REPOSITORY_DATABASE.md
├── research-library/       ← per-topic notes + paper summaries
└── toolbox/                ← our reusable code modules
```

---

## 8. Common pitfalls

| Symptom                                            | Fix                                                                             |
| -------------------------------------------------- | ------------------------------------------------------------------------------- |
| `torch.cuda.is_available()` is `False`             | Re-install torch with `--index-url .../cu121`. Driver may also be too old.     |
| PyG scatter/sparse wheels fail                     | Match the URL's `torch-X.Y.Z+cu121` exactly to your installed torch.           |
| `segmentation_models_pytorch` import fails         | Ensure `timm` is installed first; SMP depends on it.                            |
| `opencv` ImportError on headless server            | Use `opencv-python-headless` (already pinned in `requirements.txt`).            |
| TensorFlow and NumPy version conflict              | TF 2.16 wants `numpy<2.0`; we pin `numpy==1.26.4` to keep both happy.           |
| `midiapipe` install fails on Python 3.13           | Downgrade to Python 3.11 (see prerequisites).                                  |

---

## 9. Reproducing a published result later

When we ship the paper (Phase 18), this is the recipe reviewers will follow:

```bash
git clone <repo>
cd EdgeMed-X
python -m venv .venv && source .venv/bin/activate   # or .venv\Scripts\activate on Windows
pip install -r requirements.txt
python scripts/<phase>/train.py --config experiments/<paper_run>/config.yaml
```

If the reviewer can't reproduce, the paper is rejected. Hence the venv + pinned deps.

---

_Last updated: Phase -1 foundation._