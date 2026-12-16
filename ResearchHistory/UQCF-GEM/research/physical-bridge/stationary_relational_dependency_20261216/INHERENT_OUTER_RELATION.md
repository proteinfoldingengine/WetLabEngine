# The inherent outer-pair relation: new operator direction and nonlinear activation obstruction

December 16, 2026. Conditional mathematical result; independent review pending. Continuation of [redistribution test](https://github.com/proteinfoldingengine/WetLabEngine/blob/eceb8dd8a2121f7f2400eb37cc6f83ccd971eb3c/ResearchHistory/UQCF-GEM/research/physical-bridge/stationary_relational_dependency_20261216/REDISTRIBUTION_TEST.md). Aaron approved looking for an additional informational relationship already required by the state. Conservation of global distinguishability is taken as given.

## Intrinsic marginal beyond the two generators

For the balanced three-qubit support W+, use w0=(2|000>+|011>+|110>)/sqrt(6) and w1=(2|111>+|001>+|100>)/sqrt(6). Let rho(p)=p|w0><w0|+(1-p)|w1><w1|. Every logical qubit density reduces to this family up to the common U tensor conjugate(U) tensor U transformation, so choosing this basis is a coordinate convention, not an externally oriented reference. The outer roles A,C are defined as the nonshared ends of the two supplied relations.

The outer-pair marginal is uniquely fixed by the global state:
rho_AC = (2p/3)|00><00| + (1/3)|psi+><psi+| + [2(1-p)/3]|11><11|,
where psi+=(|01>+|10>)/sqrt(2). It is supported in the exchange-even subspace. For p=1/2 it is proportional to the exchange-even projector; for nonuniform p it supplies a nondegenerate largest eigendirection from existing information. No new factor or externally oriented vector is introduced.

Let H_AC be rho_AC tensored with identity on B, in the original factor ordering. This is a Hermitian operator derived algebraically from the marginal; we do NOT assume it is the physical Hamiltonian. It commutes with the endpoint exchange. Its commutator with the input state has Frobenius norm

||[H_AC,rho(p)]||_F = (2 |2p-1|/9) sqrt(p^2+(1-p)^2).

Indeed on w0, the |00> and |psi+> amplitudes have squared weights 2/3 and 1/3 and H_AC eigenvalue difference (2p-1)/3; w1 has the opposite gap in its orthogonal support. The formula follows by adding the squared commutator norms of the two weighted rank-one blocks. It vanishes exactly for p=1/2. This establishes a new exchange-even operator direction outside the two-projector algebra on nonuniform inputs; it cannot be an exchange-even member of that algebra because such operators preserve the W+ support and act as a scalar there. The state remains stationary relative to P+Q. Nothing here establishes which operator generates a physical interaction.

## Conditional physical effect with a fixed baseline

As an exact witness, let T(p) be the spectral projector on the largest eigenvalue of the actual baseline rho_AC(p), lifted to the three qubits. The full-space reflection U_p=I-2T(p) is unitary and exchange invariant. At p>1/2, it flips the sign of the AC=00 component; at p<1/2, the AC=11 component; at p=1/2, T projects onto the whole symmetric AC support and the state remains unchanged. Choosing this spectral operation, making AC jointly accessible and invoking the operation are SUPPLIED.

When the baseline is fixed, U_p preserves every global inner product. For nonuniform p the two Bell fidelities after applying U_p to rho(p) are both 3/4-(2/3)max(p,1-p). At p=1/2 they remain 3/4. The AC density and B marginal are unchanged in both cases. For p=3/4 both AB and BC fidelity drop from 3/4 to 1/4, preserving global information. The numerical checks confirmed this for p=0,0.01,...,1 (101 cases). The operation can change the original relationships but does not preserve a requirement that their fidelities remain maximal.

## Decisive conservation control: state-dependent selection is not a physical law

The rule rho(p) -> U_p rho(p) U_p† with a different U_p chosen from each unknown input is NOT a fixed physical unitary or channel on the original system. A linearity control makes this explicit. The uniform logical mixture p=1/2 is left unchanged and has both fidelities 3/4. Transforming p=0 and p=1 independently using their respective spectral projectors and then mixing gives fidelity 1/12 for both, in conflict with linearity.

More sharply, p=0.51 and q=0.49 have initial trace distance 0.02. In each orthogonal logical block, the two output rays now have overlap magnitude 1/3, giving total output trace distance sqrt(1-4pq/9)=0.9428326115134825. This violates trace-distance conservation and even contractivity for any common CPTP channel. Thus the appealing state-derived reflection is not an endogenous conservation-preserving initiation law. A fixed operation with a baseline chosen and held fixed is compatible with global conservation, but choosing it per unknown preparation is not.

Neither an arbitrary phase from H_AC nor a discontinuous spectral selection is compelled by the marginal. The stationary identity operation remains compatible. The necessary AC correlation supplies an algebraic resource; it does not by itself enact its own conditional use.

## Reproduction and scope

Executed JavaScript matrix construction and partial traces verified the 101 grid points, unitary orthogonality on the encoded inputs, unchanged AC and B marginals, equal endpoint exchange parity and the conditional fidelity result. Maximum numerical residual: 2.220446049250313e-16. Independent direct multiplication verified the commutator formula over the same grid, maximum Frobenius norm error 1.6653345369377348e-16. Exact formulas above also establish the continuous parameter statements.

DERIVED: the additional marginal is intrinsic to the stationary support; nonuniform encoded state gives a canonical exchange-even operator direction that resolves the algebraic blockage, and a fixed baseline operation can produce consequential changes. DERIVED: the naive rule that automatically selects its own reflection from the unknown state fails the accepted conservation premise. NOT_DERIVED: a single physical operation that uses the relational information as an internal control while conserving all global distinguishability, a native source of access, activation, causal order, time, geometry or a new law.

Next target: require a single physically realizable isometry on the original joint support, with any control encoded in mutually distinguishable existing degrees of freedom and retained coherently as needed. Test whether it can reproduce the selective action without a separately supplied control, copying, or a state-dependent external choice. If the possible controls are nonorthogonal, test the no-programming obstruction explicitly before seeking a new resource.