# Adaptive compound recalibration under comparable, unknown output laws

Research note v0.1, December 2, 2026. Jingkun Zhang (Independent Researcher, ORCID 0009-0002-5055-2527).

We address the comparable-density regime of Li and Yang (2026), Section 6.2 problem 6. For independent Bernoulli-labelled observations under different non-atomic output laws with densities uniformly bounded above and below relative to a common law, the compound minimax risk retains the common-design order. A single adaptive estimator uses only observed pairs and task/sample counts, without knowing the laws, overlap constants or heterogeneity radii. Matching lower bounds hold for each fixed comparable design tuple. Computational efficiency, arbitrary non-overlap, atomic laws and empirical climate-data performance remain outside scope.

Source problem: X. Li and C. Yang, *Recalibrating Many Questions with Few Labels: Minimax Rates and Identification Limits*, [arXiv:2610.18488v1](https://arxiv.org/abs/2610.18488v1), Section 6.2 problem 6. We credit classical monotone entropy, Jordan decomposition, concentration and Assouad testing.

- main.pdf and main.tex: proof and source.
- verify.py: finite corroboration, run with Python 3.
- CHECKS.txt and PRIOR_ART.md: checks, provenance and scope.
- SHA256SUMS: payload hashes, excluding itself and ZIP.

The analytical argument, not finite tests, establishes the theorem. No external peer review, certified worldwide priority or climate-data validation is claimed. ChatGPT assisted with proof development, verification and manuscript preparation; AI systems are not scholarly authors. Original scholarly text CC BY 4.0; original code MIT, to the extent of rights held.
