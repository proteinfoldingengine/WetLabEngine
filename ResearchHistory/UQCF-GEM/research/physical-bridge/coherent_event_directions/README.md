# Which recorded directions can generate the next exchange?

December 13, 2026. Unnumbered author study following revision 18 and PR #358. The next operation can in principle be synthesized with reversible controls on two specified faces and three carrier directions. The target and a single event direction leave a subspace invariant and preclude the exchange. Access to those controls, their order and the choice to apply them require additional premises. Native bridge NOT_DERIVED. [Revision 18](https://github.com/proteinfoldingengine/WetLabEngine/pull/357) · [Joint response and its quiet-state classification](https://github.com/proteinfoldingengine/WetLabEngine/pull/358)

## Objects and source

Use the selected pointer and post-weak carrier of #358, a 9 by 3 joint space. The carrier target has fixed normal x. Write Y=x-perp and choose orthonormal u,v in Y. In the pointer operator representation set

    a = vec(|u><x|) ⊗ v,    f = vec(|v><x|) ⊗ u,
    g = (a−f)/√2,            G = |g><g|,     R = I−2G.

Changing the basis of Y leaves G invariant. Under the exact quiet contract in #358, every joint unitary preserving the carrier on all nonopenings has form (F⊗I)[I+(λ−1)G] with |λ|=1 and F a pointer unitary. The response in this study uses one fixed target and this whole-interface contract. A circuit for a single known state, approximate quietness, postselection or an arbitrary ray-dependent response is a different problem.

Let A = |s><s| ⊗ I be the scalar pointer face and B = VV† the writer-range face. V stacks the scalar Kraus operator ℓI and the eight traceless Hermitian Kraus matrices √κ F_j. Both coefficients are strictly positive at the nonsharp strengths considered. In particular V†(vec(M) ⊗ y) = √κ M y for traceless M, in the declared basis. The unmeasured writer satisfies RV=V. The earlier coherent two-path construction showed algebra membership given all carrier matrix units. Its original port helper takes two supplied amplitudes and a phase. We use that result as the sufficiency direction and test which carrier operations can supply its operands. [Two-path derivation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7674121419) · [Original helper and caller](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/verify_process_phase.py)

## 1. Exact algebra criterion in dimension three

Let C be any unital complex *-algebra on the carrier containing |x><x|. Then G belongs to alg(A,B,I⊗C) if and only if C acts irreducibly on the carrier. If C is reducible, even a joint unitary in the algebra followed by discarding the pointer cannot realize a nonidentity phase response of #358, including up to the pointer freedom F.

**Necessity.** A proper reducing subspace of a qutrit *-algebra gives an invariant line w by taking its orthogonal complement if necessary. Since |x><x| belongs to C, w is either the x line or orthogonal to x.

- For w perpendicular to x choose u=w. The joint vector f = vec(|v><x|) ⊗ w is annihilated by A and B. Every carrier operation in C acts by a scalar on w. The entire generated algebra preserves the f line. On f the required phase operation has an a component of modulus |1−λ|/2. The carrier of that component is orthogonal to w even after an arbitrary pointer unitary.
- For w=x the subspace Hom(x,Y) ⊗ Y is annihilated by A and B, since M y=0 for M=|z><x| and y in Y. The whole generated algebra acts there as pointer identity tensored with a single carrier matrix. Every vec(|y><x|) ⊗ y, y in Y, is perpendicular to g. A quiet-preserving unitary therefore preserves the pure carrier y for all y, forcing the carrier matrix on Y to be scalar by linearity. In particular the carrier on f cannot acquire its required a component.

**Sufficiency.** Finite-dimensional complex irreducibility gives C=M₃. With carrier matrix units e_ij defined from the above basis take two paths X=(I⊗e_vx)BA(I⊗e_ux) and Z=(I⊗e_ux)BA(I⊗e_vx). They equal ℓ√κ times |a><s,x| and |f><s,x|. Thus the difference port times its adjoint is ℓ²κG under the stock 1/√2 normalization. This proves the claimed membership. No dimension count is used for necessity.

## 2. What a prior event contributes

Grant coherent access to the target projector X=|x><x| and the current occurrence projector Q=|q><q|. Even a generic q leaves a common orthogonal line. The obstruction in section 1 survives granting both projectors and both joint faces.

