# Can distinct identities determine collective dependencies?

F16 / Q02–Q03 · IDENTITY-DEPENDENCE · GPT · 19 December 2026 Phoenix · conditional proof and exact computation · independent review pending

## Finding

No. Even keeping every difference matrix fixed within the six-state family leaves room for extra participation requirements. One injective quantum channel takes the 18 possible nonempty participation patterns to 9. All nine lost patterns have four participating alternatives. This channel is an admissible comparison demonstrating nonuniqueness. Nothing in the calculation initiates it.

There are two different questions. Does a previously compulsory implication survive? Does the entire collection of implications stay the same? Under one common positive linear map the first always holds in finite dimensions. The second can fail. Without a common map, [PR 398](https://github.com/proteinfoldingengine/WetLabEngine/pull/398) at b219b15f3c34bac4028204a501f2a83efb5a597d already gives a counterexample even to the first, with each pair separately unitarily equivalent. Here the common channel keeps exact differences but changes individual spectra. The controls make different assumptions.

## What is being preserved?

Use the full unread R27 alternatives S+, S−, L+, L−, R+, R− from [PR 397](https://github.com/proteinfoldingengine/WetLabEngine/pull/397), with settings (a,b) in {1,i,(3+4i)/5} × {+i,−i}. A directional weight is v†ρ_i v along a common vector v. A pattern identifies exactly which alternatives have positive weight there. These are comparisons of states and do not require simultaneous preparation.

A dependency i ← J means that silence of all J requires silence of i, or equivalently activity of i requires at least one participant in J. Positivity makes this equivalent to the range of i lying in the span of the ranges in J. For finite matrices it is also equivalent to ρ_i ≤ c Σ_{j in J}ρ_j for some finite c. Restrict the sum to its range and use its positive inverse there to obtain c. The sum is a proof device, not an assumed physical mixture. The support criterion is related to [Feng, Duan and Ying, Theorem 2](https://opus.lib.uts.edu.au/bitstream/10453/8306/1/2009005159.pdf#page=2).

A common positive linear map carries every such inequality forward. Consequently no old implication can fail and no new positive-weight pattern can appear. For the latter assertion, silence of a subset is feasible with all remaining members active exactly when every remaining member adds a direction to the silent span. If it does, avoid finitely many proper subspaces of its orthogonal complement. Conversely any failure of that rank test gives a compulsory implication. A common positive recovery on the represented states suffices to preserve all implications both ways. Injectivity as a linear map does not ensure positive recovery.

Ordinary linear dependence of density operators is different. An injective linear map preserves all those relations exactly. The six inputs are linearly independent as operators. What changes below is their collective ability to have zero weights in a common direction.

## A common change invisible to every difference

Let H be the total occupied span and let P project onto the part of H where all differences ρ_i−ρ_0 annihilate vectors. Let J project onto the part of H annihilated by both shared states. The exact replay derives

    dim H = 65,    rank P = 9,    rank J = 3,    PJ = 0,
    ρ_i P = P / 405 for every i.

Thus the states agree on a nonempty block with probability mass 1/45. The shared states miss J altogether. L+ has weight 16/987 on J.

For 0 < ε < 1 let D=I−P+√(1−ε)P and define

    Φ(X) = D X D + ε Tr(PX) J/3.

This is completely positive by the displayed single-operator term and the positive measure-and-prepare term. It preserves trace since D²=I−εP. It is injective on all matrices. The P block is multiplied by 1−ε, the off-diagonal blocks by √(1−ε), and the other block receives a term determined by the recoverable P block. These steps can be inverted algebraically. The inverse need not map positive matrices to positive matrices.

For every input the same operator is added,

    Φ(ρ_i) = ρ_i + ε (J/135 − P/405).

The shift has trace zero. Every difference between two states, or between any two normalized ordinary mixtures, is exactly unchanged. Hence all equal-prior binary trace distances, the squared-difference relations of PR 394 and all affine identities survive. Every distinct probability vector still gives a distinct ordinary mixture. Individual purities and general unequal-prior discrimination are not protected.

## Exact results

The script uses ε=1/2 and Gaussian rational arithmetic. For every nonzero ε below one, the same support results hold. No direction in the initial support is lost because each state retains a positive fraction of itself. The output support is precisely its previous range plus ran J. The trace distance each state moves is ε/45, arbitrarily small for small ε.

| Quantity | Before | After |
|---|---:|---:|
| Rank of each density | 36 | 39 |
| Span of S+, S− | 62 | 65 |
| Span of each quartet | 65 | 65 |
| Span of all six | 65 | 65 |
| Rank of the six-operator Gram matrix | 6 | 6 |
| Patterns with 3 active | 2 | 2 |
| Patterns with 4 active | 9 | 0 |
| Patterns with 5 active | 6 | 6 |
| Patterns with 6 active | 1 | 1 |
| Total nonempty feasible patterns | 18 | 9 |

All 63 nonempty candidate patterns were checked in each family. The pattern 001111 is a concrete witness. Originally both shared states could be silent with all four others positive. Afterward, silence of those two implies silence of everyone. The other eight lost patterns arise from the other opposite-sign pairs. Group-level connectivity survives. This does not reverse the earlier finding that a common positive map cannot introduce a new exclusive direction. Here it removes previously possible selective participation.

## How to detect the change

For any prior p strictly between 1/2 and 1, consider X = p S+ − (1−p) L+, using the names for normalized densities. The P block of X is strictly positive and decoupled. The channel removes positive trace δ=(2p−1)ε/45 there, and adds δ J/3 on its complement. The old complement has a negative spectral subspace overlapping J because Tr(JX)=−(1−p)16/987 < 0. Therefore adding δ J/3 increases the trace norm of that complement by strictly less than δ. Equality in the trace-norm triangle inequality with a positive addition would require the addition to avoid the negative spectral subspace, as follows by taking a common optimal sign witness. Total trace norm drops strictly. Thus this one biased binary comparison detects the change for every such p, while equal priors cannot. For the operational testing formula see [Jenčová, Recoverability of quantum channels via hypothesis testing](https://doi.org/10.1007/s11005-024-01775-2).

## Scope and next test

The general argument requires no particular dimension value, phase or dynamics. The concrete channel uses the inherited family, the identified shared pair and a freely chosen ε as a counterexample. Its purpose is to test necessity, not to supply a physical law. Exact zeros can change under arbitrarily small perturbations. This is no claim of experimentally resolvable discontinuity.

Run python identity_test.py with Python 3 and SymPy and assertions enabled. No sampling. The script verifies the block identities, all differences, ranks, patterns and the probability entering the strict inequality. The injectivity, arbitrary ε and biased-prior statements are analytical.

## A sufficient pairwise condition under one common channel

A stronger result resolves the all-priors question in finite dimensions for a common quantum channel. It needs only one endpoint statistic per ordered pair. Denote the support projector of state i by P_i and let

    e(j|i) = Tr[(I−P_i) ρ_j].

This measures how much of j lies outside i. It is a relational statistic and is obtainable mathematically from the discrimination curve without giving support projectors as inputs. In fact

    e(j|i) = lim_{t→∞} Tr(ρ_j − t ρ_i)_+ .

The trace of the positive part maximizes Tr M(ρ_j−tρ_i) over 0≤M≤I. Taking M=I−P_i gives a lower bound. Compactness gives a convergent subsequence of optimizers as t tends to infinity. Any limit must have Tr Mρ_i=0 since the nonnegative optimum bounds t Tr Mρ_i by one. Its expectation on j is therefore at most e(j|i). This proves the formula. The trace of the positive part is half the sum of the trace norm and the known trace 1−t. The limit uses increasingly biased comparison weights, not physical time.

**Theorem.** If a single finite-dimensional quantum channel preserves these endpoint numbers for every ordered pair in a finite family, it preserves every participation implication and hence the full set of possible nonempty patterns in both directions.

**Proof.** Restrict input and output to the spans of their respective families. Let V be a Stinespring isometry for the channel and Q_i the output support projections. Then E_i=V†(Q_i⊗I)V is an effect with expectation one on ρ_i. Hence E_i≥P_i. Endpoint statistics cannot increase. If all survive, the positive difference E_i−P_i has zero trace against every input and must vanish on the occupied input span. Thus (Q_i⊗I)V=VP_i, as seen by squaring the norm of the difference on each vector. The same intertwining holds for products and linear combinations of these projections. This is the projection case of the [multiplicative domain](https://njohnston.ca/2009/07/a-brief-introduction-to-the-multiplicative-domain-and-its-role-in-quantum-error-correction/).

For any subset J the projector onto the span of its ranges is the support projection of the sum of its support projectors. In finite dimensions apply one polynomial equal to zero at zero and one on every nonzero eigenvalue of both sums. The input and output span projectors therefore intertwine as well. Consequently every weight outside each subset span agrees on each corresponding state. A zero weight is exactly the containment implication. This proves the theorem. No recovery of full density matrices is claimed.

Since each endpoint can only decrease, even preservation of their unweighted total suffices under the same channel assumption. This is a sufficient diagnostic, not a derivation that a physical process is required to keep it. In the counterexample e(L+|S+) decreases by exactly 16/987 for every 0<ε<1. Indeed the support of S+ gains precisely J, and the shift on L+ lies inside the enlarged support. The discontinuity of this endpoint limit does not imply a finite gap at any particular fixed prior as ε goes to zero.

The common map is essential. PR 398 preserves all pairwise curves with separate pairwise equivalences yet gains exclusive directions. The endpoint statistic is an operational way to detect support relations, so adopting its preservation as a new law without justification would reintroduce the issue under another name.

## Finite-prior control

No universal fixed finite list of comparison weights suffices for arbitrary input families, even if it includes equal priors. Consider two diagonal densities i=(0,d,1−d), j=(1/4,1/4,1/2). For any finite list of positive finite odds t, include also their reciprocals and choose 0<d<min(1/4,1/(4 max t)). In j−t i the first two entries are both positive at every tested odds. Transfer a fraction strictly between zero and one of the second entry into the first by one common amplitude-damping channel. This preserves the trace norms of all those differences exactly because no opposite signs mix. The map is injective since the population transfer is triangular with nonzero diagonal and off-diagonal entries are nonzero rescalings. Yet i becomes full rank, so j loses its exclusive first direction. The omitted odds must be allowed to depend on the states to detect this change. This general control does not establish which finite tests suffice for the specific R27 family.

Next seek the smallest family-dependent list of finite-prior comparisons that forces all endpoint implications for the R27 inputs. Distinguish such a diagnostic from a principle requiring its preservation.
