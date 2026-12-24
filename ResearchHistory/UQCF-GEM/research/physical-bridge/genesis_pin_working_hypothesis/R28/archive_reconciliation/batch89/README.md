# Batch 89 · Can preserving distinctions require change?

Working recovery draft. Coordinator calculation awaiting independent review.

## What is already allowed?

Take any consistent collection of quantum states on a fixed space. Leave the collection exactly as given. Every distinguishability functional of those states retains its value, including collective tests and tests with a reference left intact. This is a static witness. No channel needs to occur. In a description that allows channels, identity realizes the witness, even under repeatability. Thus preservation alone cannot require departure from the original configuration. Inconsistent input constraints would give no configuration at all.

## Why earlier arguments could appear to require change

[1686 · Pruning, §§9 and 11](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/constructions/pruning_occurrence/CONSTRUCTION.md) makes the prefix restriction P0 explicit. Given an append, a fixed original carrier excludes the appended entry. The alternative reading reinitializes the stack. The append itself is an extra premise.

[1994 · Restoration](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R27/RESTORATION.md) distinguishes constant magnitude from restored signed orientation under specified dynamics. A conserved distance neither records motion nor selects a generator. These are scoped readings of the archived arguments. The next test is a separate deduction.

## When preservation forces identity

Assume a common qubit channel E with E² = E. This is a stronger and different premise than Batch 88's repeatability of a classical label law. Suppose three noncollinear input Bloch vectors retain all pairwise trace distances. Then E is identity on every state.

Write E(r) = Tr + t with real matrix T, where distance is half Euclidean separation. Mapping the ball into itself implies ‖Tu‖ ≤ 1 for every unit u by comparing opposite points. Idempotence gives T² = T. For an image vector v and kernel vector w, ‖v‖ ≤ ‖v + sw‖ for all real s. Thus the two spaces are perpendicular and T is orthogonal projection. Equality of lengths fixes each of the two independent difference vectors. For a fixed unit direction u, both t + u and t − u lie in the ball. Adding squared norms forces t = 0.

In an orthonormal basis along two fixed axes the associated Pauli matrices X and Z are fixed. Write E(A) = V†(A ⊗ I)V with V an isometry, possible by the Kraus representation since E is now unital. For U = X or Z, the squared operator product of (U ⊗ I)V − VU with its adjoint on the left is 2I − E(U)U − U E(U) = 0. Therefore E(XZ) = XZ. Together with I these span the matrix algebra. Complete positivity matters here.

## Controls and reproducible check

- Without idempotence a quarter turn around the y axis moves every ray in the four-point xz compass and preserves all distances.
- With only one difference direction, z dephasing moves both pure states (3/5, 0, ±4/5) while preserving their distance 4/5.
- On three levels measure the basis and merge level 2 into 0. On diagonal states this idempotent channel sends (a,b,c) to (a+c,b,0). The noncollinear triple (1/2,0,1/2), (0,1,0), (1/4,3/4,0) retains distances 1, 1/4 and 3/4 while its first state changes. The same map works for 54 of the 455 unordered triples on the quarter grid when requiring noncollinearity and preservation. These are exact control counts for this grid alone.

Run `python3 check.py` for the rational controls. The first output line is `455 54`. The proof covers all qubit channels satisfying the hypotheses. The next question is which families in higher dimensions force identity under repeatability. This is a question about allowed responses and leaves physical initiation open.

[Finite-dimensional criterion and two additional three-level checks](criterion.md). The replay also verifies commutant dimensions 1 and 2.
