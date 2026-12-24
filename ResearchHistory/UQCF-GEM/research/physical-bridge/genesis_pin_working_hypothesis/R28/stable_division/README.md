# Can a complete division survive loss of exact symmetry?

F16/Q02-R28-STABLE-DIVISION · Working R28 §§4.19.16–18 · 24 December 2026

**Yes under an explicit rule. No universal uniqueness follows from continuity and symmetry.** The stronger common result is a distinction shared by every division minimizing the first error, before selecting a particular completion.

1. [Fit the minimum-purity mixture and match the blocks](RULE.md). Both choices are stated. The first fixes a common distinction. The second uniquely completes the division when its correlation has full rank.
2. [Prove stability](STABILITY.md). Near both previous examples every closest division retains all twelve distances above 0.85 for maximum matched ray distance at most 10⁻⁶. The radius is a sufficient bound for this theorem. The rule uses no tolerance or supplied reference family.
3. [Remove every nontrivial symmetry and test other rules](CONTROLS.md). A concrete perturbation in each family destroys symmetry uniqueness. Continuous, covariant closest completions can differ there.
4. [Run the finite checks](verify.py) with `python3 -B verify.py` in this directory. Python 3.12.16 and SymPy 1.14.0 gave [identical output](REPLAY.txt) twice, 530 bytes, SHA-256 `8717558399a39fa8e9460010a63552648844a6123b6c11080150228454ac5405`.

The verifier checks the starting matrices, two exact symmetry-breaking tests per family, conservative inequalities and singular optimizer controls. The stability guarantee and the competition between rules are analytical. No numerical estimate of the new minimum-purity weights is needed. A four-dimensional quantum representation with full complex relationships and a definition of tensor complementarity remain premises. The output is mathematical. No physical partition, accessible measurement, information transfer, interaction, trigger or event follows.

## Background and scope

- [Zanardi, Lidar and Lloyd, Quantum Tensor Product Structures Are Observable-Induced](https://arxiv.org/abs/quant-ph/0308043) provides context on identifying subsystems through operator algebras. No set of accessible observables is specified in this test.
- [The Bloch sphere](https://qubit.guide/2.10-the-bloch-sphere.html) gives the qubit unitary action by proper rotations.
- [Orthogonal Procrustes problem](https://mathworld.wolfram.com/OrthogonalProcrustesProblem.html) gives the standard trace optimization context. Here the score takes an absolute value and the relative map has positive orientation. The proof handles those restrictions explicitly.

No claim of priority, adoption or empirical confirmation is made.
