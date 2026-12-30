# Collective distinguishability can survive complete carrier silence

F16 / Q02-R28-SILENT-RETENTION · [Scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/17f4d9aa5b5c9a04056bda131e4b2ff6d9172aab/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/SILENT_RETENTION_SCOPE.md) · [Pointer and active plane, 225](https://github.com/proteinfoldingengine/WetLabEngine/blob/8e2d3c506f07c51b31087ceaaf23f440f6fb85dc/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/CARRIER_ASSOCIATIONS.md) · [Verifier](silent_retention.py) · [Replay](SILENT_RETENTION_REPLAY.txt)

## The distinction that excludes silence

Use trace distance T=‖ρ−σ‖₁/2. For a state on pointer P and carrier C, write J for carrier weight outside the one silent ray z in the archived three-dimensional carrier. Silence is J=0. When several carriers are specified require J=0 on each. This is the common active-plane test of [225], not the single G test and closure retests of [213]. Without a definition of silence there is no reference-free response variable.

Compare two joint densities with their full pointer marginals. The excess Δ of joint trace distance over pointer trace distance is nonnegative by partial trace. If both alternatives are silent, positivity puts each on the pointer space tensored with the same ray z (or its tensor power). Therefore Δ=0. This implication uses only the states. Any strictly positive Δ excludes simultaneous silence. It does not say both must participate. Conversely Δ=0 does not force silence, since the pointer can also be tensored with a fixed active ray. If there are two silent directions, perfectly distinct silent carrier states with identical pointers defeat the implication. The surviving distinction that matters here is information beyond the pointer in this metric.

The old information alone supplies no positive Δ. At every pointer density D there is the static extension D⊗[z], with [z]=|z⟩⟨z|. This statement needs no rule linking two times. Across the logical family it even defines one common quantum channel. It retains all archived pointer coherences but relinquishes exact joint recovery. If full joint data are supplied instead, the extension need not match them.

## Exact minimum retention under complete silence

Keep the archived logical qubit and pointer Λ(A)=(UAU†)∘G from [225]. All entries of G are nonzero, so the pointer determines A by division and compression. Linear injectivity is weaker than physical recovery. More precisely every distinct logical pair obeys

    √(6/11) ≤ T(Λρ,Λσ)/T(ρ,σ) < 1.

Normalize the difference to B=(ρ−σ)/T(ρ,σ)=Xσₓ+Yσᵧ+Zσ_z with X²+Y²+Z²=1. In verifier coordinates U=(v,n×v), v=(√2,−√3,0)/√5, n=(√3,√2,√6)/√11. Write D=Λ(B). The quadratic form q=Tr(D²)/2 is

    18X²/25 + 6Y²/11 + 2022Z²/3025 − 118√11 XZ/3025.

Its eigenvalues are 6/11 and (84±√71)/121. For traceless Hermitian D, positive and negative eigenvalue masses both equal ‖D‖₁/2. The sum of squares of each sign is at most its squared mass. Hence ‖D‖₁/2 ≥ √q. Equality in the lower bound occurs along the Y axis with spectrum 0, ±√(6/11). For the upper bound write B as the difference of its two orthogonal eigenprojectors. The two pointer images have overlap Tr(Λ([+])Λ([−]))=(204/121−2q)/4 ≥ (18−√71)/242 > 0. They cannot be perfectly distinguished. This proves strict contraction in every direction. The minimum applies to unassisted logical pairs, with no claim about arbitrary reference extensions. Compare [Hiai and Ruskai](https://arxiv.org/abs/1508.03551) on contraction coefficients. We minimize the ratio here.

## A purely collective contrast and a continuous control

As a diagnostic, take m≥2 copies and the two uniform parity mixtures of the Y eigenstates, as in the parity method of §5.10. The difference of the inputs is σᵧ^⊗m / 2^(m−1). It has trace distance one, and tracing out any complete site kills it. Under the product of the silent extensions the output distance is exactly (√(6/11))^m by multiplicativity of the trace norm. All proper subsets still agree. For m=2 the surviving distinction is 6/11, wholly in pointer correlations. Copies, parity and product realization are diagnostic choices, not inferred resources.

On the same three carrier coordinates, take the reversible Pauli construction of [225] with its rank-two mixed state and controlled unitaries located on the active plane span(x,u). Denote it by A. Its pointer is Λ, and J=1. Mix this realization with S(ρ)=Λ(ρ)⊗[z] using a fixed coefficient t in [0,1]. Orthogonal carrier supports give, exactly,

    J=t,     T_joint=(1−t) T_pointer + t T_logical.

Thus strict advantage for every distinct logical pair can coexist with arbitrarily small positive J. For the product parity example the distance is (t+(1−t)√(6/11))^m. This family compares static possibilities. It selects no t, imposes no transformation and describes no initiation. The exact script checks the quadratic form, spectral endpoint, overlap bound, pointer and support identities on four units, and parity eigenvalue products for m=2,3,4.

In particular one can retain a nonzero collective contrast while losing its entire advantage over the pointer. The example does not preserve the original joint relationships or the different retests in [213]. No universal loss threshold, physical occurrence or novelty claim follows.
