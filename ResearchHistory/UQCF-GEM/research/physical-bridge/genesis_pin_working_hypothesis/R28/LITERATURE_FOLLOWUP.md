# Further checks on the leading candidates

Supplement to [LIT-R28-01](NOVELTY_AUDIT.md) · 20 December 2026 · GPT analysis after freezing the first comparison

### An earlier direct receiver inequality

[George, Allerstorfer, Verduyn Lunel and Chitambar, Orthogonality Broadcasting and Quantum Position Verification, Lemma 1, equation (11)](https://arxiv.org/pdf/2311.00677) provides an even closer comparison to §4.36 than qubit compatibility alone.

Use the qubit embedding of III-4 and dilate the induced joint channel to an isometry. Group the discarded environment with the receiver. The images of 0 and 1 are two pure bipartite vectors. For their two opposite equal-amplitude superpositions choose both polar angles π/2 and azimuths 0 and π. In equation (11) the two coefficients have absolute values 1 and 0. The receiver trace distance for those superpositions, even with the environment, is bounded by the unsquared fidelity of the two source outputs for 0 and 1. Removing the environment cannot increase that distance. By [Watrous, Theorem 3.33](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) this fidelity is at most √(1−s²) for source trace distance s. Hence the §4.36 perpendicular curve follows directly, including arbitrary multiplicity via a purification of the maximally mixed multiplicity state. This independent route reinforces the earlier attribution. The whole-source allocation step still needs the triangle inequality in III-4.

### What is special about the six-copy ratio?

[Ding and Udell, Theorem 1, §2.2.3](https://web.stanford.edu/~udell/doc/ding2022strict.pdf) bound distance to a solution set using strong duality and dual strict complementarity. The quantity in §4.35 instead compares two objective excesses on the same feasible slice. There is no immediate identification of their error-bound constants with Λ.

There is, however, a standard operator-order component. Normalize each 2×2 residual form Mω from §4.35 by its common trace. The least λ satisfying Mω ≤ λ Mη is precisely 2 to the power Dmax of those normalized forms, by [Datta, equations (6)–(7)](https://arxiv.org/pdf/0803.2770). The matrices are positive definite, and the common trace cancels. This gives the generalized eigenvalue used in §4.35. A common nonnegative remainder preserves the upper bound because λ ≥ 1. It can also make that upper bound loose. The issue is whether feasible Gram matrices can approach the extremal ratio with negligible common remainder. That is the work done by the limiting family in §4.35.

**Priority consequence.** Attribute the form comparison to established order theory. A stronger paper would characterize when a sharp comparison of positive forms survives the constraints defining the admissible states. The specific six-copy construction is a worked example. This audit has not established a general theorem or priority for such a theorem.
