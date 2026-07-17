# Anemia Detection — Research Library

> Phase -1 topic scaffold for **Phase 3 (palm/conjunctiva anemia)** literature.

## Reading order
1. WHO 2008 — *Worldwide prevalence of anaemia 1993–2005* — epidemiology anchor.
2. Collings 2016 — *Noninvasive detection of anemia using digital photographs of palpebral conjunctiva*.
3. Dimauro 2018 — *Anemia detection based on sclera image*.
4. Wang 2020 — *Smartphone-based anemia detection* — close to our deployment target.
5. McManus 2020 — *Anemia detection via smartphone imaging of fingernail beds* — mobile-first.

## Phase 3 plan
- Pick ONE input modality (palm or conjunctiva) for v1; palm is easier to control.
- Train MobileNetV3-Small from timm with binary output (anemia / not).
- Augment aggressively (HSV, brightness).
- Calibration with Platt scaling on a held-out set.

## Where this connects to the rest of the project
- Phase 10 MTL reuses this model as a second task head.
- Phase 14 quantization is mandatory here — the model MUST fit on a phone.
- Phase 15 wraps it in a Flutter app.

## Status

_(filled by Phase 0)_