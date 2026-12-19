# Which records together identify the population?

F16 · proposed Q01-R27-JOINT-ACCESS · GPT · 18 December 2026 MST · review/genesis-pin-revision-27-20261217 · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional proof and computer-assisted counterexamples. Author checks only. Independent review pending.

The original click and final Bell probabilities together determine the shared population profile on **any three labelled preparations**. Every pair can fail. Either statistic alone can fail even on all four. The required probabilities are ensemble quantities. Three individual shots do not suffice.

Keep precisely the [common-strength comparison](LOCAL_ACCESS.md) with the full reference complex Gram up to column phases, shared populations (72−8k,3k,5k)/72, free row phases, fixed original detector and [Bell relay](RELAY.md). The [classification](WRITER_STRENGTH.md) leaves k = 1, 5/3 or K = 847/1048. We do not assume the unknown source has the detector's strength. This is a stronger premise than the five overlap magnitudes in TP-0006.

## An existing detector defines the direction

In the occupied coefficient space write p = (8,√3,√5)/√72, P = pp†, Q = I−P, S the scalar projector and T = I−S. The click effect E = QTQ has eigenvalues 0, 8/9 and 1. Its unique unit-eigenvalue ray is r = (0,√5,−√3)/√8. For a normalized arm q let C be its click probability, B its final blank–spectator Bell probability, and D = (B−(1−κ)/9)/κ with κ = −7/2304 from the [archived implementation](relay.py). D is the Bell probability before relay.

Only scalar Kraus slots have nonzero trace, so the pre-relay Bell effect is F = PSP + QSQ. Direct matrix multiplication gives

    rr† = 9E² − 8E = 64I − 63E − 72F,
    R = |r†q|² = 64 − 63C − 72D.

This spectral projector is fixed by the inherited detector. The binary mean C alone does not give the mean of E². Squaring a binary observation just returns that observation. The second statistic recovers the missing expectation. The coefficient on B has magnitude 165888/7, so exact identification gives no practical finite-sample guarantee.

There is a second way to see the information accounting. Conditional on P, SQ or TQ where nonzero, D is respectively 8/9, 1 or 0. Apply the same affine relay formula on each branch. Thus Pr(P) = 9(1−C−D), Pr(TQ) = C and Pr(SQ) follows by normalization. The two means are equivalent to the full three-outcome distribution. Even a paired click/Bell record adds no further distributional information because Pr(click and Bell) = C(1−κ)/9. The argument assumes unchanged routing and classical flags.

## Why three suffice

Let x = 96R/5 = k(1−cos δ), where δ is the relative phase of the two non-scalar rows. Use the [exhaustive row patterns](LOCAL_ACCESS.md). It suffices to take arms 0,1,2. The double swaps (01)(23) and (02)(13), the latter with conjugation, cover all omissions and preserve the real detector statistics. This reindexes witnesses without imposing symmetry on a preparation.

For k = 1 or 5/3, arms 0 and 1 have opposite relative phase factors. Hence x₀+x₁ = 2k. For K, x₁ = x₂ and each x is at most 2K. This excludes confusion with 5/3 since 2K < 5/3.

At K the two non-scalar rows have second entries M,N satisfying 3K M + 5K N = 8K−10 after removing row phases. Put

    a = cos²(arg(M/N)/2) = ((8K−10)²−4K²)/(60K²).

By the cosine sum and difference identities every K pair satisfies

    [1−(x₀+x₁)/(2K)]²/a + [(x₀−x₁)/(2K)]²/(1−a) = 1.

For k = 1 the weight-3 row has third entry N with 64M+3N = 64+3i. Its two solutions have Re N = 0 or 384/4105 by reflection about the direction of 64+3i. Equality x₁ = x₂ requires −cos δ₀ = cos(δ₀+arg N), hence cos² δ₀ = (1−Re N)/2. The ellipse left side then equals 430753/345472 or 1632470569/1418162560. Both exceed one. This rules out the last ambiguity using only three R values.

## Why two can fail

The [verifier](joint_access.py) certifies exact simultaneous coincidences. Each row may use a different witness.

| Available statistics | Indistinguishable k values |
|---|---|
| Both on 01 | 1 and K |
| Both on 02 | 1 and 5/3 |
| Both on 03 | 1 and 5/3 |
| Click on all four | 1 and K |
| Bell on all four | 1 and K |

The same swaps give the remaining pairs. The code expands 72C and 72D in the three row phase products, using the positive sign choices of [the quartet construction](quartet_access.py). Coordinates 0–3 are clicks and 4–7 are pre-relay Bell probabilities. For each four-equation difference G in four real Cayley parameters, an approximate inverse H is rounded to dyadics. With center c and radius t rounded down from 10⁻⁷, outward [integer intervals](finite.py) certify componentwise

    |H G(c)| + t |I−H J(box)| 1 < t 1.

Thus u ↦ u−H G(u) contracts the closed box into itself and H is invertible. The root is exact despite approximate seeds. Run python joint_access.py with assertions, NumPy and SymPy in this directory. [Frozen output](JOINT_REPLAY.txt) · [input revision](https://github.com/proteinfoldingengine/WetLabEngine/commit/c14ac008e938ddb3089a3b27cd1a0d05d3f28533).

## Access and necessity

The archived relay sums over the old flags and token. Keeping a classical copy elsewhere or tracing it out gives the same onward channel by linearity. Only the former makes the old outcome separately available there. Neither possibility requires a change to the global source Gram. The isolated blank remains I/3 on this probe. No existing step compares labelled probabilities across preparations. This answers the access question negatively for compulsory delivery of these records under these premises. It leaves open other ways to infer the profile.

The detector defines a distinguished direction, yet neither that fact nor the inference selects a strength, enforces its persistence or generates an interaction. A useful next test is whether the same direction can be recovered from the source relationships when the detector is allowed to vary independently. A common rotation of an unconstrained source preserves its Gram, so any proposed identification must explain what fixes the relative orientation.

A first obstruction already holds inside the shared writer. Multiplying the last row of every reference column by exp(iθ) preserves all populations and the entire Gram. The first arm then has R = 5(1−cos θ)/96, sweeping [0,5/48] against the fixed detector. Equivalently rotate the detector oppositely against the fixed source. Thus the source data cannot determine even this single projection without alignment. What remains to test is whether a pre-existing additional relation fixes the alignment while leaving k free.
