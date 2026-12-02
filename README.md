# Adaptive compound recalibration under comparable, unknown output laws

Research note v0.1, December 2, 2026. Jingkun Zhang (Independent Researcher, ORCID 0009-0002-5055-2527).

We address the comparable-density regime of Li and Yang (2026), Section 6.2 problem 6. For independent Bernoulli-labelled observations under different non-atomic output laws with densities uniformly bounded above and below relative to a common law, the compound minimax risk retains the common-design order. A single adaptive estimator uses only observed pairs and task/sample counts, without knowing the laws, overlap constants or heterogeneity radii. Matching lower bounds hold for each fixed comparable design tuple. Computational efficiency, arbitrary non-overlap, atomic laws and empirical climate-data performance remain outside scope.

Source problem: X. Li and C. Yang, *Recalibrating Many Questions with Few Labels: Minimax Rates and Identification Limits*, [arXiv:2610.18488v1](https://arxiv.org/abs/2610.18488v1), Section 6.2 problem 6. We credit classical monotone entropy, Jordan decomposition, concentration and Assouad testing.

- main.pdf and main.tex: proof and source.
- verify.py: finite corroboration, run with Python 3.
- CHECKS.txt and PRIOR_ART.md: checks, provenance and scope.
- SHA256SUMS: payload hashes, excluding itself and ZIP.

The analytical argument, not finite tests, establishes the theorem. No external peer review, certified worldwide priority or climate-data validation is claimed. ChatGPT assisted with proof development, verification and manuscript preparation; AI systems are not scholarly authors. Original scholarly text CC BY 4.0; original code MIT, to the extent of rights held.

## Published archive (2026-12-01)

- Version DOI: [10.5281/zenodo.24735784](https://doi.org/10.5281/zenodo.24735784)
- Concept DOI: 10.5281/zenodo.24735783
- [GitHub v0.1](https://github.com/kiritozjk/comparable-design-compound-recalibration/releases/tag/v0.1), immutable commit `9582da2fab864536491991268cee72c89bb15155`.
- Actual Zenodo ZIP: 200648 bytes; MD5 `398ee24c4be2a6065d94568bbb8ed9b1`; SHA256 `d8961c53ee71501087317ace6856f9b5837f47f29a7ec5ae75c35407f67bab6e`; 12/12 exact tagged blob matches. No missing, extra or changed files.
- Post-release DOI entry only; tagged README and SHA256SUMS unchanged.
