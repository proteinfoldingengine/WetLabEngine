# An internal phase-reference relation in the original three-factor family

December 16, 2026. Conditional mathematical result; independent review pending. Continuation of [relative phase selection](https://github.com/proteinfoldingengine/WetLabEngine/blob/ec27ea03486e22e9e62c76c32c10322245da8c3d/ResearchHistory/UQCF-GEM/research/physical-bridge/stationary_relational_dependency_20261216/RELATIVE_PHASE_SELECTION.md). Aaron approved testing whether an already present relationship supplies a phase reference without adding a separate reference factor or privileged endpoint.

## Interpretation clarified December 16, 2026

Only the two original Bell-test probabilities are held fixed in this example. The full AB and BC states vary. With the same pairing information, B alone has a test with the same response as the outer pair. See the [follow-up proof and stricter controls](PHASE_REFERENCE_AUDIT.md) for the corrected interpretation, a bound forcing coherence under additional support conditions, and an example with identical initial states on every pair.

## Dimension boundary

Keep A,B,C, the two overlapping Bell-ray projectors P,Q, H=P+Q, c=1/d, the two active spectral supports Pi± (eigenvalues 1±c, rank d), and Pi0, their common nullspace. The exchange S of A,C has even and odd dimensions d²(d+1)/2 and d²(d-1)/2 on the complete space. On the active support it is +1 on Pi+ and -1 on Pi-. The established fixed family is U_phi=Pi+ + exp(i phi) Pi- + Pi0.

An important strengthening for qubits (d=2): the entire odd exchange space has dimension two and equals Pi-. The even space is Pi+ plus the four-dimensional nullspace. Hence U_phi is a scalar on each full exchange parity sector. It cannot be distinguished by any exchange-invariant effect on ANY three-qubit state, not merely on the active support K. No extra three-qubit state or relation gets around this obstruction for this specific phase family and read class.

For d>=3 there is odd nullspace of dimension d²(d-1)/2-d>0. Thus Pi- and Pi0 contain subspaces with the SAME exchange parity. The relative phase between these subspaces can legitimately appear in an exchange-invariant effect, without opposing endpoint roles. This uses additional informational capacity already available in the existing local higher-dimensional factors, not another factor. The previous active-support theorem remains intact.

## Explicit internal reference without another factor

For odd d>=3 set m=d-1. In the chosen Bell convention define e_i=(|i>_A|0>_C-|0>_A|i>_C)/sqrt(2), i=1,...,m. Let j(i) pair the m nonzero indices by a fixed-point-free involution (1 with 2, 3 with 4, etc). The following two orthonormal rays are both exchange odd:
a=(1/sqrt(m)) sum_i e_i |i>_B,
n=(1/sqrt(m)) sum_i e_i |j(i)>_B.

The first is w_0^- in Pi-. The second lies in Pi0, because each of its terms has distinct values of A,B,C and neither specified Bell projector can accept it. Define the baseline state psi_0=(a+n)/sqrt(2). It carries a relative phase between two spectral sectors with the same exchange symmetry. The preparation, including the pairing j, is supplied; conservation and the P,Q requirements alone do not force it.

Let T_AC be the projection onto the support of the actual baseline AC marginal, tensored with I_B. The baseline state is a sum over disjoint pairs (i,j), each term proportional to (e_i+e_j)(|i>+|j>). Thus the required support is span{(e_i+e_j)/sqrt(2)} with rank m/2. T_AC is obtained from the baseline outer-pair relationship, has no independently supplied absolute orientation once the baseline state is fixed, and commutes with endpoint exchange. At d=3 it is rank one. Making AC jointly accessible and reading this support is still an assumed physical operation; the quantum marginal alone does not physically enact a projector.

Apply the same U_phi, preserving all global distinguishability at each fixed choice of phi. The output psi_phi=(exp(i phi)a+n)/sqrt(2), with the same parity. For each pair (i,j) the amplitude accepted by T_AC is proportional to exp(i phi)+1. Hence

Pr(T_AC | psi_phi) = (1+cos(phi))/2.

All phi have the same original pair scores f_P=f_Q=(1-c)/4 and the same H spectral distribution (one half lambda-, one half zero). The exchange-invariant third relation distinguishes angle zero from pi perfectly in one ideal binary read. At d=3 these unchanged pair scores are 1/6 each. The additional relational support probability is 1 at 0, 1/2 at pi/2, 0 at pi. No extra copy, prepared fourth factor or external labeling of A versus C is involved. The effect is held FIXED across the alternatives. Recomputing it from each output would be an invalid state-dependent comparison, as demonstrated in the preceding outer-relation study.

At baseline the AC marginal has eigenvalue 2/m on its support and zero outside; after the transformation its symmetric paired directions have eigenvalues (1+cos(phi))/m, and its antisymmetric-in-pair-label directions (1-cos(phi))/m. Pair label symmetry in this statement is independent of the physical A/C exchange; both AC directions are odd under A/C. Its spectrum therefore changes except for the ambiguity phi versus pi-phi, up to ordering. This basis-independent spectrum is a mathematical property, not a one-shot purity read that can be used without a physical reference. The T_AC support test resolves the reference using the declared baseline.

## Phase access versus phase selection

If preserving the EXACT baseline AC support is an independent physical requirement, the effect probability equal to 1 selects phi=0 modulo 2pi, so the third requirement forces no phase change. Requiring only the baseline marginal spectrum instead admits phi=0 or pi, leaving zero allowed. Requiring zero overlap with the support would select phi=pi but supplies the desired consequence. Global conservation by itself requires none of these local constraints.

Therefore a necessary relational reference CAN carry the phase distinction internally provided the state has the appropriate same-parity coherence and local capacity. It does not force the transformation, access, or the angle. The qutrit construction moves from phase-blindness to conditional phase accessibility, not to endogenous initiation. The state lies partly outside the original active support K, a material change in assumptions. The pairing and coherent preparation are supplied; neither is derived from P,Q, and the exact T_AC read is assumed. This result is not a proof of a new physical law.

## Numerical verification

Direct full-state vectors tested odd d=3,5,7,9, 33 angles each (132 cases). Verified ray normalization and orthogonality, annihilation of the null ray by P and Q, both exchange parities, both pair fidelities and the reference probability. Worst residual 4.440892098500626e-16. Replay archived alongside. The proof gives all odd d>=3 and the full qubit no-go. Even dimensions >=4 have same-parity null capacity, but this particular pairing construction uses even m and is not asserted for those dimensions.

Next objective: determine whether the original relations can themselves generate or require the active-null coherence and the physical availability of its support reference, without prescribing the pairing, preparation, or read. A test should compare with a matched incoherent mixture of a and n, for which the reference probability is 1/2 independent of phi. Also require a common conservation-preserving operation and distinguish a physically necessary reference from an imposed fidelity objective.
