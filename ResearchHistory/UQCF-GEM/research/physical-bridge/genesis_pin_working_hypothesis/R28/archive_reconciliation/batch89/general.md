# Batch 89 extension · All finite-dimensional pairs, including singular differences

Coordinator proof for independent challenge. The map premise is conditional throughout.

For each tested pair let D be the difference of its two density matrices. Call an effect F optimal when 0 ≤ F ≤ I and Tr(FD) equals half the trace norm of D. Such effects equal identity on the positive space, vanish on the negative space and are arbitrary effects on the kernel, with no cross terms between these spaces.

**A nonidentity idempotent quantum channel on the same finite-dimensional system preserves every tested trace distance if and only if some single proper nonzero orthogonal projection Q commutes with at least one optimal effect for each pair.** The choice of effect can depend on the pair. Equivalently Q has no matrix elements connecting the positive and negative spaces of any tested D. This characterization uses no chosen measurement protocol.

## Proof

Given Q and commuting effects, pinching across Q and I − Q preserves each witness and hence each distance by duality and contractivity. Pinching is idempotent and changes a superposition across the two blocks.

Conversely let E be a nonidentity idempotent channel and T its unital adjoint. Pull an optimal output effect back by T for each pair. The resulting F is optimal by distance equality and fixed by T by idempotence. It remains to exhibit one split respected by all these F.

Write E(A) = Σ Kᵢ A Kᵢ† and Vx = Σ Kᵢx ⊗ |i⟩. Let ω = E(I/d) and S be its support. Then E(ω) = ω. For each fixed F,

    W = (F ⊗ I)V − VF
    W†W = T(F²) − F²
    Tr(ω W†W) = 0.

Thus W vanishes on S and F Kᵢ x = Kᵢ F x for x in S. Every Kᵢ has range in S by the expression for ω. Moreover the Kᵢ S together span S by stationarity of ω. Hence F maps S into S. Since F is Hermitian it commutes with the projection onto S. If S is proper we are done.

If S is the whole space, every Kᵢ commutes with every F, as does its adjoint. Some Kᵢ must be nonscalar since E differs from identity. Take a nontrivial spectral projection of its nonscalar real or imaginary Hermitian part. This works simultaneously for every pair.

Finally, if F commutes with Q then ⟨u,Qv⟩ = ⟨Fu,Qv⟩ = ⟨u,QFv⟩ = 0 for positive u and negative v. Conversely if all these entries vanish, project onto the span of Q applied to the positive space and (I − Q) applied to that space. This span contains the positive space, is orthogonal to the negative space and reduces Q. Its projection is an optimal effect commuting with Q.

## Why the kernel matters

Use three pure-state pairs with positive rays proportional to (1,0,0), (1,1,0), (1,0,1) and respective negative rays (0,1,0), (0,0,1), (0,1,0). Each pair is orthogonal. The positive projections alone have scalar common commutant because the rays span and are connected by nonzero overlaps. Yet the complement of each negative projection is also optimal. These three alternatives commute with the first-coordinate projection. Pinching there changes two positive states and preserves all three distances. The replay checks these statements exactly.

The test requires one common projection across all pairs. No actual readout or event follows. Even when the criterion permits change, identity remains allowed.
