# Awesome Geometric Diffusion [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

A curated list of **diffusion & flow-matching papers where geometry matters**: optimal transport and Schrödinger bridges, Riemannian / manifold-valued generative models, the geometry of latent spaces (hyperspherical representation latents, unified latents, diffusability), and the manifold hypothesis.

**{{N_PAPERS}} papers** · newest first within each section.

> 🧭 **Two threads that motivated this list**
> - *Latent geometry matters*: representation-encoder latents live on a hypersphere, so Euclidean flow-matching paths cut through empty space — **[RJF](https://arxiv.org/abs/2602.10099)** fixes this with Riemannian FM + Jacobi regularization.
> - *Latents should be learned with the generator in mind*: **[Unified Latents](https://arxiv.org/abs/2602.17270)** ties the encoder's noise to the diffusion prior, giving an interpretable bound on latent bitrate.

**Contributing:** edit [`papers.yaml`](papers.yaml) (not this README), run `python scripts/build.py`, and open a PR. See [CONTRIBUTING.md](CONTRIBUTING.md). BibTeX for every entry is in [`papers.bib`](papers.bib).
