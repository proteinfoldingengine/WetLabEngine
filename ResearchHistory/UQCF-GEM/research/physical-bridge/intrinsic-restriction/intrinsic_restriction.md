# Shared participation relative to the differences already present

F16 / Q02–Q03 · 19 December 2026 · Conditional proofs and exact examples · Independent review pending

## Static question

Continue [PR 404](https://github.com/proteinfoldingengine/WetLabEngine/pull/404). Work in the occupied span of a finite family of finite-dimensional density matrices. A common support direction belongs to the range of every matrix. An effect activates label i if its expectation on state i is positive. Rank-one effects give the directional patterns of PR 403.

Let A be the smallest unital complex matrix algebra closed under adjoints containing every operator difference ρᵢ−ρⱼ. This definition picks no state, coordinate orientation or tensor split. Choosing to ask what A alone reveals is a modeling decision. One can equally consider the full states. Their generated algebra can be larger.

For effects in A, the representative of ρᵢ is its trace-orthogonal projection σᵢ onto A. Indeed all expectations on A agree by definition. The projection preserves trace and positivity, since the negative spectral projector of any Hermitian projection would itself lie in A and give an impossible negative expectation. It fixes every difference. Thus the omitted operator ρᵢ−σᵢ is identical for every i. Its direct expectation cannot identify the label, yet it can change which label-dependent cancellations are possible.

A static way to read the support of σᵢ is as the smallest projection in A containing the support of ρᵢ. For any projection p in A, Tr[(I−p)ρᵢ] = Tr[(I−p)σᵢ], and this vanishes exactly for support containment. Hence a shared direction in the restricted description is equivalent to a nonzero intersection of those smallest covering subspaces. No channel has to run to calculate it. Full-space support remains unchanged. For background see [Petz on conditional expectations](https://math.bme.hu/~petz/condexp).

## Three noncommuting states, no external system

For (t,c) in {(1,1),(2,2),(−1,3)}, set v=(1,t,0)ᵀ, u=(1,0,c)ᵀ and

    ρ(t,c) = [u uᵀ/c + (6−c−1/c) v vᵀ/(1+t²)]/6.

These are rank-two densities. The common off-block entry is 1/6 between coordinates 1 and 3. The differences are noncommuting and block diagonal. Exact multiplication and span tests certify that they generate all of M₂ ⊕ C (dimension five), whereas the states generate M₃ (dimension nine). The split is recovered from the differences via the two minimal central projections. A three-dimensional space has no nontrivial tensor factorization. The two sectors are a direct sum in the original space.

Writing P and Q for those projections, the restricted representatives are σᵢ=PρᵢP+QρᵢQ. Every expectation of every difference polynomial is unchanged. Their determinants are 1/108, 7/540 and 1/162. All are strictly positive. In the full description the three kernel lines are independent and the supports have zero intersection. The attainable nonempty patterns are 12, 13, 23, 123. With effects in A every nonzero effect activates all three states. There is no new physical direction in the underlying system. The change concerns which exclusions the restricted description can express.

This is minimal for the noncommuting version. Two states supply one independent difference. In two dimensions any noncommuting Hermitian pair generates the whole matrix algebra, since a nonscalar one gives two spectral lines and the other connects them.

## Why the restricted description is not forced

Let C=ρᵢ−σᵢ. For every real s between −1 and 1 the families σᵢ+sC have identical differences and identical expectations throughout A. They are positive by convexity between ρᵢ and its conjugate by P−Q. Their determinants are (1−s²) det σᵢ. At either endpoint the common support is zero, while everywhere inside it is the full space. The parameter indexes alternatives and carries no temporal interpretation. The difference data cannot tell which realization holds. As a separate control reversing the off-block sign for just one label makes the differences generate the full matrix algebra. Rank two and zero common intersection persist. Thus the mechanism depends on a collective relation.

## Reachability test for all common quantum channels

The following separate theorem tests physical possibility without specifying a particular interaction. It assumes a common completely positive trace-preserving channel fixing every operator difference, and zero common input support. It is not required to obtain the static example.

1. For every nonzero difference D collect its positive and negative parts normalized separately as states. A channel fixes all differences exactly when it fixes all these states. To see necessity, test the difference of the two output parts against the positive spectral projector of D. The trace of the positive part is saturated, forcing the two output parts into opposite sectors and hence to equal the original parts.
2. The collected family occupies the entire original span. A vector annihilated by every difference would have the same ρᵢv in every input range. Zero intersection forces ρᵢv=0 for all i. The sum of the collected states is therefore faithful on the occupied space. Its invariance ensures every Kraus operator preserves that space.
3. Apply the [Koashi–Imoto theorem](https://doi.org/10.1103/PhysRevA.66.022318) to these normalized parts, not directly to the original states. See also [Hayden et al., Appendix A](https://arxiv.org/abs/quant-ph/0304007). In the resulting direct sum of Lⱼ ⊗ Rⱼ each collected state has blocks Bⱼ ⊗ τⱼ with a common faithful τⱼ per sector. Each admissible channel has Kraus operators of form ⊕ⱼ I on Lⱼ tensor Kₐⱼ. The factorization is inferred from the signed differences.
4. For each original state define Wᵢ as the direct sum over sectors of the support of Tr_Rⱼ(PⱼρᵢPⱼ) tensored with the full Rⱼ. These spaces contain the original supports and are invariant under every such Kraus operator. Every admissible output support thus lies inside Wᵢ.
5. The bound is simultaneous and attainable. Discard off-sector blocks and replace each Rⱼ factor by τⱼ after the partial trace. This channel fixes every collected state and gives output support exactly Wᵢ for each i.

Consequently some such channel can create common support exactly when the Wᵢ intersect nontrivially. This characterization uses a known decomposition theorem. Its application here is a deduction with no priority claim. It does not equate the general Wᵢ construction with the simpler trace projection for all families. The identity always remains admissible. Neither a physical restriction of access nor an occurrence follows from existence.

## Replay

Run python intrinsic_restriction.py with Python 3 and SymPy, assertions enabled. The text output records exact arithmetic on the qutrit family and control. The general channel criterion rests on the proof. The question left open is what, if anything, selects the difference algebra as the physically available description.
