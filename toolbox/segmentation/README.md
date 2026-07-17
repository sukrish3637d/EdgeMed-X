# `toolbox.segmentation` — Segmentation building blocks

> Phase -1 scaffold. Filled in during **Phase 2 (Tumor Segmentation)**.
> Reused by Phase 7 (graph construction seeds), Phase 9 (hybrid training backbone).

## Planned contents

```text
toolbox/segmentation/
├── __init__.py
├── models.py            # SMP wrappers: get_unet, get_unetpp, get_attunet, get_deeplabv3p
├── losses.py            # dice, dice_focal, tversky, lovasz_hinge
├── transforms.py        # albumentations pipelines with mask-aware operations
├── datamodule.py        # ISIC 2018 seg dataset + synthetic splits
├── evaluator.py         # Dice, IoU, HD95, ASSD, sensitivity/specificity
├── postprocess.py       # largest-CC, hole filling, boundary refinement
└── unet_trainer.py      # Phase 2 training script entrypoint
```

## Status

- [ ] models
- [ ] losses
- [ ] transforms
- [ ] datamodule
- [ ] evaluator
- [ ] postprocess
- [ ] unet_trainer