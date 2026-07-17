# EdgeMed-X Portfolio Plan

> Living document. Revised at the end of each phase.

## Personal narrative (1-line)

> "I built a 19-phase, edge-deployable medical-imaging system (skin lesion + anemia) on a single
> laptop, with the research-paper deliverable as the north-star artifact."

## Headline artifacts (in order of impact)

1. **Research paper** (Phase 12): submission-ready IEEE/ACM template. Title TBD, central
   claim: hybrid CNN+ViT+GNN beats single-stream baselines on ISIC 2018 with comparable
   accuracy at a fraction of the FLOPs.
2. **EdgeMed-X repo** (this monorepo): 19 phases, 7 toolbox packages, 8 research-library
   topic notes, end-to-end reproducibility.
3. **Mobile app** (Phase 15): Flutter + TFLite inference + Grad-CAM overlay.
4. **API** (Phase 16): FastAPI service with onnxruntime, demo video.
5. **Clinical study** (Phase 17): N=10 clinician ratings + statistical analysis.

## Public-facing surfaces (where each artifact shows up)

| Surface | Purpose | Status |
| --- | --- | --- |
| GitHub | code, releases, issues, project board | Local-only for now |
| LinkedIn | 1-phase-summary post + 1-launch post when published | Phase 0 + Phase 19 |
| Medium / blog | technical deep-dives for each major phase | As phases ship |
| arXiv | paper preprint (Phase 12) | Draft at Phase 12 |
| YouTube / Twitter | 30-sec demo of mobile app | Phase 15 |
| Conference talk | if any deadline aligns (MICCAI student, IEEE EMBC, IJCNN) | Phase 12 / 19 |

## Resume-worthy headline bullets (built progressively)

- Designed and implemented **19-phase** end-to-end EdgeMed-X pipeline for skin-lesion analysis
  and anemia detection, with a reproducible Python monorepo, 7 modular packages, and
  Dockerized execution.
- Trained **ResNet-50, EfficientNet-B0, ViT-S/16, Swin-T, DeiT-S** under matched protocols on
  ISIC 2018; demonstrated a **hybrid CNN+ViT+GNN** model improving balanced accuracy by
  **X%** (filled at Phase 12).
- Quantized models to **INT8** with **Y%** size reduction and **<Z ms** mobile latency with
  **≤W%** accuracy drop (filled at Phase 14).
- Built a **Flutter mobile app** for on-device inference with Grad-CAM explainability overlays.
- Authored paper under IEEE conference template, with ablation tables and statistical
  significance reporting.

## What I do NOT publicise yet (Phase -1 rule)

- Phase -1 work (scaffolding, repo structure) is local-only.
- First external push happens at **Phase 0 completion** when the environment works
  end-to-end on a clean machine.

## Status

- [x] Outline
- [ ] Phase 0 numbers
- [ ] Phase 1 numbers
- [ ] Phase 12 numbers (paper claims)
- [ ] Phase 14 numbers (quantization)
- [ ] Phase 19 launch post