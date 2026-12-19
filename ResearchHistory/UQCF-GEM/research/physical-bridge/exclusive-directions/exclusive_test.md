# Which collective relationships rule out an exclusive direction?

F16 / Q02–Q03 · EXCLUSIVE-DIRECTIONS · GPT · 19 December 2026 Phoenix · conditional proof and exact counterexample · independent review pending

## Finding

For the actual six R27 inputs, preserving every two-state geometry does not preclude a new direction available to just one member. Two existing three-state relations do preclude it. This distinction requires no hypothesis about mixtures being physically accessible. The alternative family is a static comparison. It cannot be the output of one common quantum channel on the original six states.

Call a direction v exclusive to state i if v†ρ_i v is positive and all five other directional weights are zero. No measurement is assumed. By positivity, this is equivalent to v being in the kernels of all other states but outside the kernel of i. For finite matrices, removing i reduces the dimension of the total occupied span exactly when such a direction exists. The reduction counts the dimension gained over the remaining span. It does not imply that the different exclusive directions are mutually orthogonal.

## A sufficient relationship requiring no specified dimension

Let S,L,R be three densities. Write A=L−S and B=R−S. Suppose their squares are proportional with a positive ratio different from one. The ratio need not be fixed beforehand. This can be tested by Hilbert–Schmidt equality for A²,B² with unequal nonzero norms, as in [PR 394](https://github.com/proteinfoldingengine/WetLabEngine/pull/394).

If S and L vanish on v, then Av=0 and hence Bv=0, so R vanishes too. The same applies with L and R exchanged. If L and R vanish, Av=Bv=−Sv and the unequal squared norms force Sv=0. Hence no member can contribute alone. The condition is sufficient, not necessary.

For each of the two same-sign triples of [PR 397](https://github.com/proteinfoldingengine/WetLabEngine/pull/397) at 11bfa1e1fa1170cc99fe034aeff298847848336d, the exact identity is

    5(R−S)² = 2(L−S)².

This is derived from the actual matrices. It is not a universal postulate. The two triples cover all six states. For these data, preserving their internal geometries suffices to keep every alternative from becoming exclusive. One can also see why the ratio qualification matters for the abstract test. Taking L=R distinct from S can leave an exclusive direction for S.

More generally any exact operator dependence involving i with a nonzero coefficient rules out an exclusive contribution by i, by taking its quadratic form. The six densities here are linearly independent as operators, so that shortcut is unavailable. Their dependence is among their ranges and squared differences.

## Counterexample on the same six inputs

The inputs in order are S+,S−,L+,L−,R+,R−. The script reconstructs the full 81-dimensional normalized densities. The comparison does not enlarge the ambient space or assert any physical transformation. It uses a particular representation to refute a universal implication.

1. Find a common six-dimensional invariant subspace P. For each of the three real infinitesimal rotations in dimension three, sum its actions on the four qutrit indices. Write the resulting skew matrices as J_k and set C=−Σ J_k². The polynomial selecting C=2 among 0,2,6,12,20, multiplied by I+J_1², gives P. Only P²=P=P†, rank P=6 and commutation with the six states are needed. These are verified directly. The symmetry is a construction aid.
2. Each restriction is w |u_i⟩⟨u_i| with w=8991/87480 and unit vectors u_i. The six rays jointly span only three directions. Leave the full complement unchanged.
3. Define a candidate Gram matrix G by G_ij=|⟨u_i,u_j⟩|. Entrywise magnitudes need not preserve positive semidefiniteness in general. Here G is strictly positive definite. The code computes squared overlaps exactly, floors each square root to ten decimal places using integer square roots to give B, and verifies all six leading principal minors of B−6·10⁻¹⁰ I are positive over the rationals. The rounding error has operator norm at most 6·10⁻¹⁰ by row sums. Hence G is positive definite.
4. Use columns of √G in any orthonormal basis of P as the six replacement vectors. They are unit vectors and span six dimensions. This changes the rays themselves. Merely multiplying the old vectors by phases could not change their rank.
5. For each pair separately, choose phases to match the original two-vector Gram matrix. Its matching defines an isometry on the pair span, extendible to a unitary on P. Identity on the complement completes a simultaneous unitary for that pair of full densities. Therefore all 15 pairs preserve their entire binary discrimination curves for every prior, spectra, trace distances, fidelities and all other pairwise unitary invariants. The unitary can depend on the pair.

For background on why cycle data can matter beyond pair overlaps see [Chien and Waldron, A characterization of projective unitary equivalence of finite frames](https://www.math.auckland.ac.nz/~waldron/Preprints/Tripleprods/tripleprods.pdf). The R27 block and positivity certificate are derived here.

## Exact consequences

| Occupied span | Original | Alternative |
|---|---:|---:|
| Shared pair | 62 | 62 |
| Each same-sign pair | 57 | 57 |
| Each same-sign triple | 57 | 58 |
| Each overlapping quartet | 65 | 66 |
| Any five states | 65 | 67 |
| All six states | 65 | 68 |

The span of any subfamily is the direct sum of its ranges inside P and outside, since every density commutes with P. The script computes the outside contribution by subtracting the original block rank and replaces the block rank by the subfamily cardinality. Removing any state now costs one dimension. Each alternative therefore admits an exclusive direction, though the union gained only three dimensions. Six independent rays replace three dimensions of previously shared coverage.

More explicitly the dual vector to column i of √G, normalized to unit norm, is orthogonal to every other replacement ray. Its directional weight is w/(G⁻¹)_ii. Inverse order applied to the rational lower matrix gives a strictly positive certified lower bound for each state. The smallest exceeds 8·10⁻⁷. This is a property of this control and does not supply a universal floor.

## What the control does and does not preserve

The quartet ranks change. This does not answer whether both entire quartet geometries plus every cross-pair curve suffice to prevent a group-level disconnection. For individual exclusivity, keeping each original quartet intact already suffices since removing any one member within it leaves its span unchanged. The [PR 393](https://github.com/proteinfoldingengine/WetLabEngine/pull/393) group separation and individual exclusivity are different questions.

A single common positive linear map cannot create these exclusive directions from the given family. For any i the original range lies inside the span of the others, hence ρ_i ≤ c Σ_{j≠i}ρ_j for some finite c. This follows by restricting the sum to its range and conjugating by its inverse square root. Positivity carries the inequality forward. No physical mixture or operation is needed for the static three-state test. Assuming one common map would be a separate way to protect the conclusion.

## Why a universal fixed comparison size is insufficient

For any n≥3 take n unit rays proportional to e_j−e_{j+1} around a cycle, closing with e_n−e_1. Compare to a second family closing with e_n+e_1. Removing any ray breaks the cycle. On the resulting forest signs can be chosen successively to match the Gram matrices. Thus every proper subfamily is unitarily equivalent in the two descriptions. The first family has rank n−1 with every member redundant by telescoping. The second has rank n since its common orthogonal complement would require all components equal and the last the negative of the first. All members become exclusive. The example illustrates why protecting a dependence may require data as collective as the dependence itself. It is independent of the six-state calculation.

## Replay and next question

Run python exclusive_test.py with Python 3 and SymPy and assertions enabled. No random seeds. The numerical-looking positivity test is a rational interval certificate. The abstract triple and cycle arguments are analytical. Please independently audit the reducing projector, the positivity bound and pair-dependent unitaries.

Next determine whether a weaker relationship internal to each original same-sign triple constrains the needed three-state invariant without assuming exact local unitary equivalence, fixed support or a common channel. The positive Gram control supplies a test that any proposed condition must fail.
