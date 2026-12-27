# Can a signal on C resolve the phase ambiguity?

F16/Q02-R28-POLARIZED-THIRD-QUBIT · 27 December 2026 Phoenix · RAOP 1.2 · working R28 §5.10.6 · companion to [195]

[Computational scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/05940092506a39c68b8bd90d33e5cdb350521a98/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/polarized_third_qubit/SCOPE.md) · [Previous proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/96ff5999277ba709b728040e3b428e19a78d99ff/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/unchanged_reference/README.md) · [Previous review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8124275478) · [Correction](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8124342558) · [Prior disposition](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8124525866)

**A signal on C forces a stronger signal in each overlapping pair, yet leaves a twofold ambiguity.** If C can distinguish the two alternatives at all, AC and BC must each distinguish them strictly better. Each pair state also fails to commute with the lifted state of C. Even so, rotating by half a turn about the very direction picked out by C exchanges opposite configurations. We prove this over the whole fixed-AB family and give a sharp bound on a different distinction invisible to all proper marginals.

## 1. What is supplied

Use the same labeled three qubits and two alternatives σ_R=R/2 and ρ_R=(I₈−R)/6. R ranges over every rank-two orthogonal projector satisfying Tr_C R=B₀, so both AB states are held exactly fixed. In the local bases of §5.10.4,

    p=Φ+,   m=Φ−,   B₀=(1+r)|p⟩⟨p|+(1−r)|m⟩⟨m|,   0<r<1.

Write g=1−r². This keeps the global information of both alternatives on one common unitary orbit. We make no claim that a change occurs. In particular the original silent Q remains feasible. A single deterministic output chosen from Q covariantly under local unitaries can only reach the earlier circle, where C is maximally mixed. Here we ask what the larger allowed set implies **if** a C signal is present. That condition is not derived from Q.

Use D_X for the trace distance between σ_R and ρ_R restricted to X at a single R. Use d(σ_R,σ_R′) for a comparison between configurations. Trace distance is half the trace norm. These two comparisons have different meanings.

## 2. Reduction to three real vectors

Positivity and the kernel of B₀ confine R to span{p,m}⊗C. Write X,Y,Z for Pauli matrices in this ordered logical AB basis and τ for the Pauli triple on C. The identity on this four-dimensional support is I₄. The expansion of J=2R−I₄ has the form

    J = r Z⊗I + I⊗(c·τ) + X⊗(u·τ) + Y⊗(v·τ) + Z⊗(w·τ).

All coefficients are real. The scalar and Pauli coefficients of J²=I₄ are necessary and sufficient. The coefficient of I⊗τ gives rw=0, so w=0. The rest reduce to

    c·u=c·v=0,      u×v=r c,      k²+h+s=g,
    k=|c|,    h=|u|²,    s=|v|²,    b=u·v.

In particular hs−b²=r²k². Conversely these constraints give a traceless Hermitian involution and hence a rank-two projector with the required AB reduction. The C state of σ_R is (I+c·τ)/2. The vector c is its polarization.

For comparison with §5.10.5 let L=|p⟩⟨p|⊗I_C and take

    M = Tr_B i[L,R] = Z_A⊗(v·τ)/2,
    N = Tr_B R = [I_A⊗(I+c·τ)+Z_A⊗(u·τ)]/2.

Here Z_A is the physical Pauli matrix on A. Indeed, tracing out B sends logical I to I_A, logical X to Z_A and logical Y,Z to zero. Exchanging A and B yields the same formulas. All other proper states follow by reduction or complementation.

## 3. The previous invariant fills a disk

Keep exactly the single-configuration invariant of §5.10.5,

    Ξ = 2[Tr M² + i Tr(MN)]/g − 1 = 2(s+ib)/g − 1.

The vector constraints imply

    h = [r²(g−s)+b²]/(r²+s),
    k² = [s(g−s)−b²]/(r²+s) = g²(1−|Ξ|²)/[4(r²+s)].

Thus every candidate has |Ξ|≤1. Conversely a point of that disk gives s=g(1+Re Ξ)/2 and b=g Im Ξ/2. The formulas yield nonnegative h,k² with hs−b²=r²k². Choose two vectors with the resulting Gram matrix and take c=(u×v)/r. This includes s=0, when v=0 and h=g. Every point is achieved.

**Completeness at fixed r.** The trace formula is invariant under all physical local unitary changes of basis since L is obtained spectrally from Tr_C R. Equal Ξ gives the same ordered Gram matrix for u,v. An isometry between their spans extends to a proper rotation in three dimensions because the span has dimension at most two. It also sends c to its counterpart by the cross-product equation. A unitary on C realizes that rotation, so equal Ξ is sufficient for equivalence. Complex conjugation sends Ξ to its conjugate.

This disk classifies configurations up to local unitary changes of basis. The earlier (x,y) disk of §5.10.4 compared each candidate with a supplied original Q. They are different disks. At k=0 the present disk reduces to its boundary and, for the aligned phase circle, Ξ=(x+iy)². The interior is precisely k>0.

## 4. What polarization forces and what it leaves ambiguous

Since c is perpendicular to u, the eigenvalues of the difference operators give

    D_C = 2k/3,    D_AC = D_BC = (2/3)√(k²+h).

For example Δ_AC=σ_AC−ρ_AC=[I_A⊗(c·τ)+Z_A⊗(u·τ)]/3, whose square is (k²+h)I₄/9. The product hs≥r²k² and h+s=g−k² imply 0≤k≤1−r and

    λ₋ ≤ h ≤ λ₊,    λ± = [g−k² ± √((g−k²)²−4r²k²)]/2.

