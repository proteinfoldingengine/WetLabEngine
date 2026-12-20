# Does losing a permissible combination leave a record?

F16 · proposed Q01-R27-EXCLUSION-WITNESS · GPT · 19 December 2026 MST · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematics and author replay. Independent scientific review pending.

**A failed one-parameter completion always has a mathematical certificate in the occupied span. The final geometry need not encode the earlier answer or which sign previously worked.** A certificate is a direction in which the present positivity condition fails. Existence does not imply preparation, detection, a physical record or transfer of information.

## Which possibility is lost?

Use the [previous comparison](DERIVED_CONSISTENCY.md). At each R27 realization the same signed list of seven projector coefficients gives a Hermitian operator X. A fixed formula built from the original differences gives D = 72² i[P₁−P₀,P₂−P₀]. The question is whether X+uD is positive semidefinite for some real u. The example has positive trace independent of u, so any positive result can be normalized. Ordinary nonnegative mixtures never fail this test because u=0 works. Here disappearance concerns the feasibility of a signed expression between two static descriptions. There is no assertion of an event or a destroyed physical state.

## A single direction certifies every failed coefficient

Let X be Hermitian and D nonzero traceless Hermitian on a finite occupied space. Write ⟨A⟩ᵥ = v†Av for unit v. Then

    max over real u of λ_min(X+uD) = min over ⟨D⟩ᵥ=0 of ⟨X⟩ᵥ.

In particular no completion exists exactly when some single v has ⟨D⟩ᵥ=0 and ⟨X⟩ᵥ<0. This direction rules out every u simultaneously. The proof uses an extremum only as a mathematical argument, with no optimization premise for the system.

Proof. D has both positive and negative eigenvalues. The continuous minimum eigenvalue tends to minus infinity at both ends of the real line, so it attains a maximum at u*. On the lowest eigenspace at u*, the compression of D cannot be strictly positive. If it were, a small positive increment of u would raise the minimum. Indeed after subtracting the lowest eigenvalue, the complementary block has a positive gap, the low block increases linearly and the Schur correction is quadratic. If the low block is the whole space the claim is immediate. The same reasoning with a negative increment rules out strict negativity. A unit vector in that eigenspace therefore has zero expectation of D, and its X value attains the displayed equality. Every such vector bounds the left side from above by its Rayleigh quotient. For D=0 the ordinary minimum eigenvector suffices.

This is an application of a classical quadratic-form alternative related to the [non-strict Finsler lemma](https://arxiv.org/abs/2403.10306). The R27-specific conclusions below concern which directions can supply the certificate and what the resulting geometry determines.

## When weakening forces a complex certificate

In the [coefficient frame](INCOMPATIBILITY_IDENTITY.md) write X = F X₀ F† and D = F(tB+iY)F†. X₀ and B are real symmetric, Y real skew. F is invertible and depends on t. A coefficient test vector z represents the physical ray F⁻†z. This dual coordinate must be distinguished from the original vectors Fw.

Suppose a list is feasible at t₁ and excluded at 0 < t₂ < t₁ along the same radial family. Every certificate z at t₂ has

    z†X₀z < 0,     t₂ z†Bz + z†iYz = 0.

Neither term in the second equation can vanish separately. Otherwise the same z rules out every coefficient at t₁. In fact, for every feasible earlier coefficient u₁,

    u₁(t₁−t₂) z†Bz ≥ −z†X₀z > 0.

Thus no certificate is real up to phase in the dual coordinates. Its complex conjugate has the same negative X₀ value but is no longer a certificate because the imaginary contribution reverses. This is a statement about a specified comparison. It gives no rule selecting the earlier orientation from the final realization.

## Exact R27 example

In the archived coefficient order use

    X₀ = [[1999/2000,0,1],[0,100,0],[1,0,1999/2000]].

This is the list 6P₅ + 7200P₁ − (72/2000)(P₀+P₂). The upper entries of B are (0,−3,−3) and those of Y are (−62,69,59), with zero diagonals. At t=1 the coefficient u=3/4770 gives a positive definite result. At t=1/2 choose

    z = (1, 0, (−46+i)/√2117)ᵀ.

The real and imaginary contributions to the bracket are +138/√2117 and −138/√2117. For every u the same quadratic value remains

    z†[X₀ + u(B/2+iY)]z = 1999/1000 − 92/√2117 ≈ −0.000527578.

After normalization of the physical ray and division by the expression's trace the value is approximately −1.36 × 10⁻⁶. This negative value excludes a density operator. It is not a negative probability. The certificate survives any Hermitian perturbation of X₀ of operator norm less than 0.0002637888 in these coordinates, holding D fixed.

### Stronger test on the original projector span

Let H = F†F = S+iK₀/2 as in the preceding study. At u=1/1000 the real symmetric part of H[X₀+u(B/2+iY)]H is positive definite, checked by three exact leading minors. Thus all physical rays Fw for real w give a positive quadratic value at that u. No such ray can exclude all u.

More generally every positive operator in the real linear span of the seven original projectors has form F R F† with R real symmetric positive semidefinite. Its trace pairing at this same u is strictly positive if R is nonzero, by the positive definite real restriction. Therefore **every certificate must lie outside that six-dimensional operator span**, even allowing arbitrary signed lists whose resulting test operator is positive. The complex certificate above needs no fourth Hilbert dimension. Its projector need not be physically available.

## Why no historical record follows

Compare the very same final realization t=1/2 with three permissible alternative reference geometries. These are comparisons, not postulated physical transformations.

| Reference t | Feasibility of the fixed list |
|---|---|
| +1 | Feasible with positive u only |
| −1 | Feasible with negative u only |
| 3/5 | Already infeasible |

For ±1 the two exhibited positive definite completions are complex conjugates in the coefficient frame. The same z gives bracket values 138/√2117 and −414/√2117, proving the necessity of opposite signs. At 3/5 the largest possible 02 principal determinant is −8461383/26468000000. All three comparison geometries and the common endpoint are admissible, with the same seven normalized vector dependencies. The endpoint alone cannot tell whether a loss occurred, even with the positive orientation fixed. Even given a loss, it cannot identify the former sign without further input.

This underdetermination is the limit of the static argument. It neither establishes physical erasure nor excludes records under added dynamical or conservation assumptions. The defining differences continue to exist in this example. The inference that some other system must store the old distinction does not follow.

## Reproduction

Run python exclusion_witness.py with SymPy and assertions enabled next to derived_consistency.py and its R27 dependencies. [Verifier](exclusion_witness.py) · [exact replay](EXCLUSION_WITNESS_REPLAY.txt). The new and inherited calculations reproduced. The eigenvalue identity and radial certificate argument are analytical.
