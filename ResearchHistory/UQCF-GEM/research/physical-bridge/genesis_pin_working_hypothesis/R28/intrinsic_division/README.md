# Can the original relationships determine a complete division?

F16/Q02-R28-INTRINSIC-DIVISION · Companion to working R28 §§4.19.13–15

The [previous test](../independent_record/TWO_SIDES.md) assumed two parts and allowed any of three axes to carry a distinction. Here the input is a finite unordered family of pure quantum states on its occupied support. We ask which exhaustive pairs of complementary matrix algebras survive all its unitary symmetries. A unique pair is determined by the family. With an isolated pair and a noncentral minimum-purity mixture, one and the same side has a positive distance for the **original** alternatives of every incompatible state.

- [Definition, proof and sharp lower bound](PROOF.md)
- [Two unique pairs, a continuum and an obstruction](EXAMPLES.md)
- [Exact verifier](verify.py) and [recorded output](REPLAY.txt)

Run `python3 -B verify.py` in this directory with assertions enabled. Tested twice with Python 3.12.16 and SymPy 1.14.0. SHA-256 of the identical UTF-8 output with final newline is `bb5ba0aafe1f497796fd3805b4c9319161c43ef0f6c365145883b586ebe7346a`. The script checks finite identities, permutations, distances and spectra. The arguments covering every symmetry and every candidate division are analytic.

## Scope

The quantum representation, occupied support, definition of completeness and symmetry requirement are explicit premises. The test does not supply a particular partition, local algebra, receiver, measurement, interaction or clock. It asks whether the input specifies one mathematical division. It does not require matter to realize that division, turn a possible comparison into an observation, or produce an event. With additional unoccupied dimensions the answer can change. No empirical or priority claim is made.

## Background

- [Zanardi, Lidar and Lloyd, Quantum Tensor Product Structures Are Observable Induced (2004)](https://doi.org/10.1103/PhysRevLett.92.060402) gives the operator-algebraic context for subsystem structure. We ask what can be identified before designating accessible observables.
- [Chien and Waldron, A characterization of projective unitary equivalence of finite frames and applications (2016)](https://doi.org/10.1137/15M1042140) treats equivalence of ray configurations. Here full complex relations, including phases up to rephasing, are available. Pairwise transition probabilities alone are a different input.
