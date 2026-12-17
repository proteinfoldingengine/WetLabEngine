# What boundary survives when we remove the group labels?

UQCF-GEM • Revision 26 follow-up • December 16, 2026 (Arizona)  
Exploratory mathematics. Independent scientific review pending.

**The 31 equalities identify a unique nontrivial partition across which permitted assignments combine freely. They do not determine statistical independence or the physical separation of the operators.** In a stronger comparison even every normalized overlap agrees, while the answer about commutation differs on all 272 cross pairs.

[Revision 26, decisive test](https://github.com/proteinfoldingengine/WetLabEngine/blob/f9108c2cc33abbe2e89a2192ae70d948b1f80a6e/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/README.md#the-decisive-test-of-the-working-hypothesis) · [Equality rule](../OVERLAP_RECURSION.md#5-can-the-rule-work-beyond-three-levels) · [Two-group control](../CONNECTION.md) · [Code](check.py) · [Output](results.txt)

## 1. Define independence before introducing quantum subsystems

The input is an unordered set of 33 distinguishable positions and 31 required pair equalities. Each position can carry a value from the same set with at least two possible values. No inequality is inferred from an absent equality. There are no group labels, probabilities, Hilbert spaces, topology beyond those relations, or actions at this stage. Keeping site identity is essential. A mere count of 31 equations would not suffice.

Call a cut free for assignments when, for any two valid assignments, retaining the first on one side and the second on the other always gives another valid assignment. This definition uses possible assignments only. There is no physical splicing process.

**Criterion.** A cut is free exactly when it keeps each connected component of equalities intact. If it splits a component, an edge crosses it. Take two different constant assignments and splicing violates that edge. Otherwise every equality comes entirely from one valid assignment. With k components there are 2^(k−1) − 1 nontrivial unordered free cuts.

On the Revision 26 path with the central equality omitted, the procedure recovers sizes 16 and 17. There is one free cut among 4,294,967,295 possibilities, by proof. The code checks 1,000 relabelings. Adding any of the 272 possible cross equalities removes that cut. Dropping any further one of the 31 equalities produces three free cuts. The particular input graph was supplied. Had all 32 path equalities been retained, no internal boundary of this kind would have emerged.

Two classes of **required** equalities need not be different in an actual realization. Also, splicing arbitrary abstract values is different from requiring that all such values have simultaneous quantum realizations.

## 2. Test what the stronger quantum data can identify

Restore the benchmark occupations nᵢ = i²/12529, diagonal single-site states, and the internal normalized equalities of lowering vectors Fᵢ√ρ/√nᵢ. We use two realizations to test what is logically required. We retain the usual relations among operators within each recovered component. We temporarily withhold the usual commutation rule *between* components. The original tensor-site model includes that rule. The alternative realization tests what happens when it is removed.

Start with one space with basis vectors indexed by 33-bit strings. The two recovered sets are called L and R. The ordinary Fᵢ erases a 1 at position i, and gives zero if that bit is 0. In each set use its empty string and the single-occupation vector with amplitudes proportional to i. Their occupation weights are a = 8/67 and b = 59/67. For the two simultaneous choices empty/occupied, in order 00, 01, 10, 11, use an incoherent mixture of the four normalized support vectors with weights

$$
(d,\ b-d,\ a-d,\ d).
$$

The joint vectors use product amplitudes on the two subsets as one explicit realization. No additional register, detector, physical gate, clock or propagation is assumed. The bit-string representation provides candidate models, never a deduction of physical subsystems.

**Statistical control.** Compare d = ab (independent) with d = ab/2 (dependent). Both have full rank on the four occupied directions and identical complete group marginals. In both, the normalized lowering Gram matrix equals 1 within each component and 0 between components. Nonetheless, the joint occupation probability on every cross pair changes from nᵢ nⱼ to nᵢ nⱼ/2. This distinguishes free combination from statistical independence even in the ordinary tensor representation.

## 3. Can the operator algebras act on separate factors?

Fix d = ab. In the ordinary realization the two generated matrix algebras act on separate factors. This can be checked by regrouping the bit strings. Each bit's F and its adjoint generate the four local matrix units. Products on disjoint sites commute, and all products span the full matrix algebra.

Now keep the same state, dimension and left operators. Write P_L and P_R for the signs (−1) raised to each group's number of occupied bits, and Π_L, Π_R for their odd-parity projectors. Change the representation of the **right operators only** by conjugation with

$$
D=I-2\Pi_L\Pi_R.
$$

This sign choice is a counterexample supplied for the audit. It is not an enacted gate or an inferred interaction. D commutes with the density because it has a fixed sign on each of the four rays. Every right-only operator identity survives conjugation, every right-only expectation is unchanged, and the new right lowering is F′ⱼ = P_L Fⱼ. Number operators are unchanged. The same internal equalities hold.

The effect is invisible to a broad family of comparisons. For any right operator B, split it into its even and odd parts under parity conjugation. Its new representative is

$$
B'=B_{\rm even}+P_L B_{\rm odd}.
$$

The right marginal is parity invariant, so the odd part has zero expectation. For any left A, the ordered moment of AB′ still factors. In particular all 1,089 entries of the original lowering Gram matrix agree. This factorization of moments does not give a joint classical distribution for incompatible operators.

Even three alternating blocks agree. In AB′C with A,C left, the odd term again vanishes. In B′AC′ conjugate the whole word by D, leaving the expectation invariant. That removes the changes on both right blocks and attaches right parity to the odd part of A, whose left expectation vanishes. Any word with fewer alternating blocks follows by using identities or multiplying adjacent operators from the same group.

**Four alternating blocks suffice for this comparison.** A left lowering reverses left parity. For every i in L and j in R the two orders FᵢF′ⱼ and F′ⱼFᵢ therefore differ by a minus sign. In the ordinary representation the orders agree. Their individual squared norms on √ρ are the same positive p = nᵢ nⱼ. Their inner product is +p versus −p. Thus the squared Hilbert–Schmidt norm of the commutator on √ρ is 0 versus 4p. Equivalently the four-flip product XᵢX′ⱼXᵢX′ⱼ is +I versus −I, with X = F + F†.

Separate ordinary tensor factors always commute. The changed generators therefore cannot all be assigned to the proposed separate sides by *any* common change of coordinates. This statement concerns the specified operators. The ambient space can still be decomposed, and the parity-even observables alone would hide the change. The four-block threshold refers to ordered moments in these two realizations. It is not a count of physical events. A global sign on an isolated operation is not a physical signal. A participant's ability to compare orders remains unproved.

## 4. Conclusions and controls

| Retained data | What is determined |
|---|---|
| The equality incidence pattern alone | A unique nontrivial cut permitting free combination |
| All original overlaps and local marginals | Both a product and a correlated completion remain possible |
| Even the ordered expectation of every left operator times every right operator | Cross commutation still needs a separate test |
| Action of the two orders of the original lowerings | Distinguishes these candidate representations when the order comparison is meaningful |

A single consistent product realization defeats compulsory connectivity under the weaker assumptions. There is no contradiction that requires a specifically quantum repair. The next question is whether the pre-existing model supplies any operationally meaningful comparison of compositions across the recovered boundary. The operator products here are diagnostics only. A positive commutator test would rule out disjoint action for those operators. A zero result on one state alone would not prove full operator commutation. No physical law, compulsory interaction, geometry or initiation has been established.

For a related framework for partitions defined through accessible observables and operations see Zanardi, Lidar and Lloyd, [Physical Review Letters 92, 060402 (2004)](https://doi.org/10.1103/PhysRevLett.92.060402). No priority claim.

## Reproduction

Run `python3 -B check.py > replay.txt && diff -u results.txt replay.txt` here with Python 3.10+ and its standard library. The equality check explicitly tests all 1,098 labeled simple graphs on two through five positions and 15,834 unordered cuts. The 33-site calculations use integer sparse bit strings, rational weights and exact inner products on all four occupied rays. The alternating-word test additionally enumerates matrix units on each group's two-dimensional support. The general block argument covers arbitrary operators within each group. No execution over a dense 2^33-dimensional matrix is required.

Predecessor archive `Genesis_Consistency_Test.zip`, SHA-256 `19399dc6a5834b004c3ebb8db4f2c70c45ad8ce9ca5b48557b999e0424103822`, sections 4 and 5, supplies the prior motivation. No archive files are needed to reproduce this test.
