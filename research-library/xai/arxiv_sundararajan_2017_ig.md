# Axiomatic Attribution for Deep Networks (Integrated Gradients)

> **Paper:** Sundararajan, Taly, Yan. "Axiomatic Attribution for Deep Networks." *ICML 2017 (arXiv:1703.01365)*. URL: <https://arxiv.org/abs/1703.01365>
> **Status:** ✅ Read 2026-07-25
> **Topic:** xai / axiomatic attribution / integrated gradients (IG)
> **BibTeX key:** `sundararajan2017ig`
> **Why it matters:** Provides the *axiomatic* XAI baseline (sensitivity + implementation invariance) that EdgeMed-X Phase-12 will contrast against Grad-CAM (P17) and Grad-CAM++ (P18). Without IG, the XAI comparison is "grad vs grad++" — both are gradient-based and share failure modes; IG adds a path-integral method that is *theoretically* better behaved.

## One-line TL;DR
**Integrated Gradients (IG)** attributes the model's output to each input feature by integrating the gradient along the straight-line path from a *baseline* (typically the black image) to the actual input. The two axioms — **sensitivity** (every input that affects output must get non-zero attribution) and **implementation invariance** (two networks that compute the same function get the same attributions) — uniquely identify the IG path integral among all attribution methods.

## Why it matters for EdgeMed-X
- **Phase 12 (XAI sweep):** complements Grad-CAM (P17, Selvaraju 2017) and Grad-CAM++ (P18, Chattopadhyay 2018) which are gradient-based and *not* implementation-invariant. IG is the reference *axiomatic* method.
- **Captum integration:** `captum.attr.IntegratedGradients` is the canonical PyTorch wrapper; already in `requirements.txt` via `toolbox/xai/__init__.py`.
- **Anemia (Phase 3) explainability:** for the binary anemic / not classifier, IG on the palpebral-conjunctiva image will show which RGB regions (typically the lower-lid inner rim) are being used — clinically meaningful and verifiable.

## Method in 60 seconds
- **Baseline:** typically the all-zero (black) image, or a blurred / averaged version of the input.
- **Path:** straight line in input space from baseline → input.
- **Attribution:** `IG_i(x) = (x_i − x'_i) · ∫₀¹ (∂F(x' + α(x − x')) / ∂x_i) dα`, approximated by Riemann sum over M points (M ∈ 50–300).
- **Axioms satisfied:**
  - **Sensitivity** (a.k.a. *zero* attribution to features that don't change the output).
  - **Implementation invariance** (functionally identical networks get identical attributions; gradient methods fail this).
  - **Completeness** (∑ attributions = F(x) − F(baseline)).
  - **Symmetry-preserving** (if two features are symmetric w.r.t. the model's function, they get identical attributions).

## Key numbers (approximate — verify against the paper)
- Qualitative: on ImageNet, IG attributions are sparse and concentrated on the object — matches human intuition.
- Convergence: M = 50 steps gives attributions close to M = 300 (> 95 % of variance explained); M = 20 is visibly noisy.
- Noise injection at baseline (Gaussian-blurred baseline) is a common refinement that improves clinical / medical-image readability.

## How to integrate into EdgeMed-X
- **Phase 12:** add `toolbox/xai/integrated_gradients.py` wrapping `captum.attr.IntegratedGradients`. Provide a CLI for `python -m edgemed.xai.ig --image <path> --model <ckpt>`.
- **Phase 3 (anemia):** baseline = blurred conjunctiva median; M = 200; visualise on a held-out validation set.
- **Phase 12 reporting:** include 4-panel XAI overlay (Grad-CAM, Grad-CAM++, IG, IG-blurred) per sample; reviewers can compare the three families.

## Code pointers
- `from captum.attr import IntegratedGradients`
- `ig = IntegratedGradients(model_forward); attr = ig.attribute(input, baselines=baseline, n_steps=200)`
- Captum quickstart: <https://captum.ai/docs/extension/integrated_gradients>

## Limitations / open questions
- IG is **slow** per image (M forward passes). For Phase-12 we will precompute attributions on a 50-image evaluation set, not at training time.
- The choice of baseline is *the* free parameter and strongly affects the resulting attribution. Black-baseline is conventional; for medical images, a *blurred* baseline is often preferred (less noisy).
- Saturation problem: if the network is fully saturated in some region, gradient is ~ 0 and IG misses sensitivity there. Patched by SmoothGrad / Noise Tunnel (Captum has built-in support).

## Citation
```bibtex
@inproceedings{sundararajan2017ig,
  title    = {Axiomatic Attribution for Deep Networks},
  author   = {Sundararajan, Mukund and Taly, Ankur and Yan, Qiqi},
  booktitle= {ICML},
  year     = {2017},
  url      = {https://arxiv.org/abs/1703.01365},
  note     = {arXiv:1703.01365; axiomatic path-integral attribution; P29 for the Phase-12 XAI sweep}
}