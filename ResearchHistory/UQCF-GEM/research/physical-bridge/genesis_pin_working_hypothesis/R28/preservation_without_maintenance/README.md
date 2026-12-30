# Does preserving an indispensable relationship require an ongoing process?

F16/Q02-R28-PRESERVATION-WITHOUT-MAINTENANCE · Working R28 analytical companion · 30 December 2026 UTC

**No under the static premises.** There is a stronger restriction in the existing four-state example. If any two of its six pairwise trace distances are fully retained in one part of a hypothetical joint representation, the other part must be locally identical for all four alternatives. Either requirement can be indispensable for this conclusion. There is also a sharp bound for partial retention.

## What the unchanged realization proves

Let C be the existing constraints on a realization R. A relation is indispensable for a stated conclusion when that conclusion follows with it and can fail upon its removal. This quantifies over alternative assignments. Removing a premise in a proof is no physical disturbance of R.

If C has a realization and preservation means retaining the values already present, keep that same realization, including every global matrix. Each equality still holds. Even if a comparison is requested, the diagonal pair (R,R) satisfies every such preservation test. If one voluntarily introduces any index set, the constant assignment satisfies all pointwise copies of C and all equality comparisons. Without an index the single realization itself suffices. Neither a comparison nor a time parameter is needed. To compel maintenance one must derive a condition that fails in that realization absent intervention. For example, positing unavoidable degradation would supply new content. An inconsistent C would supply no physical model at all.

This argument is limited to satisfiable static constraints and reflexive preservation. It does not forbid hidden activity or rule out a further law. An invariant under an assumed nontrivial action answers a different question.

## Stronger diagnostic on the actual quartet

Use §4.11 with v in {x,y,z,h}, the three unit coordinate vectors and h=−(2,3,6)/7. For 0<q≤p<1 and Pauli vector σ use proof coordinates

    ρ_v = [I₄ + diag(p σ·v, −q σ·v)]/4.
    Δ = ρ_v − ρ_w = L diag(p σ·n, −q σ·n)/4,
    n = (v−w)/L,   L = |v−w|,   D = ‖Δ‖₁/2 = (p+q)L/4.

Only in this diagnostic, consider an arbitrary common finite isometry V from the quartet carrier into A⊗B. Isometry preserves the whole, with exact recovery on its image. A and B are comparison factors, neither derived nor presumed physically created. All ratios below divide a marginal trace distance by its corresponding original D. No measurement is performed. The variational characterization of the trace norm uses a mathematical test, the sign of a Hermitian difference, with either sign allowed on its kernel.

Prescribe any lower bounds r_j∈[0,1] for the A ratios of some edge directions n_j. Choose a single target edge direction k for B. Define

    K = {a∈ℝ³ : |a|≤1 and |n_j × a|² ≤ 1−r_j² for every j}.

**Sharp interval.** The achievable B ratios on k are exactly [0, max_{a∈K}|k·a|]. One construction of dimensions 4 and 2 suffices for each point. This is for lower bounds and a single target. No simultaneous optimization of different targets is asserted. This extends the exact support tests in §§4.31 and 4.38 in a specific family to partial retention. No general priority claim is made.

### Necessity by positivity

Fix one optimal binary sign test on B for k. For each j take an optimal binary sign test on A for n_j. Their joint effects pulled back to the original space are G_{αβ} = V†(P_α ⊗ Q_β)V for signs α,β∈{−1,1}. The A test can change with j. The B marginal is fixed. The following argument actually needs only positive joint effects summing to I and the same B marginal in every pair.

Write the two diagonal blocks of each G as c₊I+g₊·σ and c₋I+g₋·σ. Positivity gives |g_±|≤c_±. Each block's four scalars sum to one. Put

    g_{αβ} = (p g₊ − q g₋)/(p+q),
    u_j = Σ α g_{αβ},    a = Σ β g_{αβ}.

Thus Σ|g_{αβ}|≤1 and a is common. Direct substitution of Δ and Tr(σ_i σ_j)=2δ_ij gives the actual A ratio n_j·u_j and B ratio k·a, choosing the signs for nonnegative scores. In particular |a|≤1. With P the projection onto n_j and Q=I−P,

    |P u_j + Q a| ≤ Σ |α P g_{αβ} + β Q g_{αβ}| = Σ |g_{αβ}| ≤ 1.

The two components are orthogonal. Squaring proves (n_j·u_j)²+|n_j×a|²≤1. If no A tests are requested, the B marginal alone gives |a|≤1.

### Attainment with all global information intact

For nonzero a let b=a/|a|, t=√(1−|a|²), S=diag(σ·b,−σ·b), P_±=(I±S)/2. Define

    Vψ = P₊ψ ⊗ |0⟩ + P₋ψ ⊗ (t|0⟩ + √(1−t²)|1⟩).

The two original projectors are orthogonal and sum to I, so V†V=I. At a=0 use Vψ=ψ⊗|0⟩, or retain the original space alone for the primary static test. The A marginal keeps the component of each Pauli vector parallel to b and multiplies the perpendicular part by t, since the two flag vectors have overlap t. The B difference is D(k·b) times the difference of the two flag projectors. Their trace distance is √(1−t²). Hence

    A ratio on n = √(1−|n×a|²),      B ratio on k = |k·a|.

Every a in K works. Compactness gives a maximum and scaling a toward zero covers the interval. The flag construction supplies an existence witness only. It does not identify an initial blank record, a mechanism or an occurrence.

## Two indispensable constraints, with a deletion test

Any two distinct edges are nonparallel by affine independence. Exact retention on one direction n forces a parallel to n. Retaining a second direction m at fraction at least r then gives

    maximum B ratio = |k·n| min(1, √(1−r²)/|n×m|).

For r=1 the maximum vanishes on every target, forcing all four B states to be identical, even at p=q. With only n retained exactly, the same edge can be fully visible to B. More stringently, protect xy and xz and test the *same third edge* yz. Deleting either protection raises the maximum on yz from zero to 1/2. Both premises are indispensable for that silence claim. Exact protection of xy and retention of xz at least √13/5 allow at most 4/5 on B for target xy, attained with t=3/5.

There are 57 subsets of size at least two among the 64 subsets of six edges. Each forces silence. Neither silence nor availability of a record requires anyone to sustain it. No time, interaction, noise, reset, receiver selection or evolution law follows. Correlations of the joint state can still depend on the alternative.

**Next test.** If the same record must distinguish several target pairs, which individually attainable upper bounds are jointly attainable by one representation? The individual optimizing B tests may differ. A simultaneous-record demand is a conditional diagnostic only.

[Prospective scope](SCOPE.md) · [Checks and limits](CONTROLS.md) · [Exact code](verify.py) · [Replay](REPLAY.txt)
