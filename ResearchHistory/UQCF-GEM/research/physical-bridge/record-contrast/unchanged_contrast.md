# Unchanged incompatibility and the cost of an external record

F16 / Q02–Q03 · 19 December 2026 · Analytical result and exact checks · Independent review pending

## Static answer

The nonzero contrast of [PR 407](https://github.com/proteinfoldingengine/WetLabEngine/pull/407) is a property of a single configuration. For Hermitian density matrices A and B with [A,B] = AB−BA,

    Tr((A−B)[[A,B],A]) = ‖[A,B]‖²_HS.

Cyclicity of trace proves the equality. It is strictly positive whenever the pair fails to commute. Neither side compares different configurations. The same three qutrit states simultaneously satisfy all three strict inequalities. Nothing in those equations forbids retaining the same family. Without a notion of change, “remain” can only ask about consistency of identical descriptions. Actual persistence through time would be a separate dynamical claim.

An external record is a stronger condition. We next ask what a common quantum channel could leave elsewhere while preserving the input relations. This adds a standard physical framework to test a conditional claim. No channel is selected by the static equations.

## Complete classification for this family

Use the three rank-two states in PR 407. With v=(1,t,0)ᵀ, u=(1,0,c)ᵀ they are

    ρ(t,c) = [u uᵀ/c + (6−c−1/c) v vᵀ/(1+t²)]/6,

at (t,c) = (1,1), (2,2), (−1,3). Set P = diag(1,1,0), Q = I−P. The two sectors follow from the difference algebra in PR 405. The states share the off-block entry ρ₁₃ = 1/6 in matrix coordinates. Their Q weights are qᵢ = 1/6, 1/3, 1/2 respectively.

Suppose a single completely positive trace-preserving channel on the qutrit fixes every Dᵢⱼ = ρᵢ−ρⱼ as an operator. For i<j each Dᵢⱼ is invertible with a negative Q entry and a two-dimensional P block of negative determinant. It has one positive eigenline in P. The P blocks for pairs 12 and 13 do not commute, so their positive eigenlines are distinct and nonorthogonal.

A channel fixing a Hermitian D fixes its positive and negative parts. In fact, testing their output difference against the positive spectral projector saturates the positive part's full trace. The two outputs must lie on opposite sides of the spectral split and thus coincide with the original parts. Each Kraus operator therefore preserves both ranges separately, since a positive sum cannot cancel leakage. For our invertible differences it commutes with each positive-line projector. Commuting with two distinct nonorthogonal line projectors spanning P forces scalar action on P and no coupling to Q.

Thus every Kraus operator is αₖP + βₖQ, with α and β unit vectors by trace preservation. Every channel in question has the form

    Φ_z(X) = PXP + QXQ + z PXQ + conjugate(z) QXP,
    z = ⟨β|α⟩,  |z| ≤ 1.

Conversely every such z is realized by two unit vectors, and fixes every difference. No assumed dephasing law enters the classification. If the individual states are unchanged, their nonzero common off-block element forces z = 1. The channel then equals the identity on the entire qutrit operator space.

## What a record costs

For the full complementary system of a Stinespring isometry, the state at label i is

    ηᵢ = (1−qᵢ)|α⟩⟨α| + qᵢ|β⟩⟨β|.

Define d = √(1−|z|²), the trace distance between the two pure sector records. For label pairs, half the trace norm of ηᵢ−ηⱼ equals |qᵢ−qⱼ|d. This distinguishes a sector record from a perfect label record. A smaller receiver may reveal less. The statement assumes a common channel without an independent copy of the label. Every side output of such an extension is obtainable by discarding part of an isometric dilation.

Let gᵢⱼ = ‖[ρᵢ,ρⱼ]‖²_HS and let g'ᵢⱼ denote the same nested contrast computed from the output states. The channel preserves products on either side by block-diagonal matrices. Since [ρᵢ,ρⱼ] = [Dᵢⱼ,ρⱼ], the new commutator equals Φ_z applied to the old one. Diagonal and off-block parts are orthogonal, giving

    gᵢⱼ − g'ᵢⱼ = hᵢⱼ d²,

where hᵢⱼ is the squared norm of the original off-block part of the commutator.

| Pair | Original g | h | Label record distance |
|---|---:|---:|---:|
| 1,2 | 367/8100 | 41/3240 | d/6 |
| 1,3 | 59/1458 | 25/729 | d/3 |
| 2,3 | 79/4860 | 349/29160 | d/6 |

The total loss is (859/14580)d². The coefficient is exactly the earlier PR 406–407 gap. The relative fraction of that gap lost is the square of the sector record distance. Even a complete sector record leaves positive diagonal-block contrast. Every h is positive, so preserving even one original scalar contrast exactly forces d = 0 under the difference hypothesis. A nontrivial phase can then change individual matrices by a common unitary while preserving the contrasts and patterns. Thus identical scalar relations and identical state matrices are distinct requirements.

For this family det Φ_z(ρᵢ) = d² det Φ_0(ρᵢ), with the latter determinants 1/108, 7/540, 1/162. Every d>0 makes all outputs full rank. Only all-three participation survives. At d=0 unitary conjugation retains the three pair-only patterns and the all-three pattern. This discontinuity concerns exact zeros. Record distance and contrast loss can both be arbitrarily small.

## Interpretation and checks

This gives a family-specific instance of the nondisturbance constraints of [Koashi and Imoto](https://doi.org/10.1103/PhysRevA.66.022318) and a two-sector overlap relation related to [Englert's distinguishability–visibility inequality](https://doi.org/10.1103/PhysRevLett.77.2154). Neither reference is claimed to give the qutrit coefficients. General incompatible families may have additional classical sectors that can be read without disturbance. No claim of literature priority is made.

Run python unchanged_contrast.py with Python 3 and SymPy, assertions enabled. The symbolic checks include arbitrary complex z, the sector distance, the three determinants and the cases z = 1, i, 0. The proof classifies the channels. No requirement of physical onset, receiver, transformation or time follows from the static result.
