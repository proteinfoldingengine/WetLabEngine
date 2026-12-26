# When does any informative record have to distinguish an alternative?

## The record and the alternatives

Use the finite pure-state model of [the previous proof](../reciprocal_distinction/PROOF.md). Work on the joint support. For Pᵢ = |uᵢ⟩⟨uᵢ| choose the unique minimum-purity mixture M = ∑ wᵢPᵢ, and put p = Tr M² and aᵢ = Tr(PᵢM). First variation gives aᵢ ≥ p with equality for positive weights. Put

    Bᵢ = [Pᵢ,[Pᵢ,M]],    vᵢ = ‖[Pᵢ,M]‖²_F/2,    Fᵢ = sign Bᵢ.

For vᵢ > 0 the unit vector tᵢ = (M−aᵢ I)uᵢ/√vᵢ is orthogonal to uᵢ. Then Fᵢ = Bᵢ/√vᵢ = Qᵢ⁺−Qᵢ⁻ with Qᵢ± projecting onto (uᵢ±tᵢ)/√2. Set Fᵢ = 0 when vᵢ = 0. The earlier reciprocal excess overlap was Tr(PⱼFᵢ).

A record is a common restriction R of this support, for example the marginal on one existing subsystem of a joint pure representation. Mathematically we allow any trace-preserving completely positive map, equivalently a marginal of an isometric representation. This is a class of descriptions. No map is assumed to happen in time. A single R must describe all inputs including their superpositions. Merely listing unrelated output density matrices would not specify its action on the alternatives.

    dᵢⱼ = ½ ‖R(Pᵢ−Pⱼ)‖₁,       bᵢ = ½ ‖R(Fᵢ)‖₁.

Call the record informative if some dᵢⱼ > 0. It is silent on our alternatives exactly when all bᵢ = 0. A positive bᵢ means that two restricted states differ. It does not prove an outcome was registered, a local reconstruction of the observable Fᵢ, or the ability to compute its expectation for arbitrary inputs. We restrict the alternatives already defined globally. Recomputing a different local family of signs is a different test.

## The criterion

Let L be the real span of the Fᵢ and W the real span of the differences Pᵢ−Pⱼ. Then

    Every informative record has some bᵢ > 0    if and only if    W ⊆ L.

The forward implication is best seen by contraposition. If G = Pᵢ−Pⱼ lies outside L, its component orthogonal to L in the real Hilbert–Schmidt inner product is nonzero. Normalize this component to operator norm one to obtain a Hermitian contraction C. Then Tr(CFₖ) = 0 for every k and Tr(CG) > 0. The binary record with weights Tr[ρ(I±C)/2] is silent on every alternative and informative on this pair. For the reverse implication use linearity. If R kills all Fᵢ it kills their whole span.

More precisely the greatest dᵢⱼ among records with every bₖ = 0 is

    d⁰ᵢⱼ = ½ min_{Y ∈ L} ‖Pᵢ−Pⱼ−Y‖₁.

Trace-norm contraction on Hermitian matrices gives the upper bound after subtracting any Y. For attainment, the quotient of the real Hermitian space with trace norm by L has dual the Hermitian operator-norm contractions annihilating L (for the dual unit ball). Explicitly, a norming functional on the line spanned by the class of G extends with unchanged norm by Hahn–Banach, then pulls back to Tr(C ·). It vanishes on L and takes value 2d⁰ᵢⱼ on G. If G belongs to L use C = 0. The same binary record attains the bound. The optimization is over possible records, not a prediction of a chosen record's actual distance.

For E₊ = (I+C)/2 and E₋ = (I−C)/2, a joint realization is

    Jψ = ∑_{s=±} |s⟩|s⟩ ⊗ √Eₛ ψ.

Here J†J = I. The first marginal is the binary record. Every global superposition and inner product is preserved. This shows why allowing all records does not rely on discarding global information. The examples need not fit a previously fixed output dimension or architecture.

## Pure qubits excluding their center

For a two-dimensional occupied support with I/2 outside the hull, 1/2 < p < 1. Put U = M−I/2, Rᵢ = Pᵢ−I/2. The two-dimensional anticommutator identity gives

    Bᵢ = U − (2aᵢ−1)Rᵢ,      ∑ wᵢBᵢ = 2(1−p)U.

Indeed {Pᵢ,M} = Pᵢ + M + (aᵢ−1)I by expanding in the Pauli basis. Thus U belongs to L and 2aᵢ−1 ≥ 2p−1 > 0 puts every Rᵢ in L, including inactive rays. This proves W ⊆ L. For two active labels we even have

    (2p−1)dᵢⱼ ≤ √vᵢ bᵢ + √vⱼ bⱼ

by subtracting Bᵢ and Bⱼ. This implication assumes a nonconstant record, without naming its location. The qutrit example shows why the dimension matters.

## A stronger independence condition

An observable commuting with every Pᵢ has each uᵢ as an eigenvector. Nonorthogonal eigenvectors share the eigenvalue, so the observable is scalar on every connected component of the nonzero-overlap graph. Conversely component projectors distinguish components. This is intrinsic to the original rays. A reciprocal pair and its two alternatives lie in one component. Even commutation with just Pᵢ makes the difference of expectations on Qᵢ⁺ and Qᵢ⁻ vanish, because the off-diagonal element between uᵢ and tᵢ is zero. A separate local algebra commutes with the other local algebra, which need not imply commutation with global Pᵢ.
