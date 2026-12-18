# Does the local difference affect the other term?

Revision 27 · Author calculation pending independent review · [Prior local result](LOCAL.md)

**No direct response to the local part alone. A nonzero contribution to the rate of change of the other term's response is unavoidable in this model when both terms are present.** The contribution does not establish that the other term needs the local signal to act.

## What is being compared

Keep exactly the states, coordinates and H = aP − bA from the prior test. Trace out the spectator throughout. Let Δ = ρ₊ − ρ₋ on the token and pointer, and write

- X = Tr_pointer(Δ) ⊗ I₃/3 for the uniquely defined token-local part under the Hilbert–Schmidt orthogonal split.
- C = Δ − X for the remaining correlations. Both partial traces of C vanish since both pointer marginals are I₃/3.
- F(Z) = −ia[P,Z] and G(Z) = ib[A,Z] for the contributions to the density derivative.

The response difference attributed to the −bA component is G(Δ). Its derivative under the unchanged generator is G(F+G)(Δ). These are operators, with no new readout or observed event assumed. The distinction concerns the action on the state. The generator itself never changes. A derivative of simultaneous dynamics supplies no ordering rule.

## Exact obstruction and implication

The token difference has a common eigenvalue per slot in each of the three sectors S,A,B, denoted dS,dA,dB. Thus X = (dS S + dA A + dB B)/3, including the pointer identity in each sector. Directly G(X)=0. All instantaneous G response is due to C. Also F is the only term that changes these sector populations.

The local contribution to the derivative of G is GF(X) = ab[A,[P,X]]. For j = S,B its A-to-j matrix block is

    A GF(X) j = ab (dj − dA) A P j / 3.

Both connecting blocks of P are nonzero by the writer weights. For ab ≠ 0 both blocks vanish together only when all three slot values coincide. The token difference is traceless, so this forces X = 0. Conversely X = 0 makes the contribution zero. This is a necessary and sufficient statement for the **local contribution**, without a general claim that C cannot cancel it. If either coefficient is zero the mixed term vanishes. No step of this proof applies a pulse or inserts an intermediate projection.

## Check for actual cancellation on the original balanced trajectory

For a=b=1 let θ = √(23/24) s and c = √138 sin(θ)/414. For a Hermitian rate Y, inspect the signed block coefficient

    q(Y) = −Re Tr[(AV)† Y (BV)] / [(1/24)(5/72)].

This is a mathematical diagnostic on the joint derivative, chosen for analysis. It does not require a physical monitor. The exact calculation gives

    q(GF(X))       = c (128 + 10 cos θ)/69
    q(G(F+G)(Δ))  = c (64 + 20 cos θ).

Both vanish at sin θ = 0, when the token difference also vanishes. Elsewhere both have the same sign. The local fraction of this one signed coefficient ranges between the limiting values 1/42 and 118/3036. The remainder from C alone is nonzero. No inference about a percentage of total information, power or probability follows.

The [symbolic replay](feedback.py) uses the invariant three-sector basis from local.py. If Δ = Σ Zᵢⱼ VᵢVⱼ†/3 with Vᵢ = iV for sector projector i, its density coefficients evolve as U Z U†. Substituting t = tan(θ/2) turns the comparison into rational identities. The missing half-angle point is checked by a limit.

## Physical control and its limitation

Simply replacing the two local states by their average at fixed correlations is generally invalid. At every nonzero signal here dA ≠ dB, so some A or B slot changes. Each of those sectors has dimension greater than the rank-three joint preparation. The sign losing weight in that sector becomes negative on a vector in the sector orthogonal to its support.

Use separate comparison states σ± = (1−ε)I₂₇/27 + ερ± with ε = 1/8. Compare them to τ± = σ± ∓ εX/2. All have unit trace. Since the operator norm of X is at most 1/3, their smallest eigenvalue is at least 7/216 − 1/48 > 0. The τ pair shares a token marginal. Its joint correlation difference is still εC. Its instantaneous G contrast is unchanged, but the rate contrast differs from the σ pair by precisely εGF(X). In the balanced case the correlation term still produces a response when the local distinction is removed. These are valid alternative test states on the same space. They are not inserted in the evolution or claimed to arise from the original preparation.

[Full-space replay](feedback_numeric.py) tested 128 phases, including both zeros. The smallest mixed-control eigenvalue was 0.03131 and the largest numerical residual was 3.11 × 10⁻¹⁵. Unmixed midpoint replacement failed at all 126 nonzero points. Run from the hypothesis directory with SymPy, NumPy and SciPy.

    python -B R27/feedback.py
    OPENBLAS_NUM_THREADS=1 python -B R27/feedback_numeric.py

This establishes a model-dependent contribution to changing dynamics, not an autonomous switch, a need for the local distinction for all responses, or a universal law. Any stronger mediation claim should specify a physical output and a valid control within the original source family.
