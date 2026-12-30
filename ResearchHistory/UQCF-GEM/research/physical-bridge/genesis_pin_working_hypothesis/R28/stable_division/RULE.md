# What survives without an exact symmetry?

## 1. Fit the existing mixture to one side

Input is a finite unordered set of distinct pure states Pᵢ on its four-dimensional complex occupied support. Use the definition of a complete unordered pair from [the preceding study](../intrinsic_division/PROOF.md). Each side is a full qubit matrix algebra, the two commute and jointly generate all operators. No basis, particular factor, division, operation or receiver is part of the input.

Let M be the unique minimum-purity point in the convex hull. Order its eigenvalues λ₁ ≥ λ₂ ≥ λ₃ ≥ λ₄. Ask which complete divisions let a Hermitian operator on one side approximate M most closely in Hilbert–Schmidt norm. This variational question is a choice, motivated by the exact localization of M in §4.19.14.

Every one-sided Hermitian has the form xE + y(I−E) with x ≥ y and E a rank-two projector. Conversely every rank-two projector can be a one-sided projector, by identifying its range and kernel unitarily. For fixed x > y, minimizing the squared error maximizes Tr(ME). In an eigenbasis of M this is a weighted sum with weights in [0,1] totaling two. If g = λ₂−λ₃ > 0, equality requires precisely the top two-dimensional spectral subspace F (we use F also for its projector). Least squares then gives

    M_fit = ((λ₁+λ₂)/2) F + ((λ₃+λ₄)/2) G,   G = I−F,
    squared error = ((λ₁−λ₂)² + (λ₃−λ₄)²)/2.

The two fitted eigenvalues differ, improving on the scalar fit. Thus **all** closest divisions are exactly those with F on one side C. The other side is its commutant. F and G are orthogonal subspaces, not yet two tensor factors. Their roles here come from the spectrum. The top and bottom groups have size two because each qubit eigenvalue is repeated twice. If the middle gap vanishes this stage does not uniquely fix F.

## 2. The same distinction survives every closest completion

For a normalized representative u of Pᵢ, put a = ⟨u|M|u⟩, s = ‖(M−aI)u‖, p = Tr(FPᵢ), z = p(1−p). If s > 0 put t = (M−aI)u/s. As in §4.19.10, Xᵢ is the projector difference of (u ± t)/√2, namely |u⟩⟨t| + |t⟩⟨u|. Use zero when s = 0. Write D_C(Xᵢ) for half the trace norm after tracing out C's partner.

If 0 < p < 1 let h and l be the expectations of M in the normalized projections onto F and G, with variances v_F and v_G. Then h−l ≥ g and

    s² = z(h−l)² + p v_F + (1−p) v_G > 0,
    D_C(Xᵢ) ≥ ½ Tr((2F−I) Xᵢ) = 2z(h−l)/s ≥ 2zg/s.

The first inequality uses the same norm-one operator 2F−I on every admissible C. The equality follows from ⟨u|F(M−aI)|u⟩ = p(h−a). This is a mathematical test of distance and requires no implemented measurement.

If p is zero or one the two comparison vectors, when defined, stay within one spectral subspace since M preserves it. Every vector in that subspace has the same pure state on C. Thus D_C is zero and the other side has distance one when s > 0. This proves an exact crossing criterion for the original comparison. In particular **the common distinction among all crossing members needs no second-stage matching rule**.

## 3. Complete the division with one explicit correlation criterion

Any closest division is described by a unitary L from FH to GH modulo phase. Its C is the complex span of F, G, L and L† (extend L by zero), and the other factor consists of matched blocks A ⊕ L A L†. Indeed the off-diagonal matrix unit in C is just such an identification, unique up to phase for fixed F and C. Within F and G take the real spaces of traceless Hermitian matrices, with the trace inner product. They are three-dimensional. In oriented Pauli frames normalized by √2, conjugation by L induces a rotation O from the first space to the second. Conversely every rotation is implemented by a projective unitary, by the qubit axis-angle formula. Changes of frames from unitary bases have positive determinant.

Use the unnormalized traceless blocks and the real map K from the first space to the second,

    Aᵢ = F Pᵢ F − pᵢ F/2,       Bᵢ = G Pᵢ G − (1−pᵢ) G/2,
    K(Y) = (1/n) ∑ Bᵢ Tr(Aᵢ Y).

Choose the division maximizing |Tr(Oᵀ K)|. This is the magnitude of the mean overlap of matched traceless blocks. It treats alignment and anti-alignment equally and gives each original state one vote. If K is invertible the unique maximizer is

    O* = sign(det K) K (Kᵀ K)^(−1/2).

To see this, take singular bases. The absolute trace is at most the sum of the singular values. At full rank equality requires all three diagonal entries of the intervening orthogonal matrix to equal the same sign. Exactly one sign produces a proper rotation in three dimensions. Repeated positive singular values cause no ambiguity. At rank two there are two optima, one for each common sign on the supported directions, and at rank one or zero there is a continuum. In particular this criterion returns a unique division exactly on its strict-gap, full-rank domain. The full procedure is invariant under input permutations and covariant under every unitary change of representation. It does not ask for a tolerance.

In fact, writing σ for the least singular value and ‖K‖_* for their sum,

    ‖K‖_* − |Tr(Oᵀ K)| ≥ (σ/4) ‖O−O*‖²_F.

In a singular frame put D = O*ᵀ O and W = (KᵀK)^(1/2). The deficit is the smaller of Tr(W(I ± D)), each bounded below by σ‖I ± D‖²_F/2 using the symmetric part. For a proper three-dimensional rotation, ‖I−D‖²_F ≤ 8 and ‖I+D‖²_F = 12−‖I−D‖²_F. This gives the stated coefficient, attained for isotropic K and a half-turn.

The two stages are stated premises. The first selects the closest one-sided representation of an existing matrix. The second selects a specific identification among the closest. [Why continuity alone cannot do that](CONTROLS.md).
