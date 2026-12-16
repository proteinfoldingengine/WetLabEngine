# One fixed operation with quiet and active relational controls

December 16, 2026. Conditional mathematical result; independent review pending. Continuation of [inherent outer relation](https://github.com/proteinfoldingengine/WetLabEngine/blob/ee26bfb51bf32e7c57253f5de51cd46876075f57/ResearchHistory/UQCF-GEM/research/physical-bridge/stationary_relational_dependency_20261216/INHERENT_OUTER_RELATION.md). Aaron approved testing a single information-preserving operation against matched quiet and active relational configurations, with no separate state-dependent selection.

## Exact boundary on the original quiet support

Keep the same two overlapping maximally entangled projectors P,Q on A,B,C, H=P+Q, d>=2, c=1/d, and stationary support Pi+ for H eigenvalue lambda+=1+c. Its rank is d. The corresponding quiet state is tau=Pi+/d. If any fixed full-space unitary V leaves tau unchanged, V Pi+ V†=Pi+. Therefore V preserves the support of every rho supported in Pi+. It may rotate its logical degrees of freedom, but every such output still attains both fidelities F+=(1+c)/2. In particular no such V can reproduce the earlier outer-relation reflection's loss of these fidelities for nonuniform rho within the same support while being quiet for tau. This proof does not require V to belong to the P,Q algebra or respect endpoint exchange. It applies to the given exact quiet criterion, full-space unitary and original input family, not every possible notion of consequence.

An approximate bound follows: if D(V tau V†,tau)<=epsilon and rho<=d||rho||_infinity tau (rho supported in Pi+), then Tr[(I-Pi+) V rho V†]<=d||rho||_infinity epsilon. Since H is positive and has largest eigenvalue lambda+, the reduction in average pair fidelity under V is at most F+ d||rho||_infinity epsilon. The first inequality follows by evaluating the outside-support effect on the quiet pair and then using the positive operator bound on rho. No near-quiet operation can reproduce a finite reduction while epsilon tends to zero.

## Constructive quiet/active control using the existing relation coordinate

Let u_k=|Phi>_AB |k>_C and v_k=|k>_A |Phi>_BC with <u_k|v_l>=delta_kl/d. Set w_k^±=(u_k±v_k)/sqrt(2±2c). The eigenspaces Pi± of H have eigenvalues lambda±=1±c. The common nullspace supplies the remaining eigenvalue zero. Crucially, Pi- is itself determined by the two existing relations via the spectral polynomial

Pi- = H(H-lambda+ I)/[lambda-(lambda- - lambda+)].

Define the same full-space unitary for all inputs, U=I-2Pi-. U acts as +1 on Pi+ and the nullspace and -1 on Pi-. It respects endpoint exchange because it is a spectral function of P+Q. It is self-adjoint and squares to I. It contains no externally selected endpoint, phase orientation, state-dependent choice, clock, extra register or copied control. The choice to perform a spectral reflection is still supplied.

Since u_k=sqrt((1+c)/2) w_k^+ + sqrt((1-c)/2) w_k^- and v_k has the opposite sign in the minus component, U u_k=v_k and U v_k=u_k. Test three mixed preparations with the same operation:

- Quiet tau=Pi+/d, remains identical.
- Active alpha=P/d, exchanged into beta=Q/d.
- Active beta=Q/d, exchanged into alpha=P/d.

Every one-factor reduction of all three preparations is I/d. Their one-factor inputs are indistinguishable. For alpha, pair fidelities change (1,c²) -> (c²,1); for beta they change the other way. The quiet pair stays (F+,F+). Global trace distance between alpha and beta is sqrt(1-c²), before and after. More strongly U preserves every global trace distance and inner product, as a single fixed unitary on the entire original system. The two active states need not be orthogonal. Linear coherent response to their relationship coordinate is sufficient; neither an exact classical program identification nor two externally selected gates is involved.

For d=2 the pair scores are 75%/75% -> 75%/75% in quiet control, 100%/25% -> 25%/100% in active alpha, 25%/100% -> 100%/25% in active beta. Single-qubit marginals remain identical throughout these preparations and their outputs.

The mechanism is a relative sign change between the two spectral sectors. On the active subspace it agrees with the endpoint exchange operator, and on the nullspace it is identity. The active preparations differ from the original maximal-balanced family: their support includes Pi-. Thus the construction respects the support obstruction rather than evading it by selecting a different unitary for a single unknown input. It also does not generate asymmetry from symmetric inputs: the supplied active states already contain a relational imbalance. The receiver's role is determined conditionally by that imbalance, not an index supplied to U, though the initial relations and state preparations are supplied.

## Reproduction

Direct vector checks d=2..10 verified transfer of every u_k,v_k, invariance of every w_k^+, sign reversal of w_k^-, both pair scores, involution and exchange covariance on every full-space basis vector, and equality of the one-factor marginals for the three uniform-support controls. Worst residual 1.538370149106851e-15. Code archived separately in the same directory. Analytic arguments above apply to all d>=2.

## Status

DERIVED: a single full-space conservation-preserving, exchange-symmetric unitary, built entirely from the two relations, yields exact quiet and opposite active responses under matched local inputs. DERIVED: exact obstruction within the original common quiet support, along with a continuity bound. This is a constructive conditional use of existing relational distinctions without state-dependent choice. The relative reflection is a standard spectral construction rather than a claim of a new quantum law.

SUPPLIED: the three-factor decomposition, two relation projectors, the preparations and invocation of the particular spectral reflection. The relation coordinate is already encoded in the active states; no endogenous creation or activation of that coordinate is shown. The identity remains possible. NOT_DERIVED: a physical participant's need to perform the reflection, the physical source of the active relational imbalance, or an internally determined interaction law, causal order, time or geometry.

Next target: do any native constraints require physical access to the relative Pi+/Pi- coherence, or select a nontrivial relative phase without choosing the spectral reflection? Compare the same relational preparations with a family of all admissible phases and identity; derive or rule out any selection from already accepted constraints.