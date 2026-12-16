# Contributing

Thanks for helping! The list lives in **`papers.yaml`** — `README.md`, `papers.bib` and the website (`site/index.html`) are generated.

## Scope

A paper fits if **geometry is central** to a diffusion / flow-matching / bridge model, e.g.:

- optimal transport, couplings, straight paths, Schrödinger bridges;
- generative models on manifolds (spheres, Lie groups, hyperbolic, simplex, constrained domains);
- geometry of latent spaces (hyperspherical / representation latents, diffusability, unified or end-to-end latents);
- geometry *induced* by diffusion models (metrics, geodesics, intrinsic dimension, memorization).

Applications that only *use* a standard diffusion model are out of scope.

## Adding a paper

The list has two levels: **groups** (Resources, Transport, Manifolds, Latent-Space Geometry, Geometry Learned by Diffusion Models) that contain **sections**. Add your entry under the right section in `papers.yaml`:

```yaml
- title: "Paper Title (Acronym)"
  authors: "First, Second, Third"     # or "First et al."
  venue: "ICLR"                        # omit for arXiv-only
  year: 2026
  arxiv: "2602.10099"                  # quoted! otherwise YAML reads it as a number
  code: "https://github.com/..."       # optional -> [Github]
  project: "https://..."               # optional -> [Project]
  note: "One line on the geometric idea."   # optional
  key: true                            # optional: mark as essential reading
```

- Use `url:` instead of `arxiv:` when the paper isn't on arXiv.
- Blog posts, courses and libraries use `kind: post | course | library` with `url:`.
- Order inside a section doesn't matter: entries are shown newest first (arXiv month when available).
- A new section needs an `id` (lowercase, hyphens), a `title`, a `short` name for the sidebar and, ideally, a one-line `description`.

Then run `pip install pyyaml && python scripts/build.py` and commit `papers.yaml`, `README.md`, `papers.bib` and `site/index.html` together. CI checks that the generated files are up to date and that there are no duplicates.

## Website

The site is deployed to GitHub Pages by `.github/workflows/pages.yml` on every push to `main`.
One-time setup: **Settings → Pages → Source: GitHub Actions**. Set `repo_url` in `papers.yaml` to show a GitHub link on the site.
The page design lives in `scripts/site_template.html`.
