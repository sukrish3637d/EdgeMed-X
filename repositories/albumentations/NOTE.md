# NOTE — albumentations-team/albumentations

> **Database row:** not yet in DB (Phase 1/16 augmentations) · **Phase Used:** 1, 5, 16 · **Status:** cloned (also installed via pip)
> **URL:** https://github.com/albumentations-team/albumentations

## What it is
The de-facto image-augmentation library for PyTorch. ~ 100+ GPU/CPU augmentations, deterministic, fast. Wraps OpenCV, supports bounding boxes, keypoints, masks, and class labels. The successor to imgaug / torchvision.transforms for serious medical-imaging work.

## Why we care
- Phase 1 (CNN baselines): color-jitter, hue-shift, hair-removal-friendly augmentations for ISIC 2018.
- Phase 5 (SSL): multi-crop & strong augmentations.
- Phase 16 (robustness): AugMix, RandAugment pipelines.
- ISIC 2018 is **imbalanced** — albumentations makes class-aware augmentations trivial via `Compose`.

## What we'll borrow / re-implement
- `albumentations.Compose` — used everywhere in `toolbox/cnn/datasets.py`, `toolbox/segmentation/datasets.py`.
- `albumentations.augmentations.transforms.*` (HueSaturationValue, RandomBrightnessContrast, CLAHE, GaussNoise, etc.).
- `albumentations.augmentations.crops.transforms.*` (CropNonEmptyMaskIfExists for segmentation).
- Pre-defined pipelines in `albumentations.pytorch.transforms.ToTensorV2`.

## How we plan to integrate
```python
import albumentations as A
from albumentations.pytorch import ToTensorV2

train_tf = A.Compose([
    A.Resize(256, 256),
    A.RandomCrop(224, 224),
    A.HorizontalFlip(p=0.5),
    A.HueSaturationValue(hue_shift_limit=10, sat_shift_limit=20, val_shift_limit=10, p=0.5),
    A.RandomBrightnessContrast(brightness_limit=0.2, contrast_limit=0.2, p=0.5),
    A.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
    ToTensorV2(),
])
```

## Reproduction plan
1. Apply our ISIC augmentation pipeline to a sample image.
2. Save the 10 augmented variants.
3. Visual check: original vs augmented side-by-side.
4. Confirm pixel statistics (mean/std) match the expected ImageNet-like range.
5. Record in `docs/REPOSITORY_NOTES/albumentations.LOG.md`.

## License
Apache-2.0 (permissive; commercial-friendly).

## Caveats
- Albumentations **1.x** has a different API from 2.x. We pin `albumentations>=1.4,<2.0` in `requirements.txt` for stability — Datasets and SMP integrations target 1.x.
- `CLAHE` requires a grayscale image; if the input is RGB it gets converted internally — keep an eye on the warning.

## Local clone
`repositories/albumentations-src/` (shallow, `.gitignore`-d).