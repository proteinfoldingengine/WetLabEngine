# Batch 92 · Can a single number exhaust the existing distinctions?

Coordinator draft for independent challenge. This is a static question. Batch 91 supplied a demand for a varying auxiliary. Here no auxiliary, readout, interaction or temporal law is specified.

**A second independent direction of variation can be unavoidable within the existing states. A second physical record can still be absent.** The precise test below assumes the full convex hull of three finite-dimensional density matrices and asks how much any one continuous real-valued description must hide. Continuity and inclusion of mixtures are explicit assumptions. An arbitrary scalar label can separate a finite list of distinct states.

## Historical motivation

[Row 1963 · Mixture loss](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R27/MIXTURE_LOSS.md) distinguishes preserving original pair distances from preserving distinguishability of mixtures. [Row 1956 · Joint access](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R27/JOINT_ACCESS.md) separates the two specified statistics from their joint power in a particular preparation model. Neither historical argument is used as proof of the statement below.

## Exact result

Let K be the triangle of all mixtures of A, B, C, allowing degeneracy. Write D for half the trace norm of a difference. For a continuous f from K to the real line, let loss(f) be the largest D(x,y) for which f(x)=f(y). This maximum exists by compactness. Define h as the smallest of the three distances from a vertex to the opposite closed segment, each minimized over that segment.

**The minimum loss over all continuous f equals h. An affine scalar attains it.**

Lower bound. Order the three vertex values of f. The middle value occurs somewhere on the segment joining the other two vertices by continuity. This gives equal values at distance at least h. Ties are allowed. The hidden pair can depend on f.

Upper bound. For a segment or point use an injective affine coordinate on its affine hull. Otherwise choose a vertex A and point Z on BC attaining h. Use the affine coordinate with values 0 and 1 at B and C, respectively, and value t at A, where Z = (1−t)B + tC. At level s every point has barycentric coefficients (a, 1−s−(1−t)a, s−ta). Two such points differ by (a−a′)(A−Z), so their distance is at most h. A and Z attain equality. The complementary affine coordinate a separates those two points. Both coordinates together determine the mixture. This proves the claim without prescribing a physical measurement.

Consequently h is positive exactly for three affinely independent states. A bigger convex set containing them inherits the lower bound by restriction. For Batch 90's three orthogonal basis states, h=1. Whatever continuous scalar is proposed, some perfectly distinguishable mixtures agree on it. No single fixed distinct pair is hidden from every scalar.

## What can the original distances certify?

Order the three side lengths x ≤ y ≤ z. Then

    (x + y − z)/2 ≤ h ≤ x.

For any vertex A and point Z on BC, add the triangle inequalities for AB and AC and use D(B,Z)+D(Z,C)=D(B,C). Taking minima gives the lower bound. An endpoint of the shortest side gives the upper bound.

All examples below are diagonal states, with each listed vector divided by four.

- (0,2,1,1), (1,1,2,0), (2,0,1,1) have all sides 1/2 and h=1/4.
- (2,0,0,2), (0,2,0,2), (0,0,2,2) have the same sides and h=1/2.
- P=(2,0,2,0), Q=(1,1,2,0), R=(1,1,1,1) have sides 1/4, 1/4, 1/2 and h=1/4. Replace Q by the midpoint of P and R. All three named pair distances stay unchanged and h becomes zero.

Thus a strict triangle forces a hidden distinction, while equality alone cannot decide whether one exists. The original pair distances can conceal even the difference between one and two independent directions. Commuting examples suffice. This is no claim of specifically quantum advantage or mathematical priority.

## Replay and scope

Run `python3 check.py` with assertions enabled. For diagonal states the distance to a moving mixture is piecewise linear. The replay evaluates every coordinate breakpoint and both endpoints exactly. Of 6,545 unordered triples on the four-outcome quarter grid, 72 attain a positive lower bound exactly and 1,920 have zero lower bound with positive h. The general result follows from the proof.

A hidden distinction in K already exists. The states can remain as they are, with no second system at all. If one is appended, the embedding ρ ↦ ρ ⊗ τ for a fixed τ preserves every tested state distance and gives that system no information. The consequence established here is a limit on descriptions. It does not require a second record to form or an event to occur.
