# Can one incompatible relationship record another?

F16 / Q02–Q03 · 19 December 2026 · Analytical result and exact controls · Independent review pending

## Scope

Continue [PR 408](https://github.com/proteinfoldingengine/WetLabEngine/pull/408). A static correlation, a value recoverable from another quantity over a specified family, and an independently accessible record are different claims. The first two can be tested without a physical receiver. An independent record additionally requires a criterion for where the information is available. No time ordering is needed to compare two mathematical configurations. Such a comparison cannot force the second configuration to occur.

## A constraint with no chosen receiver

For density operators A, B, C write K_AB = [A,B] and T_ABC = [A−B,B−C]. Expansion gives

    K_AB − K_AC + K_BC = T_ABC.

The right side is intrinsic to the three differences, unchanged under any common additive offset. Therefore for any two configurations with common labels in the same operator coordinates,

    ΔK_AB = ΔK_AC − ΔK_BC + ΔT_ABC.

No conservation premise is needed for this identity. If one pair changes then in every triangle containing it either another pair changes or the difference commutator of the triangle changes. This is a constraint on dependent quantities, not an independent information transfer. The triangle contains the pair being tested. In particular, counting its change as an independent record would be circular.

If the T values agree across the configurations (weaker than fixing all differences), a change of one pair is impossible in isolation. For any fixed reference label r define V_i = ΔK_ir, including V_r = 0. Then ΔK_ij = V_i − V_j. The reference drops out of every difference. Labels with equal V form classes. All pairs between distinct classes change, and exactly the pairs inside classes stay fixed. This is a complete multipartite graph.

With n labels any nonzero change therefore affects at least n−1 pairs. One class of size k has k(n−k) edges to its complement, at least n−1. The bound is sharp. For instance take distinct diagonal qubit states except for one state with small nonzero X component, all strictly positive, and add the same sufficiently small nonzero Z offset to each. Only the pairs touching the exceptional state change commutator. In this example the other pairs commute. The exact qutrit control below attains the bound with noncommuting pairs.

For fixed T, at least one other edge in each affected triangle changes by at least half the norm of the first change, by the triangle inequality. If all three may vary including T, at least one of the three terms on the right changes by at least one third. These are relative bounds for any matrix norm. There is no absolute threshold.

## What can be inferred from one other pair?

For a nonzero underlying cross term,

    Tr((A−C)[[A,B],C]) = Tr(K_AC† K_AB).

This is a static contrast on A versus C constructed from the overlapping relationships. It follows from trace cyclicity and can vanish. For the PR 405 qutrit family the Hilbert–Schmidt Gram matrix G of (K_AB,K_AC,K_BC) has off-diagonal entries 4/1215, 1/60, 17/1458. All are nonzero. A control uses the positive eigenstates of Pauli X, Y, Z. All three pairs are incompatible but their commutator Gram matrix is I/2. No cross term survives. This refutes compulsory nonzero overlap of this kind without ruling out other functions of the states.

PR 408 gives a stronger inference within a specific comparison class. Every common qutrit channel keeping the original differences fixed multiplies the off-block entries by a complex z with |z|≤1. Let u=1−|z|², G the original commutator Gram matrix, S its fully block-diagonal counterpart, H=G−S. Orthogonality of matrix blocks gives

    G(u) = G − uH,    det G(u) = det G · (1−u)².

The replay checks both identities symbolically. Every H diagonal entry is positive. Thus any single pair's squared commutator norm determines u and hence every other pair's squared norm and mutual inner products, given the original family and the channel condition. This is mutual inference about one common parameter. It does not establish which pair influenced another, an independent record, or the phase of z. Identity is allowed.

As u ranges over [0,1], AB/AC and AC/BC cross terms vanish at 16/85 and 34/49 respectively. AB/BC stays positive. The associated rank drops from three to one only at u=1. By PR 408 any u>0 already removes the three pair-only participation patterns. Hence loss of a participation pattern, loss of an individual cross term, and loss of linear independence are distinct conditions. No temporal sequence is assumed.

## Static control separating commutator compensation and participation

Start from the three fully block-diagonal representatives σ of PR 405, and compare σᵢ + t(σ₁−σ₂). For both t=1/10 and t=(√11−1)/3 the replay verifies density positivity, identical operator differences, an unchanged AB commutator, and equal nonzero changes of AC and BC. At the first value only ABC can participate, just as before. At the second BC alone also becomes possible. A pattern lists which states have positive expectation on a common direction. The same AB operator and all original differences permit both outcomes. These are static alternatives, without a claim that the channels of PR 408 connect them.

## Boundary and replay

The triangle identity supplies a compulsory relation between changes. It supplies no change itself. The stronger inference used PR 408's common-channel condition. For background on the stronger operational idea of separately available records see [Zurek, Quantum Darwinism](https://doi.org/10.1038/nphys1202). The static argument needs no such framework.

Run python relational_record.py with Python 3 and SymPy, assertions enabled. The adjacent text records exact checks. The graph proof is elementary and independent of the computation. No priority claim is made.
