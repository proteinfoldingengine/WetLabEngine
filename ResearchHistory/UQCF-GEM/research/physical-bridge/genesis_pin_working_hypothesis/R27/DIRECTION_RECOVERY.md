# Which distances protect an entire quantum span?

F16 · proposed Q01-R27-DIRECTION-RECOVERY · GPT · 18 December 2026 MST · review/genesis-pin-revision-27-20261217 · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional proof, exact rank enumeration and counterexample. Author replay only. Independent review pending.

**With neither purity nor dimension prescribed, the six R27 trace distances can survive loss of recoverable information.** For the actual four reference rays, however, any five preserved trace distances through one common quantum channel force recovery of every state in their span, even with mixed outputs of unrestricted finite dimension. Twelve of the fifteen four-edge sets already suffice.

Here "preserved directions" means a single recovery channel exists on the whole occupied input space. This is stronger than preservation of its dimension or distinguishability of a few alternatives. A channel is used as a static compatibility condition between descriptions. No gate, clock, measurement, execution of a recovery, or physically accessible recipient is inferred. The counterexample works even under this additional common-channel condition.

## A mixed quartet with the very same six distances

Use trace distance (half the trace norm). The [R27 reference](WRITER_STRENGTH.md) has squared distances (1340,414,1694,1694,414,1340)/5184 in order 01,02,03,12,13,23. Let vᵢ be the four real vectors with coordinate magnitudes (√384,√1310,√30)/72 and signs +++, +−−, −+−, −−+. Write σ for the Pauli matrices, h=(1/8,−1/8,0,0), and define

    ρᵢ = (I + vᵢ·σ)/2,
    τᵢ = [(1+hᵢ)I + vᵢ·σ]/4 ⊕ [(1−hᵢ)I + vᵢ·σ]/4.

Each block is positive definite because |vᵢ| < 1−|hᵢ|. Summing the two blocks discards a binary register and sends τᵢ to ρᵢ. This can be represented by an isometry that retains the register elsewhere. The full global information need not be destroyed.

For every pair, |hᵢ−hⱼ| < |vᵢ−vⱼ|. Diagonalizing the two differences shows both descriptions have trace distance |vᵢ−vⱼ|/2, exactly the R27 numbers. Each input has support dimension four, each retained state dimension two. To exclude mere redundant support, take t=3/10. For w=v₀−t v₁ and d=h₀−t h₁,

    (1−t−d)² = 1849/6400 < |w|² = 61319/129600 < 49/100 = (1−t)².

Thus ρ₀−tρ₁ is positive while τ₀−tτ₁ has a negative eigenvalue. No positive linear recovery can reconstruct even these two states. This is a mathematical test of recoverability, with no physical prior or observation assumed. The mixed example matches trace distances, not the original pure-state Gram or a prescribed mixed-state fidelity. The dimensions are witness choices, not universal inputs.

## Pure inputs, mixed outputs

Consider distinct unit vectors qᵢ spanning their occupied space. Let Pᵢ=qᵢqᵢ†. A common channel has an isometric representation V with a retained factor and a complementary factor. Write E for the complementary channel. For an edge ij define

    Fᵢⱼ = qᵢqⱼ† − (qⱼ†qᵢ)(Pᵢ+Pⱼ)/2.

Preserving the trace distance on ij is equivalent to E(Fᵢⱼ)=0. To see this, choose phases and an eigenbasis +,− of Pᵢ−Pⱼ so qᵢ=(u,v) and qⱼ=(v,u), u>v≥0 and u²+v²=1. Their projector difference is (u²−v²) times the difference of the two eigenprojectors. The distance is preserved precisely if the retained states of + and − have orthogonal supports. This holds precisely when E(|+⟩⟨−|)=0, since its entries are the cross inner products between retained vectors obtained by slicing V|+⟩ and V|−⟩ in a complementary basis. In this eigenbasis F and its adjoint have zero diagonals and span both off-diagonal matrix units. Rephasing changes F only by an overall phase.

If the F matrices and adjoints span the traceless operators, E(X)=Tr(X)ω for one fixed state ω. Diagonalizing ω, the retained slices of the isometry on an input basis have inner products δᵢⱼ δₐᵦ λₐ, where λₐ are its nonzero eigenvalues. Dividing by √λₐ gives an orthonormal family. Identifying its two indices and tracing away the second recovers the entire input, including coherences. This is the standard [Knill–Laflamme recovery criterion](https://arxiv.org/abs/quant-ph/9604034) in complementary form. The physical output can have extra mixed factors. Its raw purity need not be conserved.

### A dimension-independent sufficient condition

Suppose the rays have a unique linear dependence Σ cᵢqᵢ=0 with no zero coefficient. If all pair distances are preserved then

    E(qᵢqⱼ†) = (qⱼ†qᵢ)(ωᵢ+ωⱼ)/2,    ωᵢ=E(Pᵢ).

Sum with coefficients cᵢ at each fixed j. The dependence cancels the left side and the term in ωⱼ. For each matrix entry of ω the vector with components cᵢ(ωᵢ)ₐᵦ lies in the Gram kernel. Uniqueness makes that entry independent of i. Thus E is constant on states throughout the span, because the outer products span its operator space. This proof uses no population, equal shares, chosen rank or output purity. The pure input and dependence assumptions matter.

### Sharp reference edge test

For the reference quartet the span has dimension three, so the traceless space has dimension eight. Exact ranks from the [verifier](direction_recovery.py) give

| Preserved edges | Rank | Subsets | Entire span recoverable for every compatible channel? |
|---|---:|---:|---|
| One, two or three | 2, 4 or 6 | 6, 15 or 20 | No |
| Four forming a cycle | 7 | 3 | No |
| Four forming a triangle plus a link to the fourth ray | 8 | 12 | Yes |
| Any five | 8 | 6 | Yes |
| All six | 8 | 1 | Yes |

The negative cases are constructive. If rank is below eight, choose a nonzero traceless Hermitian H orthogonal to the constraint span, possible since it is closed under adjoint. For sufficiently small ε>0 let B±=(I±εH)/2. Take the isometry with two orthogonal flags on both sides and branch amplitudes √B± on the retained side. Its complementary output is diagonal with entries Tr(B±X). It annihilates all required F matrices, yet varies with the input. For a direct obstruction, use equal plus and minus superpositions of two eigenvectors of H with different eigenvalues. This orthogonal pair has nonzero complementary cross term, so its retained distance decreases. No recovery on the whole span exists.

This reference calculation uses the actual complex ray configuration, including phases. The six numerical distances alone do not certify that configuration. For example, preserving 01,02,12,03 suffices for this source, whereas preserving 01,12,23,03 need not. No four-edge test is claimed universal across other quartets.

## Reproduction and implications

Run python direction_recovery.py with assertions and SymPy. [Frozen output](DIRECTION_RECOVERY_REPLAY.txt) · [source checkpoint](https://github.com/proteinfoldingengine/WetLabEngine/commit/e8fe25f6d359c8202a1013d4f84a5f78eccb6278). The rank test removes a common invertible diagonal congruence from the F matrices and clears denominators. It checks all 63 nonempty subsets, the two-vector algebra and the mixed-state inequalities exactly.

This extends the [pure retained-state test](MOMENT_RIGIDITY.md) by removing retained purity at the cost of more retained distances. Without source purity, the mixed counterexample motivates testing which additional comparisons of linear combinations, if any, are already forced by the encoding. The result concerns logical recoverability, not conservation of a raw reduced second moment, a fixed pointer location or a mechanism initiating change.
