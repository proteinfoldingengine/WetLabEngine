# A third state distinguishes the same spectral comparison

F16/Q02-R28-THIRD-STATE · [Scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/2784706ebd875671aee1547501683fd96072fc55/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/THIRD_STATE_SCOPE.md) · [Whole-matrix result, 261](https://github.com/proteinfoldingengine/WetLabEngine/blob/9256d94130169711e91a21ee90fe02411cbc2dd7/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/UNSPLIT_SPECTRUM.md) · [Inherited contrast, 238](https://github.com/proteinfoldingengine/WetLabEngine/blob/e9e200427afc46acfebd400b6b36bd5ffc9686ed/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/BLIND_REMAINDER.md) · [Exact checks](third_state.py) · [Replay](THIRD_STATE_REPLAY.txt)

## What the third state adds

In the original four-state family, the state with the largest second moment among 0, 1 and 2 differs from the Y endpoint in its relation to a third state already present. The same comparison has smaller overlap, greater trace distance and smaller squared fidelity. These are statements about the given matrices. The third state need not perform a measurement or receive anything.

At identity, input 2 and either Y endpoint have total weight 1. Their sums of squared eigenvalues are 21/25 and 84/121. Compare them to the very same state 1. The trace overlaps are 4/15 and 9/22. The trace distances are approximately 0.771 and 0.580. State 1 has been held fixed. The pair involving 2 is more distinguishable in this metric.

A spectral gap alone does not give this result. Under the original contrast guarantee, the spectral gap enters the distance formula with a second term of known sign. Without that guarantee the second term can cancel or overwhelm it. No temporal or causal direction is asserted.

## Setting and quantifiers

Keep the archived qubit-to-qutrit map and the three impossible-label images ρ₀, ρ₁, ρ₂ with either logical Y image ρᵧ. Use a positive contraction B on the qutrit with equal populations Tr(Bρᵣ) = m on those four states. As in [261] write

    Cᵣ = √B ρᵣ √B,       Kᵣₛ = Tr(Cᵣ Cₛ),      Pᵣ = Kᵣᵣ,
    dᵣₛ = Tr((Cᵣ − Cₛ)²)/2,                  tᵣₛ = ‖Cᵣ − Cₛ‖₁/2,
    fᵣₛ = (Tr √(√Cᵣ Cₛ √Cᵣ))²,
    M = (8ρ₀ + 9ρ₁ + 5ρ₂)/22,    Δ = 2(ρᵧ − M),    b² = Tr(BΔ BΔ)/2.

All quantities are unnormalized. The squared fidelity convention f uses no extra missing-mass term. The root notation defines matrix invariants, with no operation prescribed. The other sign of Y is an alternative case, never a required fifth state.

**Main result.** For the whole blind remainder R = I − S or its certified E in [238], b ≥ κ > 0.64485. Here S is the sum of any finite list of blind rank-one effects, S ≤ I. The empty list is allowed. Take any maximizer i of P₀, P₁, P₂ and take k from this table.

| i | k |
|---|---|
| 0 | 1 |
| 1 | 0 |
| 2 | 1 |

For either endpoint y, the following four inequalities hold together.

| Comparison | Strict lower bound |
|---|---:|
| Pᵢ − Pᵧ | 0.0206 |
| Kᵧₖ − Kᵢₖ | 0.0679 |
| tᵢₖ − tᵧₖ | 0.054 |
| fᵧₖ − fᵢₖ | 0.026 |

The same i and k work for both signs. The proof needs only the displayed lower bound on b for this family. Because 0 < m ≤ 1, normalizing each C by m preserves the inequalities and these margins. With just b² ≥ 1/3 the first two comparisons remain strict and the trace-distance margin exceeds 0.0114. No optimality is claimed.

**A version with k fixed before B.** State 1 works for every [238] remainder if i is taken to maximize P₀, P₂. Now Pᵢ − Pᵧ > 0.0039 and tᵢ₁ − tᵧ₁ > 0.048. The overlap and squared fidelity bounds above hold unchanged. The index choices describe simultaneous inequalities among existing entries. They prescribe no physical selector.

## Proof

### 1. Control the off-diagonal overlap

Write Z = adj(B), Aᵣ = adj(ρᵣ), V = −adj(Δ) and

    L(r,k) = adj(ρᵣ + ρₖ) − Aᵣ − Aₖ.

Polarizing the three-dimensional adjugate identity from [261] gives

    Kᵣₖ = m² − Tr(Z L(r,k)),     b² = Tr(Z V).
    Kᵧₖ − Kᵢₖ = b²/2 + Tr(Z W),    W = L(i,k) − L(y,k) − V/2.

If W + cI is positive definite and Tr W > −c, then Tr(ZW) > −c. In a fixed eigenbasis of B this trace is separately affine in its three eigenvalues. It interpolates the eight cube vertices. There Z is zero, a rank-one projector, or identity. This argument bounds the trace on the entire contraction cube, so the vertices need not be blind. Singular B causes no problem.

The leading principal minors of W + cI and the trace of W are as follows. Complex conjugation interchanges the signs of Y.

| (i,k) | c | Tr W | First | Second | Third |
|---|---:|---:|---:|---:|---:|
| (0,1) | 1/10 | 7/132 | 37/220 | 1561/435600 | 22901/47916000 |
| (1,0) | 1/10 | 7/132 | 17/220 | 3611/435600 | 43801/47916000 |
| (2,1) | 7/50 | −43/330 | 87/550 | 2734/680625 | 3473/374343750 |

Thus Kᵧₖ − Kᵢₖ > b²/2 − c for each listed pair, even before comparing their second moments. For [238] this exceeds 0.0679.

### 2. The spectral and pair terms reinforce one another

By expansion,

    dᵢₖ − dᵧₖ = (Pᵢ − Pᵧ)/2 + (Kᵧₖ − Kᵢₖ).

For a maximizer, [261] gives Pᵢ − Pᵧ > b²/4 − 1/12. Hence the distance difference exceeds 0.0782 under [238], or 2/75 under b² ≥ 1/3. The earlier result [261] compared certain distances with a predetermined input 1. This argument follows the actual spectral maximizer, including 0 and 2, and compares trace distances below.

For the fixed-k version apply the same cube argument to W′ = 2Aᵧ − A₀ − A₂ − V/4. Its trace is −861/24200 and the leading minors of W′ + I/10 are 369/4840, 87753/11712800 and 1953013/70862440000. Thus

    (P₀ + P₂)/2 − Pᵧ > b²/4 − 1/10 > 0.0039

under [238]. With k = 1 the distance difference exceeds 0.0679 already from the overlap term alone.

### 3. Pass to trace distance without dropping rank three

For a traceless Hermitian three by three difference X put t = ‖X‖₁/2 and d = Tr(X²)/2. Its eigenvalues have the form ±(t, −u, −v) up to permutation with u,v ≥ 0 and u+v = t. Therefore

    t² − d = uv = |det X|/t

when t > 0. The difference is zero when t = 0 or rank X ≤ 2.

Let D = ρᵧ − ρₖ. Write T and d₀ for its trace distance and half squared Hilbert–Schmidt norm at identity. For X = √B D √B, trace norm contraction gives tᵧₖ ≤ T. Invertible B gives tᵧₖ ≥ λmin(B) T by applying the inverse congruence and the trace norm inequality. Since det B ≤ λmin(B),

    tᵧₖ² − dᵧₖ ≤ |det D|/T = T² − d₀.

Singular B gives the same inequality by rank. The positive root T of x³ − d₀x − |det D| = 0 is below uₖ in the table, as direct substitution gives a strictly positive value and there is only one positive root.

| k | d₀ | Absolute determinant | uₖ |
|---|---:|---:|---:|
| 0 | 303/968 | 41/5324 | 0.5714 |
| 1 | 356/1089 | 15/2662 | 0.5802 |

If dᵢₖ − dᵧₖ > C and d₀ + C > (uₖ + r)², then

    tᵢₖ² − (tᵧₖ + r)² > d₀ + C − (T + r)² > 0.

For both k the rational pairs (C,r) = (0.0782,0.054) and (2/75,0.0114) pass. For k = 1 the pair (0.0679,0.048) passes too.

### 4. Check a different comparison, squared fidelity

Each ρₖ for k = 0,1,2 has rank two. Therefore √Cᵣ Cₖ √Cᵣ has at most two nonzero eigenvalues. The sum and product of those two eigenvalues give

    fᵣₖ = Kᵣₖ + 2√Tr(Z Aᵣ Z Aₖ).

Indeed, the product is the trace of the adjugate. Reversing factor order under adjugation and cycling the trace proves the formula, including singular factors.

Here Aᵢ = aᵢ eᵢ eᵢ† with a = (1/8, 1/9, 2/25). Put x = Z eₖ and J = Aᵧ > 0. Cauchy–Schwarz gives √(x†Jx) ≥ μᵢ |xᵢ|, where μᵢ² = 1/(J⁻¹)ᵢᵢ = det(ρᵧ)/(ρᵧ)ᵢᵢ. Since 0 ≤ Z ≤ I and i ≠ k, |xᵢ| ≤ 1/2 by centering Z at I/2. Thus using μᵢ < √aᵢ and the row-specific c above,

    fᵧₖ − fᵢₖ > b²/2 − c − √aₖ (√aᵢ − μᵢ) > 0.026

under [238]. The exact script verifies these three algebraic inequalities. This estimate uses the off-diagonal geometry independently of which input has highest P.

## Limits tested

* **The third member matters.** At B = I the maximizer is 2. For k = 1 the overlap difference Kᵧ₁ − K₂₁ is 47/330, but for k = 0 it is −9/220. Even equality is possible for a high-P comparison outside the table. For the blind ray h = (1,−1,0)ᵀ + (1+i√7)(1,1,2)ᵀ/2, take B = I − t hh†/14 with t = 21/(33+2√77). Then P₀ − P₊ > 0.05 yet K₊₂ = K₀₂. Input 0 here need not be the maximizer.
* **Remove the contrast guarantee.** Use B with rows (8,2−4i,7−4i), (2+4i,4,3+4i), (7+4i,3−4i,10), divided by 20. It is a blind rank-two contraction of mass 1/5 and b² = 3/275. Input 2 still has the largest P of all five images, including both alternative endpoints. Yet K₊₁ − K₂₁ = −3/1760 and t₂₁² = 89/15000 < t₊₁². Thus the ranking of second moments alone does not imply the ordering in the table.
* **Remove the archived family.** Divide all four matrices below by 20. Let X, Y and U have respective diagonals (12,7,1), (12,4,4), (4,8,8) with zero off-diagonal entries. W has diagonal (2,9,9) and the last two coordinates have upper off-diagonal i and lower −i. These four full-rank densities are affinely independent, and X and W do not commute. X has the largest second moment and exceeds Y by 9/200. For both X and Y, overlap with U is 7/25 and trace distance to U is 2/5. With W the corresponding numbers are 6/25 and 1/2 for both. This control ties these two comparisons only. The identity in step 2 still forces a Hilbert–Schmidt difference.

## Interpretation

The result relates three already specified states without adding a measurement, operation, readout, interaction or time. It establishes joint constraints on static geometry. The spectral gap and overlap gap have a common mathematical source. The proof does not claim that one state causes another to change. The assignment of the same scalar m everywhere remains consistent. A law requiring any pairwise distinction to have an independently realized physical effect remains open. No empirical or priority claim.
