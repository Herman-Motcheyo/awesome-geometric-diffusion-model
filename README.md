# Awesome Geometric Diffusion [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

A curated list of **diffusion & flow-matching papers where geometry matters**: optimal transport and Schrödinger bridges, Riemannian / manifold-valued generative models, the geometry of latent spaces (hyperspherical representation latents, unified latents, diffusability), and the manifold hypothesis.

**103 papers** · newest first within each section.

> 🧭 **Two threads that motivated this list**
> - *Latent geometry matters*: representation-encoder latents live on a hypersphere, so Euclidean flow-matching paths cut through empty space — **[RJF](https://arxiv.org/abs/2602.10099)** fixes this with Riemannian FM + Jacobi regularization.
> - *Latents should be learned with the generator in mind*: **[Unified Latents](https://arxiv.org/abs/2602.17270)** ties the encoder's noise to the diffusion prior, giving an interpretable bound on latent bitrate.

**Contributing:** edit [`papers.yaml`](papers.yaml) (not this README), run `python scripts/build.py`, and open a PR. See [CONTRIBUTING.md](CONTRIBUTING.md). BibTeX for every entry is in [`papers.bib`](papers.bib).

## Contents

- [Surveys, Tutorials & Books](#surveys-tutorials--books) (5)
- [Representation-Encoder & Hyperspherical Latents](#representation-encoder--hyperspherical-latents) (9)
- [Learning the Latent Space: Unified Latents, Diffusability & Spectral Geometry](#learning-the-latent-space-unified-latents-diffusability--spectral-geometry) (10)
- [Optimal Transport, Flow Matching & Straight Paths](#optimal-transport-flow-matching--straight-paths) (20)
- [Schrödinger Bridges & Entropic OT](#schrödinger-bridges--entropic-ot) (12)
- [Riemannian & Constrained-Domain Diffusion / Flows](#riemannian--constrained-domain-diffusion--flows) (15)
- [Geometry of Diffusion Models (latent/noise space, metrics, geodesics)](#geometry-of-diffusion-models-latentnoise-space-metrics-geodesics) (8)
- [Manifold Hypothesis, Intrinsic Dimension & Memorization](#manifold-hypothesis-intrinsic-dimension--memorization) (11)
- [Manifold-Constrained Guidance & Inverse Problems](#manifold-constrained-guidance--inverse-problems) (2)
- [Discrete Data via Statistical Manifolds & the Simplex](#discrete-data-via-statistical-manifolds--the-simplex) (4)
- [Lie Groups, Symmetry & Scientific Geometry](#lie-groups-symmetry--scientific-geometry) (7)

## Surveys, Tutorials & Books

> Start here.

- **[Geometry and Stochastic Analysis of Flow and Diffusion Models: A Survey](https://arxiv.org/abs/2611.12107)** — *arXiv 2026*
  <br><sub>Covers Riemannian/stochastic-analysis views, memorisation and the geometry of learned scores.</sub>
- **[An Introduction to Flow Matching and Diffusion Models](https://arxiv.org/abs/2506.02070)** — Holderrieth & Erives · *arXiv 2025*
  <br><sub>MIT lecture notes.</sub>
- **[Flow Matching Guide and Code](https://arxiv.org/abs/2412.06264)** — Lipman et al. · *arXiv 2024* · [[code]](https://github.com/facebookresearch/flow_matching)
  <br><sub>Reference text, incl. Riemannian and discrete FM.</sub>
- **[Deep Generative Models through the Lens of the Manifold Hypothesis: A Survey and New Connections](https://arxiv.org/abs/2404.02954)** — Loaiza-Ganem et al. · *TMLR 2024*
- **[Computational Optimal Transport](https://arxiv.org/abs/1803.00567)** — Peyré & Cuturi · *arXiv 2019*
  <br><sub>The OT background you need.</sub>

## Representation-Encoder & Hyperspherical Latents

> Diffusing in the feature space of DINO/SigLIP/MAE-like encoders, and why its geometry (hypersphere) matters.

- **[Image Generation with a Sphere Encoder](https://arxiv.org/abs/2602.15030)** — *arXiv 2026*
  <br><sub>Maps images uniformly onto a sphere; few-step generation.</sub>
- **[Learning on the Manifold: Unlocking Standard Diffusion Transformers with Representation Encoders (RJF)](https://arxiv.org/abs/2602.10099)** — Kumar & Patel · *arXiv 2026* · [[code]](https://github.com/amandpkr/RJF)
  <br><sub>Riemannian FM (SLERP paths) + Jacobi regularization; failure of DiT on RAE latents is geometric, not capacity.</sub>
- **[Hyperspherical Autoencoder for High-Fidelity Image Reconstruction and Generation (DINO-SAE)](https://arxiv.org/abs/2601.22904)** — Chang, Cha, Ye et al. · *arXiv 2026*
  <br><sub>Spherical latent from DINO + Riemannian FM DiT.</sub>
- **[Latent Diffusion Model without Variational Autoencoder (SVG)](https://arxiv.org/abs/2510.15301)** — Shi et al. · *arXiv 2025*
- **[Diffusion Transformers with Representation Autoencoders (RAE)](https://arxiv.org/abs/2510.11690)** — Zheng, Ma, Tong, Xie · *arXiv 2025*
  <br><sub>Frozen representation encoder + trained decoder as the latent space.</sub>
- **[Diffuse and Disperse: Image Generation with Representation Regularization](https://arxiv.org/abs/2506.09027)** — Wang & He · *arXiv 2025*
  <br><sub>Dispersive loss (contrastive-like regularization without positives).</sub>
- **[REPA-E: Unlocking VAE for End-to-End Tuning with Latent Diffusion Transformers](https://arxiv.org/abs/2504.10483)** — Leng et al. · *arXiv 2025*
- **[Reconstruction vs. Generation: Taming Optimization Dilemma with Vision Foundation Model Aligned VAE (VA-VAE / LightningDiT)](https://arxiv.org/abs/2501.01423)** — Yao, Yang, Wang · *CVPR 2025* · [[code]](https://github.com/hustvl/LightningDiT)
- **[Representation Alignment for Generation: Training Diffusion Transformers Is Easier Than You Think (REPA)](https://arxiv.org/abs/2410.06940)** — Yu et al. · *ICLR 2025* · [[code]](https://github.com/sihyun-yu/REPA)

## Learning the Latent Space: Unified Latents, Diffusability & Spectral Geometry

> What makes a latent space easy to diffuse in — and training it jointly with the generator.

- **[Single-Transformer Latent Diffusion (UNIFIED)](https://arxiv.org/abs/2611.29064)** — *arXiv 2026*
  <br><sub>One DiT that encodes, generates and decodes with shared weights.</sub>
- **[Diffusing in the Right Space: A Systematic Study of Latent Diffusability](https://arxiv.org/abs/2606.03578)** — Zhong et al. · *arXiv 2026*
  <br><sub>Compares semantic, equivariance, uniformity, spectral and manifold-continuity explanations.</sub>
- **[Understanding Latent Diffusability via Fisher Geometry](https://arxiv.org/abs/2604.02751)** — *arXiv 2026*
  <br><sub>Diffusability measured by the rate of change of MMSE along the trajectory.</sub>
- **[End-to-End Training for Unified Tokenization and Latent Denoising (UNITE)](https://arxiv.org/abs/2603.22283)** — Duggal et al. · *arXiv 2026*
- **[Spectrum Matching: a Unified Perspective for Superior Diffusability in Latent Diffusion](https://arxiv.org/abs/2603.14645)** — Ning et al. · *arXiv 2026*
- **[Unified Latents (UL): How to Train Your Latents](https://arxiv.org/abs/2602.17270)** — Heek, Hoogeboom, Mensink, Salimans · *arXiv 2026*
  <br><sub>Encoder noise tied to the diffusion prior's minimum noise level → tight bound on latent bitrate.</sub>
- **[MUNI: Multimodal Unified Latent Diffusion for Coherent Any-to-Any Generation](https://neurips.cc/virtual/2026/poster/154839)** — Yeo, Min, Sung · *NeurIPS 2026*
- **[Back to Basics: Let Denoising Generative Models Denoise (JiT)](https://arxiv.org/abs/2511.13720)** — Li & He · *arXiv 2025*
  <br><sub>Manifold argument for x-prediction in high-dimensional pixel space.</sub>
- **[Improving the Diffusability of Autoencoders](https://arxiv.org/abs/2502.14831)** — Skorokhodov et al. · *ICML 2025* · [[code]](https://github.com/snap-research/diffusability)
  <br><sub>Spectral analysis of latents; scale-equivariance regularization.</sub>
- **[EQ-VAE: Equivariance Regularized Latent Space for Improved Generative Image Modeling](https://arxiv.org/abs/2502.09509)** — Kouzelis et al. · *ICML 2025*

## Optimal Transport, Flow Matching & Straight Paths

> Couplings, straightness, and the OT view of diffusion/flow models.

- **[Designing Optimal Transport Flows](https://arxiv.org/abs/2606.04092)** — Malnick, Rusanovsky, Fried, Avidan · *arXiv 2026*
- **[ODE-free Neural Flow Matching for One-Step Generative Modeling (OT-NFM)](https://arxiv.org/abs/2604.06413)** — Shou · *arXiv 2026*
- **[COT-FM: Cluster-wise Optimal Transport Flow Matching](https://arxiv.org/abs/2603.13395)** — Chiang et al. · *CVPR 2026*
- **[Flow Matching from Viewpoint of Proximal Operators](https://arxiv.org/abs/2602.12683)** — Fukumizu et al. · *arXiv 2026*
  <br><sub>OT-CFM as an exact proximal formulation via an extended Brenier potential.</sub>
- **[Flow Matching with Semidiscrete Couplings](https://arxiv.org/abs/2509.25519)** — Mousavi-Hosseini, Zhang, Klein, Cuturi · *arXiv 2025*
- **[OAT-FM: Optimal Acceleration Transport for Improved Flow Matching](https://arxiv.org/abs/2509.24936)** — *arXiv 2025*
- **[Transport-Based Mean Flows for Generative Modeling (OT-MF)](https://arxiv.org/abs/2509.22592)** — *arXiv 2025*
- **[Improving the Training of Rectified Flows](https://arxiv.org/abs/2405.20320)** — Lee, Lin, Fanti · *NeurIPS 2024*
- **[Optimal Flow Matching: Learning Straight Trajectories in Just One Step](https://arxiv.org/abs/2403.13117)** — Kornilov et al. · *NeurIPS 2024*
- **[Improving and Generalizing Flow-Based Generative Models with Minibatch Optimal Transport (OT-CFM)](https://arxiv.org/abs/2302.00482)** — Tong et al. · *TMLR 2024* · [[code]](https://github.com/atong01/conditional-flow-matching)
- **[Equivariant Flow Matching](https://arxiv.org/abs/2306.15030)** — Klein, Krämer, Noé · *NeurIPS 2023*
  <br><sub>OT couplings modulo symmetry groups.</sub>
- **[Error Bounds for Flow Matching Methods](https://arxiv.org/abs/2305.16860)** — Benton, Deligiannidis, Doucet · *arXiv 2023*
- **[Multisample Flow Matching: Straightening Flows with Minibatch Couplings](https://arxiv.org/abs/2304.14772)** — Pooladian et al. · *ICML 2023*
- **[Stochastic Interpolants: A Unifying Framework for Flows and Diffusions](https://arxiv.org/abs/2303.08797)** — Albergo, Boffi, Vanden-Eijnden · *arXiv 2023*
- **[Minimizing Trajectory Curvature of ODE-based Generative Models](https://arxiv.org/abs/2301.12003)** — Lee, Kim, Ye · *ICML 2023*
- **[Flow Matching for Generative Modeling](https://arxiv.org/abs/2210.02747)** — Lipman, Chen, Ben-Hamu, Nickel, Le · *ICLR 2023*
- **[Building Normalizing Flows with Stochastic Interpolants](https://arxiv.org/abs/2209.15571)** — Albergo & Vanden-Eijnden · *ICLR 2023*
- **[Flow Straight and Fast: Learning to Generate and Transfer Data with Rectified Flow](https://arxiv.org/abs/2209.03003)** — Liu, Gong, Liu · *ICLR 2023* · [[code]](https://github.com/gnobitab/RectifiedFlow)
- **[Understanding DDPM Latent Codes Through Optimal Transport](https://arxiv.org/abs/2202.07477)** — Khrulkov, Ryzhakov, Chertkov, Oseledets · *ICLR 2023*
- **[Score-based Generative Modeling Secretly Minimizes the Wasserstein Distance](https://arxiv.org/abs/2212.06359)** — Kwon, Fan, Lee · *NeurIPS 2022*

## Schrödinger Bridges & Entropic OT

> Diffusion between two arbitrary distributions; the stochastic counterpart of OT.

- **[Twisted Schrödinger Bridge Matching](https://arxiv.org/abs/2607.16987)** — Noble, Scheid, Janati, Moulines, Durmus · *arXiv 2026*
- **[Bridge Matching Sampler: Scalable Sampling via Generalized Fixed-Point Diffusion Matching](https://arxiv.org/abs/2603.00530)** — Blessing et al. · *arXiv 2026*
- **[Efficient Generative Modeling beyond Memoryless Diffusion via Adjoint Schrödinger Bridge Matching (ASBM)](https://arxiv.org/abs/2602.15396)** — Shin et al. · *arXiv 2026*
- **[LightSBB-M: Bridging Schrödinger and Bass for Generative Diffusion Modeling](https://arxiv.org/abs/2601.19312)** — Alouadi et al. · *arXiv 2026*
- **[Generalized Schrödinger Bridge Matching](https://arxiv.org/abs/2310.02233)** — Liu et al. · *ICLR 2024*
- **[Light Schrödinger Bridge](https://arxiv.org/abs/2310.01174)** — Korotin, Gushchin, Burnaev · *ICLR 2024*
- **[Simulation-free Schrödinger Bridges via Score and Flow Matching](https://arxiv.org/abs/2307.03672)** — Tong et al. · *AISTATS 2024*
- **[Diffusion Schrödinger Bridge Matching (DSBM)](https://arxiv.org/abs/2303.16852)** — Shi, De Bortoli, Campbell, Doucet · *NeurIPS 2023*
- **[Aligned Diffusion Schrödinger Bridges](https://arxiv.org/abs/2302.11419)** — Somnath et al. · *UAI 2023*
- **[I²SB: Image-to-Image Schrödinger Bridge](https://arxiv.org/abs/2302.05872)** — Liu et al. · *ICML 2023* · [[code]](https://github.com/NVlabs/I2SB)
- **[Likelihood Training of Schrödinger Bridge using Forward-Backward SDEs Theory](https://arxiv.org/abs/2110.11291)** — Chen, Liu, Theodorou · *ICLR 2022*
- **[Diffusion Schrödinger Bridge with Applications to Score-Based Generative Modeling](https://arxiv.org/abs/2106.01357)** — De Bortoli, Thornton, Heng, Doucet · *NeurIPS 2021*

## Riemannian & Constrained-Domain Diffusion / Flows

> Generative models whose state space is a manifold (spheres, tori, SO(3), hyperbolic, constrained sets).

- **[Riemannian MeanFlow for One-Step Generation on Manifolds](https://arxiv.org/abs/2603.10718)** — Zhong et al. · *arXiv 2026*
- **[Total Variation Rates for Riemannian Flow Matching](https://arxiv.org/abs/2602.05174)** — Guan et al. · *arXiv 2026*
- **[Riemannian Variational Flow Matching for Material and Protein Design (RG-VFM)](https://arxiv.org/abs/2502.12981)** — Zaghen et al. · *ICLR 2026*
  <br><sub>Shows RFM lacks a curvature (Jacobi-field) penalty — the origin of RJF's regularizer.</sub>
- **[Geometry-Grounded Flow Matching on Compact Manifolds](https://proceedings.mlr.press/v326/baheri26a.html)** — Baheri · *GRaM Workshop (PMLR 326) 2026*
- **[Metric Flow Matching for Smooth Interpolations on the Data Manifold](https://arxiv.org/abs/2405.14780)** — Kapusniak et al. · *NeurIPS 2024*
- **[Generative Modeling on Manifolds Through Mixture of Riemannian Diffusion Processes](https://arxiv.org/abs/2310.07216)** — Jo & Hwang · *ICML 2024*
- **[Manifold Diffusion Fields](https://arxiv.org/abs/2305.15586)** — Elhag et al. · *ICLR 2024*
- **[Flow Matching on General Geometries (Riemannian Flow Matching)](https://arxiv.org/abs/2302.03660)** — Chen & Lipman · *ICLR 2024* · [[code]](https://github.com/facebookresearch/riemannian-fm)
- **[Scaling Riemannian Diffusion Models](https://arxiv.org/abs/2310.20030)** — Lou, Xu, Farris, Ermon · *NeurIPS 2023*
- **[Mirror Diffusion Models for Constrained and Watermarked Generation](https://arxiv.org/abs/2310.01236)** — Liu et al. · *NeurIPS 2023*
- **[Diffusion Models for Constrained Domains](https://arxiv.org/abs/2304.05364)** — Fishman et al. · *TMLR 2023*
- **[Reflected Diffusion Models](https://arxiv.org/abs/2304.04740)** — Lou & Ermon · *ICML 2023*
- **[Riemannian Diffusion Models](https://arxiv.org/abs/2208.07949)** — Huang, Aghajohari, Bose, Panangaden, Courville · *NeurIPS 2022*
- **[Riemannian Diffusion Schrödinger Bridge](https://arxiv.org/abs/2207.03024)** — Thornton et al. · *arXiv 2022*
- **[Riemannian Score-Based Generative Modelling](https://arxiv.org/abs/2202.02763)** — De Bortoli et al. · *NeurIPS 2022*

## Geometry of Diffusion Models (latent/noise space, metrics, geodesics)

> What geometry does a trained diffusion model induce? Pullback metrics, Fisher-Rao, h-space.

- **[The Spacetime of Diffusion Models: An Information Geometry Perspective](https://arxiv.org/abs/2505.17517)** — Karczewski, Heinonen, Pouplin, Hauberg, Garg · *ICLR 2026*
- **[Be Tangential to Manifold: Discovering Riemannian Metric for Diffusion Models](https://arxiv.org/abs/2510.05509)** — Saito & Matsubara · *arXiv 2025*
- **[What's Inside Your Diffusion Model? A Score-Based Riemannian Metric to Explore the Data Manifold](https://arxiv.org/abs/2505.11128)** — Azeglio & Di Bernardo · *arXiv 2025*
- **[Diffusion Models as Cartoonists! The Curious Case of High Density Regions](https://arxiv.org/abs/2411.01293)** — Karczewski et al. · *ICLR 2025*
- **[Isometric Representation Learning for Disentangled Latent Space of Diffusion Models](https://arxiv.org/abs/2407.11451)** — Hahm et al. · *ICML 2024*
- **[Understanding the Latent Space of Diffusion Models through the Lens of Riemannian Geometry](https://arxiv.org/abs/2307.12868)** — Park et al. · *NeurIPS 2023*
- **[A Geometric Perspective on Diffusion Models](https://arxiv.org/abs/2305.19947)** — Chen et al. · *arXiv 2023*
- **[Diffusion Models Already Have a Semantic Latent Space (h-space)](https://arxiv.org/abs/2210.10960)** — Kwon, Jeong, Uh · *ICLR 2023*

## Manifold Hypothesis, Intrinsic Dimension & Memorization

> Diffusion models on low-dimensional data manifolds: convergence, LID estimation, generalization vs memorization.

- **[Localizing Memorized Regions in Diffusion Models via Coordinate-Wise Curvature Differences](https://arxiv.org/abs/2605.26756)** — *arXiv 2026*
- **[Manifold Generalization Provably Proceeds Memorization in Diffusion Models](https://arxiv.org/abs/2603.23792)** — Shen, Hsieh, He · *ICLR 2026*
- **[Diffusion Models and the Manifold Hypothesis: Log-Domain Smoothing is Geometry Adaptive](https://arxiv.org/abs/2510.02305)** — *arXiv 2025*
- **[A Geometric Framework for Understanding Memorization in Generative Models](https://arxiv.org/abs/2411.00113)** — Ross et al. · *ICLR 2025*
- **[Losing Dimensions: Geometric Memorization in Generative Diffusion](https://arxiv.org/abs/2410.08727)** — Achilli et al. · *arXiv 2024*
- **[Manifolds, Random Matrices and Spectral Gaps: The Geometric Phases of Generative Diffusion](https://arxiv.org/abs/2410.05898)** — Ventura et al. · *arXiv 2024*
- **[A Geometric View of Data Complexity: Efficient Local Intrinsic Dimension Estimation with Diffusion Models (FLIPD)](https://arxiv.org/abs/2406.03537)** — Kamkari et al. · *NeurIPS 2024*
- **[Generalization in Diffusion Models Arises from Geometry-Adaptive Harmonic Representations](https://arxiv.org/abs/2310.02557)** — Kadkhodaie, Guth, Simoncelli, Mallat · *ICLR 2024*
- **[Diffusion Models Encode the Intrinsic Dimension of Data Manifolds](https://arxiv.org/abs/2212.12611)** — Stanczuk et al. · *ICML 2024*
- **[Convergence of Denoising Diffusion Models under the Manifold Hypothesis](https://arxiv.org/abs/2208.05314)** — De Bortoli · *TMLR 2022*
- **[Score-Based Generative Models Detect Manifolds](https://arxiv.org/abs/2206.01018)** — Pidstrigach · *NeurIPS 2022*

## Manifold-Constrained Guidance & Inverse Problems

- **[Manifold Preserving Guided Diffusion (MPGD)](https://arxiv.org/abs/2311.16424)** — He et al. · *ICLR 2024*
- **[Improving Diffusion Models for Inverse Problems using Manifold Constraints (MCG)](https://arxiv.org/abs/2206.00941)** — Chung, Sim, Ryu, Ye · *NeurIPS 2022*

## Discrete Data via Statistical Manifolds & the Simplex

> Categorical/language data handled through Fisher-Rao geometry or the probability simplex.

- **[Continuous Diffusion Model for Language Modeling (RDLM)](https://arxiv.org/abs/2502.11564)** — Jo & Hwang · *NeurIPS 2025* · [[code]](https://github.com/harryjo97/RDLM)
- **[Categorical Flow Matching on Statistical Manifolds](https://arxiv.org/abs/2405.16441)** — Cheng et al. · *NeurIPS 2024*
- **[Fisher Flow Matching for Generative Modeling over Discrete Data](https://arxiv.org/abs/2405.14664)** — Davis et al. · *NeurIPS 2024*
- **[Dirichlet Flow Matching with Applications to DNA Sequence Design](https://arxiv.org/abs/2402.05841)** — Stark et al. · *ICML 2024*

## Lie Groups, Symmetry & Scientific Geometry

> SE(3)/SO(3)/torus diffusion and flows for proteins, molecules and materials.

- **[FlowMM: Generating Materials with Riemannian Flow Matching](https://arxiv.org/abs/2406.04713)** — Miller et al. · *ICML 2024*
- **[SE(3)-Stochastic Flow Matching for Protein Backbone Generation (FoldFlow)](https://arxiv.org/abs/2310.02391)** — Bose et al. · *ICLR 2024*
- **[Fast Protein Backbone Generation with SE(3) Flow Matching (FrameFlow)](https://arxiv.org/abs/2310.05297)** — Yim et al. · *arXiv 2023*
- **[SE(3) Diffusion Model with Application to Protein Backbone Generation (FrameDiff)](https://arxiv.org/abs/2302.02277)** — Yim et al. · *ICML 2023* · [[code]](https://github.com/jasonkyuyim/se3_diffusion)
- **[DiffDock: Diffusion Steps, Twists, and Turns for Molecular Docking](https://arxiv.org/abs/2210.01776)** — Corso et al. · *ICLR 2023* · [[code]](https://github.com/gcorso/DiffDock)
  <br><sub>Diffusion on R³ × SO(3) × SO(2)^m.</sub>
- **[Torsional Diffusion for Molecular Conformer Generation](https://arxiv.org/abs/2206.01729)** — Jing et al. · *NeurIPS 2022* · [[code]](https://github.com/gcorso/torsional-diffusion)
- **[Equivariant Diffusion for Molecule Generation in 3D (EDM)](https://arxiv.org/abs/2203.17003)** — Hoogeboom, Satorras, Vignac, Welling · *ICML 2022*

## Related lists

- [Awesome-Diffusion-Models](https://github.com/diff-usion/Awesome-Diffusion-Models)

## License

[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](https://creativecommons.org/publicdomain/zero/1.0/) — to the extent possible under law, the contributors have waived all copyright to this list.