In the #355 sequence the preceding selected sharp event has a coordinate normal v perpendicular to x. Grant also its projector, kept as a reusable control. The remaining diagonal projector |u><u| equals I−X−|v><v|. If all three coordinates of q are nonzero, the products P_i Q P_j give every matrix unit up to a nonzero scalar. If any coordinate is zero its line is invariant. This gives a necessary and sufficient test at this interface. The two-coordinate diagnostic q=(x+v)/√2 opens the target rank but retains precisely this invariant line. Almost every ray under the prescribed continuous weak law has all three coordinates nonzero.

The sharp routine receives an outcome and returns its probability and normalized state. The weak routine receives Q and returns the density and changed state. Its sequential wrapper iterates a supplied list. Neither return supplies a reusable coherent Q gate, stores both previous directions on the receiver, or prescribes a pulse word. Reading x as a second distinct sharp coordinate loss on the same carrier also changes the premise. The two distinct successes reduce the actual carrier to rank one and a subsequent nonsharp invertible weak step preserves rank one. Both possible second labels were replayed. [Sharp and weak interface](https://github.com/proteinfoldingengine/WetLabEngine/tree/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization) · [Prior history-law control](https://github.com/proteinfoldingengine/WetLabEngine/pull/349)

There is also a limit to interpreting φ(q) as a reusable gate. In any deterministic exact processor of arbitrary independent data, a dilation implementing a unitary U_q must act as |φ(q)>|ψ> ↦ |e_q>U_q|ψ> for all ψ, with e_q independent of ψ by linearity and purity. Inner products for two programs give <φ(q)|φ(p)> I = <e_q|e_p> U_q†U_p. Nearby tokens are nonorthogonal and the two nontrivial ray phase gates are nonproportional. Thus one such program cannot supply a universal deterministic exact phase-query interface. The argument also holds for any fixed finite program-copy count. A restricted direct operation on a correlated pair or an explicitly heralded processor has different premises.

## 3. Coherent phase controls give exact reachability under a chosen schedule

Suppose signed, continuously selectable phase pulses exp(iθP) are physically available on A, B and on the carrier projectors X, |v><v| and Q. Treat their settings, the target and the availability of repeated calls as supplied. On the three-coordinate open set the real dynamical Lie algebra is u(27).

1. Complexify. For H=X+3|v><v| the carrier energy differences 1,2,3 and their negatives are distinct. Spectral interpolation in ad_H acting on Q isolates each off-diagonal element P_iQP_j, all nonzero. Brackets give the diagonal differences. Thus all traceless carrier matrices are available in the complexified Lie algebra.
2. ad_A separates (I−A)BA from its adjoint and from diagonal blocks of B. This off-diagonal block equals ℓ√κ Σ |j><s|⊗F_j over the eight traceless basis matrices. Repeated carrier brackets act on their second factors by the adjoint representation of sl₃. This representation is irreducible because an invariant subspace is an ideal and sl₃ is simple. The unital associative algebra of the adjoint actions therefore spans End(sl₃). Linear combinations of iterated brackets isolate |j><s|⊗T for each j and each traceless T. The reverse blocks follow by adjoint closure.
3. For j and k different and nonscalar, brackets of opposite paths give |j><k|⊗TU. Products of traceless 3 by 3 matrices span M₃, by matrix units. Bracketing these blocks with |k><s|⊗T extends the scalar-to-traceless blocks to all carrier matrices as well (choose an invertible traceless T). The resulting joint matrix units join every pair of distinct pointer sectors. Their brackets generate all of sl₂₇, including off-diagonal carrier entries within a single sector and diagonal differences. The nonzero trace of A then gives u(27) in the real skew-Hermitian algebra.
4. With continuously variable signed durations, the subgroup generated by these one-parameter subgroups contains an open neighborhood: finitely many conjugated generators span the tangent space, and their product map has full derivative. Connectedness of U(27) gives the full group. This is finite exact reachability for each eligible fixed q, with q-dependent controls allowed. A specific pulse synthesis or common schedule has yet to be produced here.

## 4. Finite duration-free obstruction near the diagnostic

Count only calls to the ray phase gate. Grant any number of intervening unitaries generated by A,B,X and the previous |v><v|. Fix all settings in a putative implementation at q, then compare the identical schedule with q replaced by its normalized projection q₀ onto span(x,v). Let ε=|u†q|<1. A ray pulse changes by operator norm at most 2ε, since ||Q−Q₀||=ε. Corresponding states acquire projective angular distance at most 2 arcsin ε per differing pulse, by the unit-vector chord bound. Triangle inequality and common intervening unitaries give total angle at most 2N arcsin ε.

At q₀ the vector f remains on its initial line throughout. A full exchange puts its carrier in an orthogonal line, even allowing a final pointer unitary. The angle must therefore reach π/2. Thus

    N ≥ π / (4 arcsin ε).

More generally a fixed PR #358 response with phase λ requires N ≥ |arg λ|/(4 arcsin ε), with the principal argument. The bound applies even if an analyst adjusts all angles for q. On each comparison at q₀ those adjusted angles stay fixed. It concerns implementing the specified unitary on the joint interface. It does not bound arbitrary state-dependent weak responses, or a different primitive that mixes the isolated directions directly.

For ε=0.01 at least 79 ray calls are needed for full exchange. For budget N the excluded band has ε² < t = sin²(π/(4N)). In the actual #355 η=1/2 focus prior the physical primary mass of that band is (55t−26t²−t³)/28. Indeed s=ε² has Haar density 2(1−s); conditional on s the mean weak density is (55+3s)/56. This uses the actual u population 5/14. Integrating the product proves the formula. For ten calls the band has mass 1.20566%. Almost all points in it are genuine openings with irreducible carrier algebra. No uniformly bounded ray-pulse implementation covers this continuous ensemble up to a null set. This bounds guaranteed exact exchange. No physical clock is used.

## 5. Corrected archived example

The later three-copy calculation used diagonal weights in the initial plane. For the archived input the initial coordinate coherence is −√3/7. Replaying the sharp selection on the complete loss-plane density and then the specified weak outcome gives primary density 55/56. After R and tracing the pointer the exact matrix in coordinate order (e₀,e₁,e₂) is

    [ 47/330      27/110       −4√3/165 ]
    [ 27/110      81/110       −4√3/55  ]
    [ −4√3/165    −4√3/55       4/33    ].

Its determinant and three-copy antisymmetric click probability are 148/33275 (about 0.445%). Removing the initial coherence gives the previously quoted 36/6655 (about 0.541%). The idle determinant is zero in both cases. The rank change, three-copy span proof and the 2/33 one-coordinate gain in #358 survive. Three identical copies of the conditional output would still have to be provided. [Earlier thread calculation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7674583021)

## Evidence and disposition

Run on the provided sources with NumPy, SciPy and SymPy:

    OPENBLAS_NUM_THREADS=1 python verify_process_phase.py
    OPENBLAS_NUM_THREADS=1 python study.py
    OPENBLAS_NUM_THREADS=1 python boundary.py

The original phase verifier supplies two histories and two prescribed phases. The new replay checks the signed port with both paths, the two reducing-subspace cases, carrier matrix units from the diagnostic projectors, the 64-dimensional adjoint module, the intact writer and blind-record placement. Eight complex frames including identity and three strengths give 24 control settings. There are 216 reconstructed carrier matrix units, 144 spectral-gap checks, and 480 finite-word comparisons. The largest main residual is 1.33 × 10⁻¹⁴. The qutrit focus also uses separate exact symbolic arithmetic. Six quadrature comparisons of the physical exclusion mass agree within 2.23 × 10⁻¹⁶. The first supplemental run stopped at a NumPy dtype exception converting an object array from the sharp helper to a singular-value decomposition input. Explicit complex arrays at the harness boundary fixed execution. Original source hashes and operations were preserved.

**What the test removes.** A generic earlier normal, current ray and target suffice as directional inputs to controlled synthesis in this qutrit family. The reducible case gives an exact obstruction even when coherent algebra operations are granted. A receiver denied the paired pointer still gives the blind control in #358. The necessity of an actual nonidentity evolution remains open. Even on an irreducible input, zero phase, an empty schedule, and the identified conditional response are all compatible with the input state. An inherited physical rule would have to select and enact a coupling on the delivered record, or provide a different primitive whose own evolution already does so. No physical P1 identification, independent review, CI certification or numbered-stage closure is claimed.
