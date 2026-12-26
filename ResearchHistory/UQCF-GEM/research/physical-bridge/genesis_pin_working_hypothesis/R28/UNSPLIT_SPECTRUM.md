# A constant population can require a varying spectrum

F16/Q02-R28-UNSPLIT-SPECTRUM · [Scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/d30125e155a52f0c1190a2ac814baffd45bc91aa/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/UNSPLIT_SPECTRUM_SCOPE.md) · [Archived hypotheses, 238](https://github.com/proteinfoldingengine/WetLabEngine/blob/e9e200427afc46acfebd400b6b36bd5ffc9686ed/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/BLIND_REMAINDER.md) · [Proportional copies, 242](https://github.com/proteinfoldingengine/WetLabEngine/blob/46e0a008140988e9fc38fb70cdf5114631a6ab9c/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/PROPORTIONAL_PARTICIPATION.md) · [Exact verifier](unsplit_spectrum.py) · [Replay](UNSPLIT_SPECTRUM_REPLAY.txt)

## Question and answer

Can the existing relationships alone require a contribution that depends on the input?

**Yes for the spectrum of the whole matrix.** The eigenvalues contribute to the same constant trace. Some must differ across the archived states. The result holds even when the whole remainder has rank three, and even for the empty list of prior parts. It requires no division into separately counted effects. No preparation probabilities, measurement, time or physical update enter the statement.

**Physical participation remains open.** A constant scalar reading respects all these relations. Nothing here makes an eigenvalue an independently realized or accessible term. The proof concerns this particular archive. It is not a general claim about every set of distinct quantum states.

## Fixed data and the bound

Use the qubit-to-qutrit map Λ and states of [238]. Label by 0, 1, 2 the three states for which the respective pointer label is impossible, and by y either logical Y endpoint. Write σ for a logical input and ρ=Λ(σ). The verifier reconstructs them from the isometry and Gram matrix. Define

    M = Λ(I₂/2) = (8ρ₀ + 9ρ₁ + 5ρ₂)/22,     Δ = 2(ρᵧ − M).

This identity follows by substitution. A single endpoint suffices. Δ equals the signed difference of the two endpoint images as an algebraic identity. The second endpoint need not be supplied as a fifth preparation.

Take a positive contraction B that is blind, meaning that Tr(Bρᵢ)=m is the same on these four inputs. Define

    Cᵢ = √B ρᵢ √B,      Pᵢ = Tr(Cᵢ²) = Tr(Bρᵢ Bρᵢ),
    b² = Tr(BΔ BΔ)/2,    P̄ = (P₀ + P₁ + P₂)/3.

All these numbers can be computed by products of the existing matrices. The root notation describes the spectrum. It prescribes no transformation. Pᵢ is an unnormalized second moment. When m>0 the normalized purity is Pᵢ/m².

**Whole-matrix inequality.** For any such B, of any rank,

    P̄ − Pᵧ > b²/4 − 1/12.

Thus b² ≥ 1/3 suffices for strict separation. This is a sufficient condition only. For the full remainder R of [238], or its certified E, b ≥ κ > 0.64485. Hence

    max(P₀,P₁,P₂) − Pᵧ ≥ P̄ − Pᵧ > 98997827/4800000000 > 0.0206.

The same maximizing index works for both endpoint signs. The mean is a proof device. No ensemble with prescribed weights is needed to state the maximum inequality.

**Why the whole remainder qualifies.** In [238], R=I−S for any finite list of blind rank-one effects with sum S≤I, including S=0. Its contrast bound holds on every logical difference. For Δ the matrix √R Δ √R is traceless of rank at most two, so the square of half its trace norm is exactly b². The logical Y pair has trace distance one. This applies the inherited estimate directly to R. The argument below works without the [238] construction whenever the stated scalar condition holds.

## Proof by three-dimensional minors

Let adj denote the classical adjugate, including for singular matrices. Set A=adj(B), Aᵢ=adj(ρᵢ), and V=−adj(Δ). The identities adj(XY)=adj(Y)adj(X) and 2 Tr adj(X)=(Tr X)²−Tr(X²) in dimension three give

    Pᵢ = m² − 2 Tr(A Aᵢ),     b² = Tr(A V).

The second identity uses Tr(BΔ)=0. Both identities are polynomial, so zero eigenvalues present no singularity. In the original basis direct substitution gives

    V = w wᵀ/11,     w=(1,1,2)ᵀ,
    A₀=diag(1/8,0,0),   A₁=diag(0,1/9,0),   A₂=diag(0,0,2/25).

For either y put W=Aᵧ−(A₀+A₁+A₂)/3−V/8. The three leading principal minors of W+I₃/24 are

    49/968,    14569/25299648,    303049/204083827200.

All are positive. Also Tr W=−13499/653400 > −1/24. These rational certificates were checked after exploratory matrix searches.

For any fixed eigenbasis of B, Tr(adj(B) W) is affine separately in each of its three eigenvalues, since adj(B) has the pairwise eigenvalue products in that basis. Its value on the unit cube is an interpolation of the eight vertex values. At a vertex adj(B) is zero, a rank-one projector, or I₃. The two certificates above imply that every vertex value exceeds −1/24. This step ranges over all effects, so the cube vertices need not be blind. Therefore

    P̄ − Pᵧ = 2 Tr(A W) + b²/4 > b²/4 − 1/12.

The strict lower bound follows by substituting κ>64485/100000. It is not claimed optimal. Equal spectra would give equal second moments. Since the traces agree, some ordered eigenvalue must be larger and another smaller in the same comparison. For a rank-two effect the two support eigenvalues are (m ± √(2Pᵢ−m²))/2. No eigenbasis, projector or separate accounting rule is specified to establish the variation.

## A comparison that uses no average

For B=R or its [238] certificate E put dᵢⱼ=Tr(B(ρᵢ−ρⱼ) B(ρᵢ−ρⱼ))/2. These are half the squared Hilbert–Schmidt separations. For either sign,

    d₁₀ − dᵧ₀ ≥ κ²·11/12 − 303/968 > 0.06816,
    d₁₂ − dᵧ₂ ≥ κ²·11/15 − 918/3025 > 0.001472.

Indeed, for any Hermitian D and 0≤E≤B≤I, Tr(E D E D)≤Tr(B D B D)≤Tr(D²). The first difference is the sum of Tr((B−E) D B D) and Tr(E D (B−E) D), both nonnegative. Apply the same argument for the upper bound. On the certified rank-two E, the traceless contrast makes d the squared trace distance, so [238] gives the lower bounds using the squared logical distances 11/12 and 11/15. The upper bounds are the displayed pointer values at B=I. This proof uses the existence statement in [238] for rank three. It assigns no physical use to E. The pair ordering does not require choosing how to aggregate distances.

## Controls and limits

* For B=I all populations equal one. P₀,P₁,P₂ are 3/4, 7/9, 21/25. Either endpoint has Pᵧ=84/121. The mean gap is 31051/326700. The verifier also checks a full-rank remainder, a projector and a rank-two nonprojector.
* Blindness and rank two alone allow a reversal. Use B with rows (4,1−i,2−i), (1+i,2,i), (2+i,−i,2), divided by 6. Its population is 1/3 and b²=2/33. Here P₊=379/4356+√11/484 > 5/54=max(P₀,P₁,P₂). Complex conjugation reverses the endpoint roles. Outside the archived map, the original pure logical qubit states all have equal second moment at identity despite full logical contrast.
* Scaling B to cB for 0<c≤1 multiplies m by c and every Pᵢ by c². Normalized purities and their ordering survive, while the absolute gap can be arbitrarily small. Even the single unsplit reading m is constant. The family can therefore retain its spectral differences with no state-dependent scalar output.
* The second moment cannot equal a fixed affine reading throughout this family when b>0. For X and Y the two endpoint compressions, the mean of their second moments exceeds the second moment of their midpoint by Tr((X−Y)²)/4=b²/2. This argument concerns the full logical family, not affine interpolation on four isolated points.

The result supplies a compulsory variation within the matrices. A law requiring any of that variation to become a separate physical contribution remains to be derived. No empirical or priority claim.
