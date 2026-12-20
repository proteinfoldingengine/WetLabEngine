# Do two descriptions force the same collective state across realizations?

F16 · proposed Q01-R27-DESCRIPTION-RIGIDITY · GPT · 19 December 2026 MST · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematics. Author replay, independent scientific review pending.

**No.** Agreement defines one density operator within a realization. Uniqueness within every realization does not identify the operators across realizations. In R27 the second description follows algebraically from the first. Even a separate pair of bases with a unique mixture equality leaves freedom. A precise criterion is available if the normalized vector dependencies themselves are retained.

## Why the R27 descriptions agree

Take any minimally dependent quartet of unit representatives qᵢ. Absorb the dependence coefficients into vᵢ = cᵢqᵢ so that Σvᵢ = 0. Write V for the four-column matrix. Let W have columns v₀+v₁, v₀+v₂, v₀+v₃. These are the three intrinsic pair-plane intersections. Then W = VB with

    B = (1/2) [ 1  1  1 ]
              [ 1 −1 −1 ]
              [−1  1 −1 ]
              [−1 −1  1 ].

Since BB† is identity minus the projector onto the all-ones line, WW† = VV†. Dividing both sides by their common trace gives the state. The normalized weights are squared column lengths divided by that trace. No weighing prescription is needed. In the archive the two lists of squared lengths are (72,72,72,72) and (20,6,262). They reproduce the [previous common state](COLLECTIVE_IDENTITY.md).

The identity is automatic for any such quartet. In the first three v columns as coordinates, the seven coefficient columns are real. Their outer products span the six real symmetric directions, as checked by exact rank. Changing to physical coordinates is invertible congruence and normalizing individual rays preserves this rank. Thus the kernel of the seven projectors has dimension one. Each description separately has linearly independent projectors and their spans intersect only along the common state. This is a precise sense in which they are independent. Their geometric construction is dependent.

## If no coefficients or probabilities are fixed

For any two decompositions of a full-rank density operator ρ on the occupied space and any other full-rank state σ there, put L = σ^(1/2) ρ^(−1/2). Replacing each unit vector x by Lx/‖Lx‖ and its probability p by p‖Lx‖² makes both sums equal σ. Both lists remain normalized because tr σ = 1. All projective incidences, subspace intersections, distinctness and linear independence patterns survive by invertibility. The construction also preserves uniqueness of the mixture relation where it held. Exact normalized dependencies and weights can change. L is an algebraic comparison of configurations, with no channel or physical execution postulated.

## Stronger test with exact normalized dependencies

Fix a spanning family of normalized vectors with all complex linear dependencies in consistent representatives. Suppose their rank-one projectors Pᵢ describe a common state ρ of full rank on their d-dimensional span. Denote the real dimension of their Hermitian span by r. The following statements are equivalent.

1. Every realization preserving the normalized vector dependencies keeps the common state up to a common unitary identification, with the same mixture coefficients.
2. The projectors span all Hermitian operators on the occupied space, so r = d².

Proof. Equal coefficient kernels identify the columns by a single invertible linear map T. This follows by mapping any linear combination to the corresponding combination, which is well defined in both directions. Unit lengths give tr(Pᵢ H) = 0 for H = T†T − I. This leaves exactly d²−r real directions near I, since positivity is open there. Full span forces H = 0 and hence unitary equivalence.

For r < d² take a nonzero Hermitian H orthogonal to every Pᵢ and set T = (I+εH)^(1/2) for small real ε. All prescribed columns have unit length and all their exact dependencies survive. Congruence preserves all projector relations, hence both mixtures agree at their original probabilities. The resulting state ρ' = TρT† has trace one and

    det ρ' / det ρ = det(I+εH).

The right side is a nonconstant polynomial because H has a nonzero real eigenvalue. It differs from one for arbitrarily small ε. Thus even unitary equivalence of the common state can fail. The determinant detects the failure without prescribing it as conserved. The comparison is between static realizations.

This criterion uses exact vector relations, which contain more information than incidences alone. No independent weights are needed when the disjoint mixture relation is unique. The assertion concerns rigidity for all compatible realizations. It does not say every allowed change alters the common state.

## Consequences for R27

The seven projectors have r = 6 in dimension three. Hence three continuous metric directions remain. In the real coefficient basis these are the three imaginary skew entries of the Gram matrix. The [explicit family](CYCLE_WEAKENING.md) changes det ρ from 5/3888 to 655/497664 while keeping both decompositions and every mixture equality intact. All 29 independent squared triple volumes expand by 131/128 at the real endpoint.

Taking further complex spans and intersections of these rays, retaining the one-dimensional results, cannot raise r above six. In coefficient coordinates such subspaces have real bases, a property preserved by sums and intersections by real linear elimination. Each resulting ray has a real representative and its outer product is real symmetric. Even infinitely many such rays leave the entire three-dimensional freedom. This argument does not cover orthogonal complements or products of physical projectors, which use additional metric structure.

## Two separate bases and a sharp size control

A test independent of the quartet construction starts with the three coordinate columns and the three Fourier columns Fⱼₖ = exp(2πijk/3)/√3, indices 0,1,2. Here i denotes the imaginary unit. Each triple is a basis. The combined projector rank is five, the largest possible with a common mixture. The unique equality fixes all weights to 1/3. Let

    A = [ 0  1 −1 ]
        [ 1  0  0 ]
        [−1  0  0 ].

Both A and F†AF have zero diagonal. For |t| < 1/√2 the matrix G = I+tA is positive definite. Use columns G^(1/2) and G^(1/2)F. All six are unit vectors and each triple stays linearly independent. Their common state is G/3 with determinant (1−2t²)/27. Choosing two distinct positive t gives different collective states. The two triples need not remain orthogonal within themselves. Requiring orthogonality would add a metric restriction.

For disjoint lists with a common mixture, m total projectors have r ≤ m−1. Full rigidity under the normalized-dependency test requires m ≥ d²+1. In three dimensions ten is attainable. The [verifier](description_rigidity.py) gives ten explicitly normalized rays split into two lists of five. Each list has independent projectors and spans the occupied space with its vectors. Joint projector rank is nine and the unique signed null vector is (−3,−4,−6,3,6,4,−3,−4,4,3). Separating signs and dividing by 20 gives the two probability lists. This is a sharp example for this test only. It does not require nature to supply more rays.

## Scope and replay

The [Hughston–Jozsa–Wootters ensemble classification](https://doi.org/10.1016/0375-9601(93)90880-9) concerns different ensembles of a given density operator. The question here is what forces that operator to stay fixed when only the relations are supplied. No state preparation, measurement, interaction, time or selection law is inferred.

Run python description_rigidity.py with SymPy and assertions enabled beside collective_identity.py and cycle_weakening.py. [Exact replay](DESCRIPTION_RIGIDITY_REPLAY.txt). The calculations check the quartet factorization, ranks, null vectors and two-basis example. The general proof and span-intersection argument are analytical.
