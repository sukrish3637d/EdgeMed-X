# `toolbox.cnn` — CNN building blocks

> Phase -1 scaffold. Filled in during **Phase 1 (Tumor Classification)** and reused by
> Phase 3 (Anemia), Phase 10 (MTL), Phase 14 (quantization).

## Planned contents

```text
toolbox/cnn/
├── __init__.py
├── backbones.py        # thin timm wrappers (get_resnet50, get_efficientnet_b0, …)
├── heads.py            # linear, MLP, calibrated-temperature heads
├── losses.py           # focal, label-smoothed CE, class-balanced CE
├── metrics.py          # balanced accuracy, AUROC, F1, sensitivity @95% specificity
├── optimizers.py       # sgd, adamw, lamb; schedulers with warmup
├── trainer.py          # generic train loop (AMP, EMA, early stopping)
├── transforms.py       # albumentations pipelines (train / eval)
└── anemia_trainer.py   # Phase 3 specific binary-cls trainer
```

## Conventions

- All public functions take `cfg: dict | omegaconf.DictConfig` first arg.
- All modules are importable as `from toolbox.cnn import backbones, ...`.
- Reproducibility: every trainer seeds `torch`, `numpy`, `random`, `torch.cuda`.

## Status

- [ ] backbones
- [ ] heads
- [ ] losses
- [ ] metrics
- [ ] optimizers
- [ ] trainer
- [ ] transforms
- [ ] anemia_trainer