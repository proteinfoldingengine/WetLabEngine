# What protects minimal participation?

F16 / Q02–Q03 · 19 December 2026 · Conditional proofs and exact computation · Independent review pending

## Answer

Distinctness alone is insufficient. Even retaining every difference between normalized mixtures can lose every original minimal pattern. A precise stronger condition can be stated using only yes/no questions about distinguishability. Whether that condition is physically protected remains open.

For a finite family of density operators a nonzero direction activates exactly those labels with strictly positive expectation in it. A minimal pattern is an attainable nonempty active set with no attainable proper nonempty subset. Keeping a pattern attainable and keeping it minimal are different questions. The negative example loses even attainability. The positive equivalence below concerns exact preservation of the whole list of minimal patterns.

## Six-state counterexample

Replay [PR 401](https://github.com/proteinfoldingengine/WetLabEngine/pull/401) at ff87c66ca0a57dc7d1bd6c1fea4980da73ba5adf. Use its occupied projector H and the occupied block P on which all states agree. The ranks of H, P and B = H − P are 65, 9 and 56. Every ρᵢP equals P/405. Compare the family with

    σᵢ = ρᵢ − ε P/405 + ε B/(45·56),     0 < ε < 1.

The two corrections have opposite equal trace. The retained weight on P and the addition on B make every σᵢ strictly positive throughout H. No direction outside H acquires weight. Thus only the all-six pattern remains. Both original triples and all nine original quadruples disappear. Each state moves trace distance ε/45, arbitrarily small. This is a specialization of the common shift in [PR 400](https://github.com/proteinfoldingengine/WetLabEngine/pull/400). The comparison needs no actual dynamics. It is also realizable by the channel given there.

For every coefficient list summing to zero, the entire corresponding signed operator sum is fixed. Thus every normalized mixture difference, affine dependence, and equal-prior binary success probability for mixtures is fixed. Even for any number k of normalized mixtures with equal priors, the success probability of every complete k-outcome guessing measurement is unchanged. The added term is Tr[(Σ Eⱼ)(σ₁−ρ₁)]/k = 0 by completeness and trace preservation. Individual outcome probabilities can change. Unequal priors need separate analysis.

The replay checks ε = 1/2 using exact Gaussian rationals. All 15 state differences are nonzero and identical before and after. The old 18 nonempty patterns reduce to one. Of 64 subsets, 23 change from failing to cover H to covering H. This result does not assert preservation of all operational information or global reversibility.

## A separate control with all proper subfamilies equivalent

For any n ≥ 3 use coordinates indexed by n-bit words of odd parity in one realization and even parity in the other. State i is diagonal and uniform on coordinates with bit i set, each of weight 1/2^(n−2). Both spaces have 2^(n−1) coordinates. The unused all-zero word is harmless. Given any proper subset of labels flip a bit outside it. This coordinate permutation intertwines every state in that subset exactly. Hence all its quantum statistics match up to that common permutation, for arbitrary priors. The permutation can depend on the subset.

Active sets are unions of the nonempty word supports. Odd parity gives singleton minima. Even parity gives every pair and no singleton. There is no single simultaneous unitary equivalence of the full families. This control is separate from the common-shift example. It does not assert that both guarantees hold simultaneously. The proof works for every n ≥ 3 and the replay checks n = 3 through 9.

## Exact qualitative criterion

Say S covers the family when no direction silent on S activates any label. Equivalently the closed span of its supports is the occupied space. The maximal noncovering sets are precisely the complements of the minimal patterns. Indeed S fails to cover exactly when its complement contains a nonempty attainable pattern, hence a minimal one by finiteness. Consequently two labeled families have identical minimal lists if and only if all subset cover answers agree. No numerical ranks are needed.

There is an operational test of this criterion. Let ω be any strictly positive mixture of the whole family and ω_S any strictly positive mixture over a nonempty S. For t > 0 consider

    g_S(t) = sup over 0 ≤ E ≤ I of Tr[E(tω − ω_S)].

This is the excess over always guessing S in binary discrimination with prior odds t for the whole family, multiplied by 1+t. See [Khatri and Wilde, Theorem 5.3](https://www.markwilde.com/PQCT-khatri-wilde.pdf#page=251). The quantities are mathematical diagnostics. No specific receiver, mixture weights or measurement are asserted to exist physically.

In finite dimensions S fails to cover exactly when g_S(t) is positive for every t > 0. A direction missed by S gives a strictly positive gain at any odds. Conversely if S covers, ω_S dominates cω for some c > 0 by its positive least eigenvalue on the occupied span. Thus g_S vanishes for small enough t. The binary answers are independent of the positive mixture weights. In infinite dimensions the dominance step may fail. The general test is whether an effect with zero probability under ω_S has strictly positive probability under ω, directly equivalent to noncoverage by the kernel projector.

Equal-prior data sample only t = 1. In the six-state example all those gains are unchanged while 23 small-odds answers change. Exact recoverability by a common quantum channel after a common forward channel would protect the answers since effects pull back in both directions. Neither that condition nor preservation of the qualitative answers follows from distinctness. For the original list, union closure then guarantees all 18 original patterns remain available if the minima are fixed, without ruling out extra patterns in other realizations.

## Scope and replay

Run python minimal_participation.py with Python 3 and SymPy, assertions enabled. See minimal_participation.txt for output. The algebra proves the general claims. No activation, law of transformation, dimension selection, or finite experimental resolution follows. The next question is whether the original family fixes any qualitative answers once the freedom to add a shared term is removed. In particular, test ambiguity of the common offset using positivity and trace alone when the states have no common occupied direction.
