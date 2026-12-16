# Awesome Geometric Diffusion [![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![License: CC0](https://img.shields.io/badge/License-CC0-lightgrey.svg)](LICENSE)

A curated list of **diffusion & flow-matching papers where geometry matters**: optimal transport and Schrödinger bridges, generative models on manifolds, the geometry of latent spaces (hyperspherical representation latents, unified latents, diffusability), and the geometry that trained diffusion models learn.

**103 papers + resources (114 entries)** · newest first within each section · ⭐ = essential reading · 🔎 searchable website in [`site/`](site/) (deployed with GitHub Pages).

> 🧭 **Two threads that motivated this list**
> - *Latent geometry matters*: representation-encoder latents live on a hypersphere, so Euclidean flow-matching paths cut through empty space — **[RJF](https://arxiv.org/abs/2602.10099)** fixes this with Riemannian FM + Jacobi regularization.
> - *Latents should be learned with the generator in mind*: **[Unified Latents](https://arxiv.org/abs/2602.17270)** ties the encoder's noise to the diffusion prior, giving an interpretable bound on latent bitrate.

**Contributing:** edit [`papers.yaml`](papers.yaml) (not this README), run `python scripts/build.py`, and open a PR. See [CONTRIBUTING.md](CONTRIBUTING.md). BibTeX for every paper is in [`papers.bib`](papers.bib).

## Contents

- [Resources](#resources)
  - [Surveys & Books](#surveys--books) (5)
  - [Courses & Blog Posts](#courses--blog-posts) (6)
  - [Libraries](#libraries) (5)
- [Transport: OT, Flow Matching & Bridges](#transport-ot-flow-matching--bridges)
  - [Optimal Transport & Flow Matching: Foundations](#optimal-transport--flow-matching-foundations) (9)
  - [Couplings & Straight Paths](#couplings--straight-paths) (8)
  - [Schrödinger Bridges & Entropic OT](#schrödinger-bridges--entropic-ot) (12)
  - [Theory](#theory) (3)
- [Generative Models on Manifolds](#generative-models-on-manifolds)
  - [Riemannian Diffusion & Flow Matching](#riemannian-diffusion--flow-matching) (12)
  - [Constrained Domains](#constrained-domains) (3)
  - [Discrete Data via Statistical Manifolds](#discrete-data-via-statistical-manifolds) (4)
  - [Lie Groups, Symmetry & Science](#lie-groups-symmetry--science) (7)
- [Latent-Space Geometry](#latent-space-geometry)
  - [Representation-Encoder & Hyperspherical Latents](#representation-encoder--hyperspherical-latents) (9)
  - [Unified & End-to-End Latents](#unified--end-to-end-latents) (4)
  - [Diffusability & Spectral Structure](#diffusability--spectral-structure) (5)
- [Geometry Learned by Diffusion Models](#geometry-learned-by-diffusion-models)
  - [Metrics, Geodesics & Latent Structure](#metrics-geodesics--latent-structure) (8)
  - [Manifold Hypothesis & Intrinsic Dimension](#manifold-hypothesis--intrinsic-dimension) (7)
  - [Memorization & Generalization](#memorization--generalization) (5)
  - [Manifold-Constrained Guidance](#manifold-constrained-guidance) (2)

# Resources

Where to start: surveys, lecture notes, blog posts and code libraries.

## Surveys & Books

**Geometry and Stochastic Analysis of Flow and Diffusion Models: A Survey** <br>
arXiv 2026. [[Paper](https://arxiv.org/abs/2611.12107)] <br>
<sub>Covers Riemannian/stochastic-analysis views, memorisation and the geometry of learned scores.</sub> <br>
Nov 2026

**An Introduction to Flow Matching and Diffusion Models** <br>
*Holderrieth & Erives* <br>
arXiv 2025. [[Paper](https://arxiv.org/abs/2506.02070)] <br>
<sub>MIT lecture notes.</sub> <br>
Jun 2025

**Flow Matching Guide and Code** ⭐ <br>
*Lipman et al.* <br>
arXiv 2024. [[Paper](https://arxiv.org/abs/2412.06264)] [[Github](https://github.com/facebookresearch/flow_matching)] <br>
<sub>Reference text, incl. Riemannian and discrete FM.</sub> <br>
Dec 2024

**Deep Generative Models through the Lens of the Manifold Hypothesis: A Survey and New Connections** <br>
*Loaiza-Ganem et al.* <br>
TMLR 2024. [[Paper](https://arxiv.org/abs/2404.02954)] <br>
Apr 2024

**Computational Optimal Transport** <br>
*Peyré & Cuturi* <br>
arXiv 2019. [[Paper](https://arxiv.org/abs/1803.00567)] <br>
<sub>The OT background you need.</sub> <br>
Mar 2018

## Courses & Blog Posts

**MIT 6.S184: Generative AI with Stochastic Differential Equations** <br>
*Holderrieth et al.* <br>
Course 2026. [[Website](https://diffusion.csail.mit.edu/)] <br>
<sub>Lectures, slides and labs; companion to the lecture notes under Surveys.</sub> <br>

**Generative Modelling in Latent Space** <br>
*Dieleman* <br>
Blog post 2025. [[Website](https://sander.ai/2025/04/15/latents.html)] <br>
<sub>The two-stage latent recipe, and whether end-to-end training will win.</sub> <br>

**An Introduction to Flow Matching** <br>
*Fjelde, Mathieu, Dutordoir* <br>
Blog post 2024. [[Website](https://mlg.eng.cam.ac.uk/blog/2024/01/20/flow-matching.html)] <br>
<sub>Cambridge MLG blog — from continuous normalising flows to conditional FM and OT couplings.</sub> <br>

**Diffusion is Spectral Autoregression** <br>
*Dieleman* <br>
Blog post 2024. [[Website](https://sander.ai/2024/09/02/spectral-autoregression.html)] <br>
<sub>The frequency-domain view behind the diffusability papers.</sub> <br>

**Generative Modeling by Estimating Gradients of the Data Distribution** <br>
*Song* <br>
Blog post 2021. [[Website](https://yang-song.net/blog/2021/score/)] <br>

**What are Diffusion Models?** <br>
*Weng* <br>
Blog post 2021. [[Website](https://lilianweng.github.io/posts/2021-07-11-diffusion-models/)] <br>

## Libraries

**flow_matching (PyTorch)** <br>
*Meta FAIR* <br>
Library 2024. [[Github](https://github.com/facebookresearch/flow_matching)] <br>
<sub>Continuous, discrete and Riemannian flow matching.</sub> <br>

**TorchCFM: Conditional Flow Matching** <br>
*Tong et al.* <br>
Library 2023. [[Github](https://github.com/atong01/conditional-flow-matching)] <br>
<sub>OT-CFM, Schrödinger-bridge CFM and variants.</sub> <br>

**OTT-JAX: Optimal Transport Tools** <br>
*Cuturi et al.* <br>
Library 2022. [[Github](https://github.com/ott-jax/ott)] <br>

**POT: Python Optimal Transport** <br>
*Flamary et al.* <br>
Library 2021. [[Website](https://pythonot.github.io/)] <br>
<sub>Exact, entropic and unbalanced OT solvers.</sub> <br>

**Geomstats: Computations and Statistics on Manifolds** <br>
*Miolane et al.* <br>
Library 2020. [[Github](https://github.com/geomstats/geomstats)] <br>
<sub>Exp/log maps, geodesics and metrics for many manifolds.</sub> <br>

# Transport: OT, Flow Matching & Bridges

Diffusion and flows as moving mass from noise to data — and how to make that transport cheap and straight.

## Optimal Transport & Flow Matching: Foundations

**Improving and Generalizing Flow-Based Generative Models with Minibatch Optimal Transport (OT-CFM)** ⭐ <br>
*Tong et al.* <br>
TMLR 2024. [[Paper](https://arxiv.org/abs/2302.00482)] [[Github](https://github.com/atong01/conditional-flow-matching)] <br>
Feb 2023

**Equivariant Flow Matching** <br>
*Klein, Krämer, Noé* <br>
NeurIPS 2023. [[Paper](https://arxiv.org/abs/2306.15030)] <br>
<sub>OT couplings modulo symmetry groups.</sub> <br>
Jun 2023

**Multisample Flow Matching: Straightening Flows with Minibatch Couplings** <br>
*Pooladian et al.* <br>
ICML 2023. [[Paper](https://arxiv.org/abs/2304.14772)] <br>
Apr 2023

**Stochastic Interpolants: A Unifying Framework for Flows and Diffusions** <br>
*Albergo, Boffi, Vanden-Eijnden* <br>
arXiv 2023. [[Paper](https://arxiv.org/abs/2303.08797)] <br>
Mar 2023

**Minimizing Trajectory Curvature of ODE-based Generative Models** <br>
*Lee, Kim, Ye* <br>
ICML 2023. [[Paper](https://arxiv.org/abs/2301.12003)] <br>
Jan 2023

**Flow Matching for Generative Modeling** ⭐ <br>
*Lipman, Chen, Ben-Hamu, Nickel, Le* <br>
ICLR 2023. [[Paper](https://arxiv.org/abs/2210.02747)] <br>
Oct 2022

**Building Normalizing Flows with Stochastic Interpolants** <br>
*Albergo & Vanden-Eijnden* <br>
ICLR 2023. [[Paper](https://arxiv.org/abs/2209.15571)] <br>
Sep 2022

**Flow Straight and Fast: Learning to Generate and Transfer Data with Rectified Flow** ⭐ <br>
*Liu, Gong, Liu* <br>
ICLR 2023. [[Paper](https://arxiv.org/abs/2209.03003)] [[Github](https://github.com/gnobitab/RectifiedFlow)] <br>
Sep 2022

**Understanding DDPM Latent Codes Through Optimal Transport** <br>
*Khrulkov, Ryzhakov, Chertkov, Oseledets* <br>
ICLR 2023. [[Paper](https://arxiv.org/abs/2202.07477)] <br>
Feb 2022

## Couplings & Straight Paths

> Better noise–data pairings for straighter, few-step trajectories.

**Designing Optimal Transport Flows** <br>
*Malnick, Rusanovsky, Fried, Avidan* <br>
arXiv 2026. [[Paper](https://arxiv.org/abs/2606.04092)] <br>
Jun 2026

**ODE-free Neural Flow Matching for One-Step Generative Modeling (OT-NFM)** <br>
*Shou* <br>
arXiv 2026. [[Paper](https://arxiv.org/abs/2604.06413)] <br>
Apr 2026

**COT-FM: Cluster-wise Optimal Transport Flow Matching** <br>
*Chiang et al.* <br>
CVPR 2026. [[Paper](https://arxiv.org/abs/2603.13395)] <br>
Mar 2026

**Flow Matching with Semidiscrete Couplings** <br>
*Mousavi-Hosseini, Zhang, Klein, Cuturi* <br>
arXiv 2025. [[Paper](https://arxiv.org/abs/2509.25519)] <br>
Sep 2025

**OAT-FM: Optimal Acceleration Transport for Improved Flow Matching** <br>
arXiv 2025. [[Paper](https://arxiv.org/abs/2509.24936)] <br>
Sep 2025

**Transport-Based Mean Flows for Generative Modeling (OT-MF)** <br>
arXiv 2025. [[Paper](https://arxiv.org/abs/2509.22592)] <br>
Sep 2025

**Improving the Training of Rectified Flows** <br>
*Lee, Lin, Fanti* <br>
NeurIPS 2024. [[Paper](https://arxiv.org/abs/2405.20320)] <br>
May 2024

**Optimal Flow Matching: Learning Straight Trajectories in Just One Step** <br>
*Kornilov et al.* <br>
NeurIPS 2024. [[Paper](https://arxiv.org/abs/2403.13117)] <br>
Mar 2024

## Schrödinger Bridges & Entropic OT

> Diffusion between two arbitrary distributions; the stochastic counterpart of OT.

**Twisted Schrödinger Bridge Matching** <br>
*Noble, Scheid, Janati, Moulines, Durmus* <br>
arXiv 2026. [[Paper](https://arxiv.org/abs/2607.16987)] <br>
Jul 2026

**Bridge Matching Sampler: Scalable Sampling via Generalized Fixed-Point Diffusion Matching** <br>
*Blessing et al.* <br>
arXiv 2026. [[Paper](https://arxiv.org/abs/2603.00530)] <br>
Mar 2026

**Efficient Generative Modeling beyond Memoryless Diffusion via Adjoint Schrödinger Bridge Matching (ASBM)** <br>
*Shin et al.* <br>
arXiv 2026. [[Paper](https://arxiv.org/abs/2602.15396)] <br>
Feb 2026

**LightSBB-M: Bridging Schrödinger and Bass for Generative Diffusion Modeling** <br>
*Alouadi et al.* <br>
arXiv 2026. [[Paper](https://arxiv.org/abs/2601.19312)] <br>
Jan 2026

**Generalized Schrödinger Bridge Matching** <br>
*Liu et al.* <br>
ICLR 2024. [[Paper](https://arxiv.org/abs/2310.02233)] <br>
Oct 2023

**Light Schrödinger Bridge** <br>
*Korotin, Gushchin, Burnaev* <br>
ICLR 2024. [[Paper](https://arxiv.org/abs/2310.01174)] <br>
Oct 2023

**Simulation-free Schrödinger Bridges via Score and Flow Matching** <br>
*Tong et al.* <br>
AISTATS 2024. [[Paper](https://arxiv.org/abs/2307.03672)] <br>
Jul 2023

**Diffusion Schrödinger Bridge Matching (DSBM)** ⭐ <br>
*Shi, De Bortoli, Campbell, Doucet* <br>
NeurIPS 2023. [[Paper](https://arxiv.org/abs/2303.16852)] <br>
Mar 2023

**Aligned Diffusion Schrödinger Bridges** <br>
*Somnath et al.* <br>
UAI 2023. [[Paper](https://arxiv.org/abs/2302.11419)] <br>
Feb 2023

**I²SB: Image-to-Image Schrödinger Bridge** <br>
*Liu et al.* <br>
ICML 2023. [[Paper](https://arxiv.org/abs/2302.05872)] [[Github](https://github.com/NVlabs/I2SB)] <br>
Feb 2023

**Likelihood Training of Schrödinger Bridge using Forward-Backward SDEs Theory** <br>
*Chen, Liu, Theodorou* <br>
ICLR 2022. [[Paper](https://arxiv.org/abs/2110.11291)] <br>
Oct 2021

**Diffusion Schrödinger Bridge with Applications to Score-Based Generative Modeling** ⭐ <br>
*De Bortoli, Thornton, Heng, Doucet* <br>
NeurIPS 2021. [[Paper](https://arxiv.org/abs/2106.01357)] <br>
Jun 2021

## Theory

**Flow Matching from Viewpoint of Proximal Operators** <br>
*Fukumizu et al.* <br>
arXiv 2026. [[Paper](https://arxiv.org/abs/2602.12683)] <br>
<sub>OT-CFM as an exact proximal formulation via an extended Brenier potential.</sub> <br>
Feb 2026

**Error Bounds for Flow Matching Methods** <br>
*Benton, Deligiannidis, Doucet* <br>
arXiv 2023. [[Paper](https://arxiv.org/abs/2305.16860)] <br>
May 2023

**Score-based Generative Modeling Secretly Minimizes the Wasserstein Distance** <br>
*Kwon, Fan, Lee* <br>
NeurIPS 2022. [[Paper](https://arxiv.org/abs/2212.06359)] <br>
Dec 2022

# Generative Models on Manifolds

When the data itself lives on a curved space: spheres, tori, Lie groups, the simplex, constrained sets.

## Riemannian Diffusion & Flow Matching

**Riemannian MeanFlow for One-Step Generation on Manifolds** <br>
*Zhong et al.* <br>
arXiv 2026. [[Paper](https://arxiv.org/abs/2603.10718)] <br>
Mar 2026

**Total Variation Rates for Riemannian Flow Matching** <br>
*Guan et al.* <br>
arXiv 2026. [[Paper](https://arxiv.org/abs/2602.05174)] <br>
Feb 2026

**Riemannian Variational Flow Matching for Material and Protein Design (RG-VFM)** <br>
*Zaghen et al.* <br>
ICLR 2026. [[Paper](https://arxiv.org/abs/2502.12981)] <br>
<sub>Shows RFM lacks a curvature (Jacobi-field) penalty — the origin of RJF's regularizer.</sub> <br>
Feb 2025

**Geometry-Grounded Flow Matching on Compact Manifolds** <br>
*Baheri* <br>
GRaM Workshop (PMLR 326) 2026. [[Paper](https://proceedings.mlr.press/v326/baheri26a.html)] <br>

**Metric Flow Matching for Smooth Interpolations on the Data Manifold** <br>
*Kapusniak et al.* <br>
NeurIPS 2024. [[Paper](https://arxiv.org/abs/2405.14780)] <br>
May 2024

**Generative Modeling on Manifolds Through Mixture of Riemannian Diffusion Processes** <br>
*Jo & Hwang* <br>
ICML 2024. [[Paper](https://arxiv.org/abs/2310.07216)] <br>
Oct 2023

**Manifold Diffusion Fields** <br>
*Elhag et al.* <br>
ICLR 2024. [[Paper](https://arxiv.org/abs/2305.15586)] <br>
May 2023

**Flow Matching on General Geometries (Riemannian Flow Matching)** ⭐ <br>
*Chen & Lipman* <br>
ICLR 2024. [[Paper](https://arxiv.org/abs/2302.03660)] [[Github](https://github.com/facebookresearch/riemannian-fm)] <br>
Feb 2023

**Scaling Riemannian Diffusion Models** <br>
*Lou, Xu, Farris, Ermon* <br>
NeurIPS 2023. [[Paper](https://arxiv.org/abs/2310.20030)] <br>
Oct 2023

**Riemannian Diffusion Models** <br>
*Huang, Aghajohari, Bose, Panangaden, Courville* <br>
NeurIPS 2022. [[Paper](https://arxiv.org/abs/2208.07949)] <br>
Aug 2022

**Riemannian Diffusion Schrödinger Bridge** <br>
*Thornton et al.* <br>
arXiv 2022. [[Paper](https://arxiv.org/abs/2207.03024)] <br>
Jul 2022

**Riemannian Score-Based Generative Modelling** ⭐ <br>
*De Bortoli et al.* <br>
NeurIPS 2022. [[Paper](https://arxiv.org/abs/2202.02763)] <br>
Feb 2022

## Constrained Domains

> Reflected, mirror and barrier-based diffusions on convex sets and polytopes.

**Mirror Diffusion Models for Constrained and Watermarked Generation** <br>
*Liu et al.* <br>
NeurIPS 2023. [[Paper](https://arxiv.org/abs/2310.01236)] <br>
Oct 2023

**Diffusion Models for Constrained Domains** <br>
*Fishman et al.* <br>
TMLR 2023. [[Paper](https://arxiv.org/abs/2304.05364)] <br>
Apr 2023

**Reflected Diffusion Models** <br>
*Lou & Ermon* <br>
ICML 2023. [[Paper](https://arxiv.org/abs/2304.04740)] <br>
Apr 2023

## Discrete Data via Statistical Manifolds

> Categorical and language data through Fisher–Rao geometry or the probability simplex.

**Continuous Diffusion Model for Language Modeling (RDLM)** <br>
*Jo & Hwang* <br>
NeurIPS 2025. [[Paper](https://arxiv.org/abs/2502.11564)] [[Github](https://github.com/harryjo97/RDLM)] <br>
Feb 2025

**Categorical Flow Matching on Statistical Manifolds** <br>
*Cheng et al.* <br>
NeurIPS 2024. [[Paper](https://arxiv.org/abs/2405.16441)] <br>
May 2024

**Fisher Flow Matching for Generative Modeling over Discrete Data** <br>
*Davis et al.* <br>
NeurIPS 2024. [[Paper](https://arxiv.org/abs/2405.14664)] <br>
May 2024

**Dirichlet Flow Matching with Applications to DNA Sequence Design** <br>
*Stark et al.* <br>
ICML 2024. [[Paper](https://arxiv.org/abs/2402.05841)] <br>
Feb 2024

## Lie Groups, Symmetry & Science

> SE(3)/SO(3)/torus diffusion and flows for proteins, molecules and materials.

**FlowMM: Generating Materials with Riemannian Flow Matching** <br>
*Miller et al.* <br>
ICML 2024. [[Paper](https://arxiv.org/abs/2406.04713)] <br>
Jun 2024

**SE(3)-Stochastic Flow Matching for Protein Backbone Generation (FoldFlow)** <br>
*Bose et al.* <br>
ICLR 2024. [[Paper](https://arxiv.org/abs/2310.02391)] <br>
Oct 2023

**Fast Protein Backbone Generation with SE(3) Flow Matching (FrameFlow)** <br>
*Yim et al.* <br>
arXiv 2023. [[Paper](https://arxiv.org/abs/2310.05297)] <br>
Oct 2023

**SE(3) Diffusion Model with Application to Protein Backbone Generation (FrameDiff)** ⭐ <br>
*Yim et al.* <br>
ICML 2023. [[Paper](https://arxiv.org/abs/2302.02277)] [[Github](https://github.com/jasonkyuyim/se3_diffusion)] <br>
Feb 2023

**DiffDock: Diffusion Steps, Twists, and Turns for Molecular Docking** <br>
*Corso et al.* <br>
ICLR 2023. [[Paper](https://arxiv.org/abs/2210.01776)] [[Github](https://github.com/gcorso/DiffDock)] <br>
<sub>Diffusion on R³ × SO(3) × SO(2)^m.</sub> <br>
Oct 2022

**Torsional Diffusion for Molecular Conformer Generation** <br>
*Jing et al.* <br>
NeurIPS 2022. [[Paper](https://arxiv.org/abs/2206.01729)] [[Github](https://github.com/gcorso/torsional-diffusion)] <br>
Jun 2022

**Equivariant Diffusion for Molecule Generation in 3D (EDM)** <br>
*Hoogeboom, Satorras, Vignac, Welling* <br>
ICML 2022. [[Paper](https://arxiv.org/abs/2203.17003)] <br>
Mar 2022

# Latent-Space Geometry

Which latent space should a diffusion model live in, and what shape does it have?

## Representation-Encoder & Hyperspherical Latents

> Diffusing in the feature space of DINO/SigLIP/MAE-like encoders — which lives on a hypersphere.

**Image Generation with a Sphere Encoder** <br>
arXiv 2026. [[Paper](https://arxiv.org/abs/2602.15030)] <br>
<sub>Maps images uniformly onto a sphere; few-step generation.</sub> <br>
Feb 2026

**Learning on the Manifold: Unlocking Standard Diffusion Transformers with Representation Encoders (RJF)** ⭐ <br>
*Kumar & Patel* <br>
arXiv 2026. [[Paper](https://arxiv.org/abs/2602.10099)] [[Github](https://github.com/amandpkr/RJF)] <br>
<sub>Riemannian FM (SLERP paths) + Jacobi regularization; failure of DiT on RAE latents is geometric, not capacity.</sub> <br>
Feb 2026

**Hyperspherical Autoencoder for High-Fidelity Image Reconstruction and Generation (DINO-SAE)** <br>
*Chang, Cha, Ye et al.* <br>
arXiv 2026. [[Paper](https://arxiv.org/abs/2601.22904)] <br>
<sub>Spherical latent from DINO + Riemannian FM DiT.</sub> <br>
Jan 2026

**Latent Diffusion Model without Variational Autoencoder (SVG)** <br>
*Shi et al.* <br>
arXiv 2025. [[Paper](https://arxiv.org/abs/2510.15301)] <br>
Oct 2025

**Diffusion Transformers with Representation Autoencoders (RAE)** ⭐ <br>
*Zheng, Ma, Tong, Xie* <br>
arXiv 2025. [[Paper](https://arxiv.org/abs/2510.11690)] <br>
<sub>Frozen representation encoder + trained decoder as the latent space.</sub> <br>
Oct 2025

**Diffuse and Disperse: Image Generation with Representation Regularization** <br>
*Wang & He* <br>
arXiv 2025. [[Paper](https://arxiv.org/abs/2506.09027)] <br>
<sub>Dispersive loss (contrastive-like regularization without positives).</sub> <br>
Jun 2025

**REPA-E: Unlocking VAE for End-to-End Tuning with Latent Diffusion Transformers** <br>
*Leng et al.* <br>
arXiv 2025. [[Paper](https://arxiv.org/abs/2504.10483)] <br>
Apr 2025

**Reconstruction vs. Generation: Taming Optimization Dilemma with Vision Foundation Model Aligned VAE (VA-VAE / LightningDiT)** <br>
*Yao, Yang, Wang* <br>
CVPR 2025. [[Paper](https://arxiv.org/abs/2501.01423)] [[Github](https://github.com/hustvl/LightningDiT)] <br>
Jan 2025

**Representation Alignment for Generation: Training Diffusion Transformers Is Easier Than You Think (REPA)** <br>
*Yu et al.* <br>
ICLR 2025. [[Paper](https://arxiv.org/abs/2410.06940)] [[Github](https://github.com/sihyun-yu/REPA)] <br>
Oct 2024

## Unified & End-to-End Latents

> Training the latent space jointly with the diffusion prior or the generator.

**Single-Transformer Latent Diffusion (UNIFIED)** <br>
arXiv 2026. [[Paper](https://arxiv.org/abs/2611.29064)] <br>
<sub>One DiT that encodes, generates and decodes with shared weights.</sub> <br>
Nov 2026

**End-to-End Training for Unified Tokenization and Latent Denoising (UNITE)** <br>
*Duggal et al.* <br>
arXiv 2026. [[Paper](https://arxiv.org/abs/2603.22283)] <br>
Mar 2026

**Unified Latents (UL): How to Train Your Latents** ⭐ <br>
*Heek, Hoogeboom, Mensink, Salimans* <br>
arXiv 2026. [[Paper](https://arxiv.org/abs/2602.17270)] <br>
<sub>Encoder noise tied to the diffusion prior's minimum noise level → tight bound on latent bitrate.</sub> <br>
Feb 2026

**MUNI: Multimodal Unified Latent Diffusion for Coherent Any-to-Any Generation** <br>
*Yeo, Min, Sung* <br>
NeurIPS 2026. [[Paper](https://neurips.cc/virtual/2026/poster/154839)] <br>

## Diffusability & Spectral Structure

> What makes a latent space easy to diffuse in: spectra, equivariance, Fisher geometry.

**Diffusing in the Right Space: A Systematic Study of Latent Diffusability** <br>
*Zhong et al.* <br>
arXiv 2026. [[Paper](https://arxiv.org/abs/2606.03578)] <br>
<sub>Compares semantic, equivariance, uniformity, spectral and manifold-continuity explanations.</sub> <br>
Jun 2026

**Understanding Latent Diffusability via Fisher Geometry** <br>
arXiv 2026. [[Paper](https://arxiv.org/abs/2604.02751)] <br>
<sub>Diffusability measured by the rate of change of MMSE along the trajectory.</sub> <br>
Apr 2026

**Spectrum Matching: a Unified Perspective for Superior Diffusability in Latent Diffusion** <br>
*Ning et al.* <br>
arXiv 2026. [[Paper](https://arxiv.org/abs/2603.14645)] <br>
Mar 2026

**Improving the Diffusability of Autoencoders** <br>
*Skorokhodov et al.* <br>
ICML 2025. [[Paper](https://arxiv.org/abs/2502.14831)] [[Github](https://github.com/snap-research/diffusability)] <br>
<sub>Spectral analysis of latents; scale-equivariance regularization.</sub> <br>
Feb 2025

**EQ-VAE: Equivariance Regularized Latent Space for Improved Generative Image Modeling** <br>
*Kouzelis et al.* <br>
ICML 2025. [[Paper](https://arxiv.org/abs/2502.09509)] <br>
Feb 2025

# Geometry Learned by Diffusion Models

What geometry does a trained diffusion model discover and induce?

## Metrics, Geodesics & Latent Structure

> Pullback, score-based and Fisher–Rao metrics; h-space; interpolation along the data manifold.

**The Spacetime of Diffusion Models: An Information Geometry Perspective** <br>
*Karczewski, Heinonen, Pouplin, Hauberg, Garg* <br>
ICLR 2026. [[Paper](https://arxiv.org/abs/2505.17517)] <br>
May 2025

**Be Tangential to Manifold: Discovering Riemannian Metric for Diffusion Models** <br>
*Saito & Matsubara* <br>
arXiv 2025. [[Paper](https://arxiv.org/abs/2510.05509)] <br>
Oct 2025

**What's Inside Your Diffusion Model? A Score-Based Riemannian Metric to Explore the Data Manifold** <br>
*Azeglio & Di Bernardo* <br>
arXiv 2025. [[Paper](https://arxiv.org/abs/2505.11128)] <br>
May 2025

**Diffusion Models as Cartoonists! The Curious Case of High Density Regions** <br>
*Karczewski et al.* <br>
ICLR 2025. [[Paper](https://arxiv.org/abs/2411.01293)] <br>
Nov 2024

**Isometric Representation Learning for Disentangled Latent Space of Diffusion Models** <br>
*Hahm et al.* <br>
ICML 2024. [[Paper](https://arxiv.org/abs/2407.11451)] <br>
Jul 2024

**Understanding the Latent Space of Diffusion Models through the Lens of Riemannian Geometry** ⭐ <br>
*Park et al.* <br>
NeurIPS 2023. [[Paper](https://arxiv.org/abs/2307.12868)] <br>
Jul 2023

**A Geometric Perspective on Diffusion Models** <br>
*Chen et al.* <br>
arXiv 2023. [[Paper](https://arxiv.org/abs/2305.19947)] <br>
May 2023

**Diffusion Models Already Have a Semantic Latent Space (h-space)** <br>
*Kwon, Jeong, Uh* <br>
ICLR 2023. [[Paper](https://arxiv.org/abs/2210.10960)] <br>
Oct 2022

## Manifold Hypothesis & Intrinsic Dimension

> Convergence on low-dimensional data, LID estimation, and why denoisers should predict clean data.

**Back to Basics: Let Denoising Generative Models Denoise (JiT)** <br>
*Li & He* <br>
arXiv 2025. [[Paper](https://arxiv.org/abs/2511.13720)] <br>
<sub>Manifold argument for x-prediction in high-dimensional pixel space.</sub> <br>
Nov 2025

**Diffusion Models and the Manifold Hypothesis: Log-Domain Smoothing is Geometry Adaptive** <br>
arXiv 2025. [[Paper](https://arxiv.org/abs/2510.02305)] <br>
Oct 2025

**Manifolds, Random Matrices and Spectral Gaps: The Geometric Phases of Generative Diffusion** <br>
*Ventura et al.* <br>
arXiv 2024. [[Paper](https://arxiv.org/abs/2410.05898)] <br>
Oct 2024

**A Geometric View of Data Complexity: Efficient Local Intrinsic Dimension Estimation with Diffusion Models (FLIPD)** <br>
*Kamkari et al.* <br>
NeurIPS 2024. [[Paper](https://arxiv.org/abs/2406.03537)] <br>
Jun 2024

**Diffusion Models Encode the Intrinsic Dimension of Data Manifolds** <br>
*Stanczuk et al.* <br>
ICML 2024. [[Paper](https://arxiv.org/abs/2212.12611)] <br>
Dec 2022

**Convergence of Denoising Diffusion Models under the Manifold Hypothesis** <br>
*De Bortoli* <br>
TMLR 2022. [[Paper](https://arxiv.org/abs/2208.05314)] <br>
Aug 2022

**Score-Based Generative Models Detect Manifolds** ⭐ <br>
*Pidstrigach* <br>
NeurIPS 2022. [[Paper](https://arxiv.org/abs/2206.01018)] <br>
Jun 2022

## Memorization & Generalization

> When does the learned manifold collapse onto training points?

**Localizing Memorized Regions in Diffusion Models via Coordinate-Wise Curvature Differences** <br>
arXiv 2026. [[Paper](https://arxiv.org/abs/2605.26756)] <br>
May 2026

**Manifold Generalization Provably Proceeds Memorization in Diffusion Models** <br>
*Shen, Hsieh, He* <br>
ICLR 2026. [[Paper](https://arxiv.org/abs/2603.23792)] <br>
Mar 2026

**A Geometric Framework for Understanding Memorization in Generative Models** ⭐ <br>
*Ross et al.* <br>
ICLR 2025. [[Paper](https://arxiv.org/abs/2411.00113)] <br>
Nov 2024

**Losing Dimensions: Geometric Memorization in Generative Diffusion** <br>
*Achilli et al.* <br>
arXiv 2024. [[Paper](https://arxiv.org/abs/2410.08727)] <br>
Oct 2024

**Generalization in Diffusion Models Arises from Geometry-Adaptive Harmonic Representations** <br>
*Kadkhodaie, Guth, Simoncelli, Mallat* <br>
ICLR 2024. [[Paper](https://arxiv.org/abs/2310.02557)] <br>
Oct 2023

## Manifold-Constrained Guidance

> Keeping guided samples and inverse-problem solutions on the data manifold.

**Manifold Preserving Guided Diffusion (MPGD)** <br>
*He et al.* <br>
ICLR 2024. [[Paper](https://arxiv.org/abs/2311.16424)] <br>
Nov 2023

**Improving Diffusion Models for Inverse Problems using Manifold Constraints (MCG)** <br>
*Chung, Sim, Ryu, Ye* <br>
NeurIPS 2022. [[Paper](https://arxiv.org/abs/2206.00941)] <br>
Jun 2022

## Related lists

- [Awesome-Diffusion-Models](https://github.com/diff-usion/Awesome-Diffusion-Models)

## License

[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](https://creativecommons.org/publicdomain/zero/1.0/) — to the extent possible under law, the contributors have waived all copyright to this list.
