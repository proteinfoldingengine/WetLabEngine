# Stationarity of three mutually constraining relationships

Revision 27 · 17 December 2026 · Author derivation pending independent review

**Yes, an unchanged configuration satisfies the static constraints.** They do not imply that anything has to happen. Physical stationarity relative to a particular dynamics is a separate question. No evolution is implicit in the word compatible.

## The test

Use the [third-distinction definitions](THIRD.md). Let P be the writer range, A the antisymmetric sector and C = i[P,A]/h with h = √23/12. For Δ = ρ₊ − ρ₋, write (x,y,z) for the signed expectations of P,A,C. We keep the four preparations as alternatives. They are not steps in a history. Requiring the nonzero response slopes of a previously chosen generator would put dynamics into the premises.

The original α = 0 pair has (0,0,d) with d = 5/(36√23). In the [interior example](BOUNDARY.md) the same four-input Gram matrix instead permits

    (x,y,z) = (−11d/20, 3d/5, 4d/5).

All three entries are nonzero. Each alternative is one consistent density with the specified variance restrictions. The example does not impose both triples on the same pair. Reusing either configuration unchanged preserves its projectors, densities, all overlaps, the reference if retained and every identification previously available. Identity here is a consistency witness. No operation needs to be executed. There is no claim that the actual system is stationary for every possible law.

## What is fixed, and what could differ?

Three exact algebraic comparisons use only the existing space. They specify alternative state assignments, not a sequence or a proposed physical mechanism.

1. Unchanged states satisfy every static premise.
2. Set E = 4C² and W = I − 2E. Since E is the projection onto the two active sector directions, W commutes with P,A,C, including on the remaining space. It preserves every expectation in their generated algebra. Yet in each preparation the weight on the third direction is 80/621. The overlap with its W-reflected encoding is 1−2(541/621) = −461/621. Thus the token–pointer state changes by trace distance √[1−(461/621)²] ≈ 0.670011. This follows by splitting the density into three orthogonal equal-weight copies, each with that same overlap. The full probe has the same distance. This is the earlier [half-turn symmetry](RESTORATION.md) identified algebraically. It shows that stationary statistics of this algebra alone cannot certify full stationarity. It does not preserve every observable outside the algebra.
3. Both reflections 2P−I and 2A−I reverse C because they anticommute with it. Each would reverse nonzero z, preserving global overlaps. The states have a capacity to respond to these changes. Nothing in the premises selects either reflection or requires its occurrence. These comparisons need not preserve the initial response values.

## Stronger rigidity when the complete preparations must stay fixed

The occupied nine-dimensional writer span is the tensor product of a three-dimensional sector coordinate and a three-dimensional input index. After tracing the spectator each preparation is |qⱼ⟩⟨qⱼ| ⊗ I₃/3. Any three of the four normalized qⱼ span the sector coordinate and every pair has nonzero overlap. The symbolic script checks these facts for the original frame. A common unitary preserves them.

Consider any unitary symmetry fixing three of those densities individually. It must map each support to itself. On that support its action has form qⱼ ⊗ b ↦ qⱼ ⊗ Vⱼ b with Vⱼ unitary. Cross inner products imply

    ⟨qᵢ|qⱼ⟩ Vᵢ† Vⱼ = ⟨qᵢ|qⱼ⟩ I₃.

Every overlap is nonzero, hence all Vⱼ coincide. Since the sectors span, the symmetry on the occupied space is exactly I₃ ⊗ V. The converse holds. This leaves no independent rotation of the informational sector, even though a common input-index symmetry is possible. One can extend this symmetry by identity outside the span, preserving P,A,C as well. If each full maximally entangled probe with untouched spectator must remain unchanged as a ray, then V must itself be a scalar phase by full Schmidt rank. No spectator access is used. These are stabilizer classifications, not assumptions about allowed changes.

## Where a nonstationarity claim becomes conditional

For a specified law H = aP − bA, direct commutator algebra gives the signed slopes

    x′ = b h z,     y′ = a h z.

A nonzero z therefore prevents both contrasts from being stationary if at least one of those coefficients is nonzero. This includes the original pair. It is a conditional result from Revision 27, not a proof that nonzero coefficients exist. With no law supplied, the static information still admits the unchanged witness. Even a nonzero operator can act trivially on these states.

## Checks

[Exact calculations](stationary.py) · [Direct full-space checks](stationary_numeric.py). Run from the hypothesis directory with SymPy and NumPy.

    python -B R27/stationary.py
    OPENBLAS_NUM_THREADS=1 python -B R27/stationary_numeric.py

The sector commutant has complex dimension two for P,A,C and dimension one for any spanning nonorthogonal triple of preparation rays. The direct replay checked 64 common encoding frames × four preparations, including nontrivial input-index symmetries and the invisible reflection. Maximum residual was below 1.9 × 10⁻¹⁵. No physical onset, experimental validation or rule selecting among compatible descriptions is claimed.
