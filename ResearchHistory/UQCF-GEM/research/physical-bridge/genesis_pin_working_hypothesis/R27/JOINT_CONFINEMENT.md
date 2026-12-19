# Can all seven divisions of the retained encoding be confined?

F16 · proposed Q01-R27-JOINT-CONFINEMENT · 19 December 2026 MST · [coordination](https://github.com/proteinfoldingengine/WetLabEngine/pull/284) · conditional mathematics · author replay passed · independent scientific review pending

**Five divisions give zero exterior contribution. Two give linearly independent nonzero contributions for every archived arm.** The result holds on the same complete pure tensor, with all records present. It rules out simultaneous vanishing of the marginal diagnostics. It does not require any marginal to act as a physical operation. The two failing tests each fail individually, so this is not a conflict between two separately achievable requirements at fixed encoding.

## Fixed data and question

Take the pre-test four-factor example from [retained span](RETAINED_SPAN.md). R is the Bell spectator, A the old token, B the fresh token and C the fresh pointer, of dimensions 3,9,9,3. The tensor is

    ψ(w) = (I_RA ⊗ W) (I_R ⊗ Σᵢ wᵢ Jᵢ) Ω.

Here Ω is the normalized Bell vector, Jᵢ are the three sector stacks, W is the original fixed writer, and w is a normalized coefficient vector. This is a static contraction of inherited data. The writer wiring and tensor factors are supplied. No old range split, flags, new preparation, change, discard or clock is needed. No assertion is made that all w can be prepared.

Keep the same exterior projector Q on BC as before, tensored with identity on RA. For each nonempty proper subset S define

    x_S = Q (ρ_S ⊗ I_complement) ψ,     ρ_S = Tr_complement |ψ⟩⟨ψ|.

This computes a property of the full tensor. The partial trace is an index contraction. The vector being tested always has all four factors. No subsystem is assigned operational access. This extends the previous diagnostic to every bipartition of the four specified factors. It is a stronger mathematical question than confinement for the pointer split alone.

By the Schmidt decomposition the two lifted marginals of a pure vector agree on that vector. Thus x_S = x_complement. There are seven cuts. R, A and RA act away from BC and commute with Q. C is maximally mixed. B has a scalar marginal within each token sector, since its logical input is maximally mixed and the writer slots are orthogonal. Those sector projectors preserve the occupied range. These five cuts give zero, including the [previously tested](RETAINED_SPAN.md) RAB versus C cut.

## Two remaining vectors on the same occupied input

Let x = x_RB = x_AC and y = x_RC = x_AB. For each of the four original columns w, the Gram matrix of x,y is

    G = (2401/3538944) [[1, 1/3], [1/3, 1]].

Its smaller eigenvalue is 2401/5308416. Consequently, for any complex coefficients a,b,

    ‖a x + b y‖² ≥ (2401/5308416)(|a|² + |b|²).

No nontrivial combination of these two vectors cancels. This inequality supplies no weights or instruction to combine them. Counting both sides of a cut as separate would duplicate vectors and invalidate the bound. The four original columns differ by phases on A and have identical sector weights, so they have the same Gram matrix.

## Full classification for variable old weights

Set (d,e,f) = (|w₀|²,|w₁|²,|w₂|²), u = d − f/5 and v = e − 3f/5. The old spectator and pointer marginal is d p + e q/3 + f r/5 using the [Bell and two traceless projectors](OCCUPIED_LINK.md). Subtracting f I/5 leaves Y = u p + v q/3. The identity term gives no exterior vector for either cut. On RB use (id ⊗ T)(Y) with T the token channel. On RC use (7/8)Y since the remaining pointer channel term is scalar. Both leave A untouched, so the three old sectors add orthogonally in the Gram calculation.

The diagonal entries are equal, say g, and the off-diagonal entry h is real. Direct multiplication on each old stack gives these eigenvalues, verified symbolically in the replay.

    g+h = 49 e (5u²)/27648 + 49 f (11u² − 6uv + 4v²)/46080
    g−h = 49 e (3u² − 2uv + 2v²)/27648 + 49 f (5u²)/46080

Both mixed quadratic forms are positive definite. These formulas classify the complete normalized simplex.

| Old weights (d,e,f) | Rank | Result |
|---|---:|---|
| (1,0,0) or (1/9,1/3,5/9) | 0 | All seven exterior vectors vanish |
| (0,1,0) | 1 | x = −y ≠ 0 |
| (1/6,0,5/6) | 1 | x = y ≠ 0 |
| All other weights | 2 | x and y are independent |

In particular, simply requiring all sectors to be populated does not force failure. For the shared old strength family (1−k/9,k/24,5k/72) with 0 < k ≤ 6, one has e,f > 0 and u = 1−k/8 > 0. The two directions are compulsory throughout this interval with W fixed. No universal positive lower bound survives the limit k → 0. This extension varies only the old writer.

## Is the original distinction visible in these contractions?

Equal norms do not distinguish alternatives. Use the two original A and B columns, denoted ψ₊ and ψ₋ to avoid confusion with token names. Keep ψ₊ fixed and evaluate Q[(ρ_S⁺−ρ_S⁻) ⊗ I]ψ₊. Its squared norm is zero for RB and RC, and 43855/23887872 for AB and AC. The phase sign lies on the old token. There is no contradiction with complement equality, which used each marginal on its own vector. This is a comparison of tensors, with no assumption that an alternative marginal can act on a physically supplied input.

## Boundary

The full state still satisfies Qψ = 0 exactly. Nonvanishing of Qρ_Sψ does not put population outside the code or force a response. The marginal acting by multiplication is a diagnostic, not a derived evolution law. This refines the earlier single-cut result without contradicting it. The next open issue is whether the same conclusion is invariant under allowed changes of the tensor factorization or depends on identifying these particular four physical factors.

Run [joint_confinement.py](joint_confinement.py) with Python and SymPy in this directory alongside the preceding verifiers. The [exact output](JOINT_CONFINEMENT_REPLAY.txt) checks the symbolic sector identities and independently flattens all 729 amplitudes for both sides of every cut on the first archived arm, then checks the sign contrast. The common Gram result for other phases follows from orthogonality of the old sectors.
