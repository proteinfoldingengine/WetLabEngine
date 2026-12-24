# Review and reproducibility record

**F16/Q02-R28-STABLE-DIVISION · Working §§4.19.16–18 · 24 December 2026**

[Handoff](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8046300519) · [PR #589](https://github.com/proteinfoldingengine/WetLabEngine/pull/589) · [UQCF Science Agent assessment](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8046434338)

- Working text [8fb358a3251500a129f78ebd49b940134e65a7ec](https://github.com/proteinfoldingengine/WetLabEngine/blob/8fb358a3251500a129f78ebd49b940134e65a7ec/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#41916-what-survives-when-exact-symmetries-break).
- Evidence [d9bf634651f026f5a949c9c79364431f1fcdf4ca](https://github.com/proteinfoldingengine/WetLabEngine/blob/d9bf634651f026f5a949c9c79364431f1fcdf4ca/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/stable_division/README.md).

**Reproduced and conditionally supported.** The review records two clean replays matching all 530 bytes, separate calculations, the analytical checks and a rejecting control with zero middle gap. Its scope includes the closest-fit characterization, common witness, polar optimization, small-perturbation guarantee, loss of exact symmetry and competing rules. No blocker was reported.

**Arithmetic clarification.** In item 6 the reviewer evaluated z = p(1−p) at 0.743. For a lower bound on the stated interval the relevant endpoint is 0.757. The correct product is 0.757 × 0.243 = 0.183951 > 0.183, as used in the original verifier. The conservative substitution gives 681043467/930574750 > 0.85². The numerical values 3/497 and 0.009 are upper bounds for the subspace and aligned errors. No extrapolated crossing outside the proved interval is used. These details leave the frozen result intact. The competing-rule proof asserts at least one nonscalar block among the twelve powers. It does not need all twelve to be nonscalar.

**Additional boundary control.** The review established the p = 0 and p = 1 cases analytically. After the packet was frozen the coordinator checked both with [boundary.py](boundary.py) in SymPy. Two six-ray convex hulls have certified minimum-purity mixtures diag(4,2,1,1)/8 and diag(13,13,12,6)/44. Each comes from positive weights with all expectations equal to its purity. For the two signs of each chosen boundary ray the variance is positive, the C marginal difference vanishes and its partner has distance one. This concerns the first fit even where the second score may tie.

## Numerical experiment added by the coordinator after the review packet was frozen

This separate check is outside Grok's assessment. It illustrates the exact bound, tests all stages together and samples larger changes. It carries no independent certification or empirical claim.

Run `OPENBLAS_NUM_THREADS=1 python3 -B experiment.py` with Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0. Two coordinator runs of [the script](experiment.py) produced the same [summary](stress.txt), SHA-256 `0d87bdf5ccc7b0104551b2df22187a8be564d38bc4a8964eeae29a51dc057167`. Last digits may vary across platforms. Solver validation tolerances are numerical checks only. The mathematical assignment takes no supplied tolerance.

With seed 24122026, move each of the twelve vectors along its own random complex perpendicular unit direction at a specified pure-state trace distance. Recompute M by finding the nearest nonnegative combination of projectors to the identity and normalizing its trace. For a fixed mixture M, the error at the optimal scale is 4−1/Tr M², so this solves the purity problem. Check first variation. Then solve the correlation problem in the new spectral subspaces, lift the rotation to a unitary and compute both the common witness and the full partial trace distances for the new alternatives.

Each trial was also recomputed after a label permutation, independent phases and a four-dimensional Fourier change of basis. The transported matrix-algebra projection, distances, witnesses and least singular value agreed to within 10⁻⁸ in these numerical checks.

For each family and each distance the summary takes minima across 64 inputs, each with twelve comparisons. The last column is the largest operator norm change of the Hilbert–Schmidt projector onto the designated matrix algebra C. It measures movement of the algebra in fixed coordinates. The minimum singular value column tracks invertibility of the alignment problem. These 512 perturbed inputs give 6,144 comparisons. Values beyond the 10⁻⁶ sufficient radius describe only the tested sample.

The preexisting quantum representation, definition of tensor complementarity, nearest one-sided fit and absolute correlation criterion remain explicit choices. Even the stable division describes a mathematical fit. No physical occurrence, interaction, recipient, trigger or time is derived. Adopted material is unchanged.
