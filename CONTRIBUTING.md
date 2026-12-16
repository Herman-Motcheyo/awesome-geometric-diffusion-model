# Contributing

Thanks for helping! The list lives in **`papers.yaml`** — `README.md` and `papers.bib` are generated.

## Scope

A paper fits if **geometry is central** to a diffusion / flow-matching / bridge model, e.g.:

- optimal transport, couplings, straight paths, Schrödinger bridges;
- generative models on manifolds (spheres, Lie groups, hyperbolic, simplex, constrained domains);
- geometry of latent spaces (hyperspherical / representation latents, diffusability, unified or end-to-end latents);
- geometry *induced* by diffusion models (metrics, geodesics, intrinsic dimension, memorization).

Applications that only *use* a standard diffusion model are out of scope.

## Adding a paper

1. Add an entry under the right section in `papers.yaml`:

   ```yaml
   - title: "Paper Title (Acronym)"
     authors: "First, Second, Third"   # or "First et al."
     venue: "ICLR"                      # omit for arXiv-only
     year: 2026
     arxiv: "2602.10099"                # quoted! otherwise YAML reads it as a number
     code: "https://github.com/..."     # optional
     note: "One line on the geometric idea."  # optional
   ```

   Use `url:` instead of `arxiv:` when the paper isn't on arXiv.
2. Run `pip install pyyaml && python scripts/build.py`.
3. Commit `papers.yaml`, `README.md` and `papers.bib` together and open a PR. CI checks that the generated files are up to date and that there are no duplicates.