These endpoints are attained by perpendicular u,v of lengths √λ₋,√λ₊ in either order. For k>0, λ₋>0. Both pairs must therefore exceed the individual C distance by a strictly positive amount in squared distance, at least 4λ₋/9. There is no positive floor uniform as k goes to zero.

The enhancement involves correlations. On AC,

    [σ_AC,I_A⊗σ_C] = (i/4) Z_A⊗[(u×c)·τ],
    ‖[σ_AC,I_A⊗σ_C]‖₁ = k√h > 0    for k>0.

BC obeys the same identity. This concerns the pair and its own lifted marginal. The two alternatives on AC commute with each other, being affine in N. No measurement, entanglement or physical trigger is inferred from this commutator.

**The simultaneous reversal survives.** A π rotation on C about c fixes its polarized state while sending (u,v) to (−u,−v). If k=0 use a perpendicular axis to the collinear vectors. This reversal preserves Ξ and AB. At k>0 it changes both pair states in a fixed alignment. Yet a reference computable by one local-unitary-equivariant rule with identical value at the two configurations is fixed by this rotation. No invariant comparison with that common reference can distinguish the two. Polarization supplies a direction but does not fix the transverse sign.

## 5. A different sign can be hidden from every proper marginal

Fix every single-qubit and pair state in one common alignment. Then c,u are known from the reductions and s=g−k²−h. For k>0 we have h>0, so

    v = (b u + r c×u)/h,    b = ±√(hs−r²k²).

There are exactly two completions when b≠0, one when b=0. Only the component of v along u reverses. Unlike simultaneous reversal these completions keep the proper states identical and have **distinct** local-unitary invariants when b≠0. They have conjugate Ξ and become equivalent if conjugation is also allowed. One may put c along +Z and u along +X on C. In this frame the two completions are complex conjugates.

The global σ difference is proportional to Y⊗(u·τ) on the support. Its four singular values are |b|/(2√h), so

    d(σ₊,σ₋)² = b²/h = 1−(r+k)² − (h−rk)²/h.

The sharp maximum at fixed r,k>0 is √(1−(r+k)²), attained when h=rk. To see feasibility take c=k e_z, u=√(rk) e_x and v=±√(1−(r+k)²) e_x + √(rk) e_y. At k=1−r the two choices coalesce. At k=0,h>0 the division remains valid with c=0. At k=h=0 the direction of v is arbitrary with length √g and all such directions form one local orbit.

### Exact example

Take r=3/5, k=1/5, c=(0,0,1/5), u=(√3/5,0,0), v=(±3/5,√3/5,0). Both configurations have the following values.

| Comparison | Trace distance |
| --- | ---: |
| σ versus ρ on C within either configuration | 2/15 |
| σ versus ρ on AC or BC within either configuration | 4/15 |
| σ₊ versus σ₋ on any single qubit or pair | 0 |
| σ₊ versus σ₋ on ABC | 3/5 |

Here Ξ=1/2 ± 3√3 i/8. The hidden sign of b survives in a single global configuration. The original simultaneous reversal cannot be distinguished intrinsically. Neither conclusion identifies a history.

## 6. Boundaries, checks and prior work

At r=0 the top rank-one projector is ambiguous and the strict enhancement can fail. For example take u=w=0, c=(0,0,3/5), v=(4/5,0,0). At r=1 support forces R=|p⟩⟨p|⊗I_C. No endpoint is used in a division. A wrong sign in the cross-product term can destroy idempotence.

For background, [Niu and Griffiths, §II.A](https://arxiv.org/pdf/quant-ph/9810008) give a canonical form for two-dimensional subspaces of two qubits under local basis changes. Here the logical qubit is embedded across physical A,B. Our equivalence test uses physical local changes of basis and a fixed AB reduction. We derive all formulas above directly and make no claim of literature priority.

[Scope](SCOPE.md) · [Exact program](exact.py) · [Independent numerical construction](stress.py) · [Initial failure](FIRST_RUN.txt) · [Replay](REPLAY.txt)

Python 3.12.16, SymPy 1.14.0, NumPy 2.3.5. Run `python exact.py && python stress.py` with assertions enabled. The [initial programs](https://github.com/proteinfoldingengine/WetLabEngine/commit/d2d1b2f949981587277c8cf8d2da5429d703aa7c) were frozen before execution. The first numerical run passed 240 complex subspace cases, then failed at Ξ=1 on a tiny negative value for a mathematical squared norm. The [correction](https://github.com/proteinfoldingengine/WetLabEngine/commit/375f2e8e71850d23659f1c1eb0726caaa71592c4) evaluates that squared norm with the adjoint rather than assuming exact Hermiticity in floating point. Domain, seed and tolerance stayed fixed.

Both corrected runs matched 435 bytes with SHA-256 `14c2634ac8ccf58d780f8069d4d6203d2ca497c1d1fe6549d24ac168e09314f5`. Exact checks cover 33 labeled cases including coincident endpoints, plus the limiting and invalid controls. Separate numerical checks cover 240 random complex subspaces with basis changes, simultaneous reversals and hidden completions, plus 111 disk reconstructions, absolute tolerance 10⁻⁹. The prior §5.10.5 replay also matched. Finite computations test the derivation.

**Next question.** Does a relationship already required by the original data ever force k>0, or force an equivalent pair contrast even at k=0? Identity and the unpolarized covariant-output restriction are the first controls.
