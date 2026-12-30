# Can an unrestricted receiver gain what the source does not lose?

F16 · proposed Q02-R28-PAIR-PRESERVING-RECEIVER · 20 December 2026 MST · Conditional finite-dimensional quantum theorem; independent scientific review pending. Existing manuscript PR #395. Depends on [§4.25](https://github.com/proteinfoldingengine/WetLabEngine/blob/c340a086d01e277ef2b40530e0e76c1618fe89c5/ResearchHistory/UQCF-GEM/research/physical-bridge/shared-blindness/shared_blindness.md) and [§4.26](https://github.com/proteinfoldingengine/WetLabEngine/blob/84e001c08f4f9c088d0f6853c6a91b51b22d57de/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/COMMUTANT_READOUT.md). Distinct from §4.30's static score cancellation.

## Precisely what is supplied

Work with finite-dimensional density matrices rho_i and their real contrast span V, dim V >= 2. In the §4.25 common-centered-square case, the centered squares of all input pair differences span one nonzero line RZ. In the derived spectral blocks P_z, every D in V commutes with Z, D_z=P_z D P_z obeys D_z²=q_z(D)P_z, and Tr D_z=0. The q_z are nonnegative quadratic forms affine in z. Only the two extremes can have rank one, and if both do their nonzero linear functionals are independent. These are mathematical consequences of the contrast geometry, not prescribed physical subsystems.

Consider any common deterministic quantum channel with source output S and receiver output R (allow an arbitrary additional discarded system or an isometric global realization). No particular coupling, effect algebra, receiver dimension, fixed source state, fixed output matrix, preparation, trigger or time evolution is selected. SUPPLIED test: the source marginal N preserves the trace norms of a spanning list D_j of the original pair differences:

    ||N(D_j)||_1 = ||D_j||_1.

This is stronger than global isometric preservation alone but weaker than preserving each contrast matrix or all state matrices; it requires only a spanning set, not every pair distance or every mixture contrast. The labels S and R describe the hypothesized channel's outputs, not an intrinsically selected physical split. Success: derive a necessary and sharp maximum receiver contrast across this class of channels without presupposing any readout algebra. Failure: a finite channel with the supplied preserved spanning tests and receiver contrast above the bound.

## Theorem: pairwise source preservation derives the compatibility restriction

For every D in V, the receiver marginal M of any such common channel satisfies

    ||M(D)||_1 / 2 <= (1/2) sum_{z: rank q_z=1} ||D_z||_1.

The bound is simultaneously attainable for all D by a single supplied, globally isometric realization that preserves every original contrast on the unread source. The receiver has zero distinction for every D iff there are no rank-one blocks **as a bound across this class**; when rank-one blocks exist a record is possible, not necessary. An identity map remains admissible for every family.

Proof. For a preserved spanning difference D_j, let D_j=A-B be its Jordan decomposition: A,B positive, orthogonal supports, same trace. Trace preservation and positivity give N(A),N(B) of the same respective trace. Equality in trace norm, i.e. ||N(A)-N(B)||_1=Tr N(A)+Tr N(B), forces their supports orthogonal: let Q be the positive spectral projector of their difference. The equality requires Tr((I-Q)N(A))=Tr(QN(B))=0; positivity then places their supports in Q and I-Q respectively. This also proves the equality characterization without assuming recovery of density matrices.

Dilate the common joint channel to an isometry W into S tensor R tensor E, with E discarded if needed. For v in sup A, Wv has its source factor supported on sup N(A): A is strictly positive on its support, so projecting W A W† onto the orthogonal source subspace has trace zero only when every such Wv vanishes there. The analogous statement holds for w in sup B. Their source supports are orthogonal.

For any receiver effect 0<=L<=I, its pullback F=W†(I_S tensor L tensor I_E)W is a positive contraction. The source orthogonality yields <v,Fw>=0. On a block z where q_z(D_j)>0 the positive and negative eigenspaces of D_j,z lie respectively in sup A and sup B. Therefore the compression F_z=P_z F P_z commutes with D_j,z (its two eigenvalues are ±sqrt(q_z(D_j))). If q_z(D_j)=0 the conclusion is trivial. The D_j span V, so F_z commutes with D_z for **every** D in V. The block-pinched effect Fbar=sum P_z F P_z is still a positive contraction, commutes with all differences, and Tr(Fbar D)=Tr(F D)=Tr(L M(D)). Applying §4.26's proven commutant bound and the variational characterization of the trace norm for traceless Hermitian matrices proves the theorem. This derivation does not require that F itself is block diagonal or commutes with every contrast, nor that N is unital or N(D)=D. It allows arbitrary output dimensions and arbitrary quantum receiver measurements.

## A single optimal record algebra, and a derived minimal capacity

On every rank-one block write D_z=ell_z(D)J_z with J_z a traceless Hermitian involution; let Q_z±=(P_z±J_z)/2 and m_z=Tr Q_z±. Rank-zero or rank-at-least-two blocks make zero receiver contrast separately (the proof above and the anticommutation argument of §4.26 apply to the compressed effect). Thus, as operators,

    M(D)=sum_{z: rank q_z=1} m_z ell_z(D) (tau_z+ - tau_z-),

where tau_z± = M(Q_z±)/m_z are normalized receiver states. All receiver differences are determined by the at most two intrinsic linear coordinates ell_z; the remaining common background can depend on the channel. This is a factorization of **contrasts**, not a claim that the physical receiver is classical or that it realizes these effects.

Let k be the number of rank-one blocks. A single supplied isometry copies the orthogonal central projectors Q_z± to distinct pointer labels; assign the rest of the input support to any one label. For k=0 take the constant pointer. All these projectors commute with every D, so tracing out the pointer preserves every D. On the receiver the signed contrasts appear on orthogonal labels with magnitude m_z|ell_z(D)|. Its trace norm achieves the upper bound simultaneously, not by choosing an effect anew for each pair. Subsequent receiver effects can recover each rank-one coordinate independently. A common source unitary can change the source matrices without affecting the theorem.

If a single receiver is additionally required to saturate the bound for **every** D in V, its Hilbert dimension is at least 2k for k>0 (and at least one for k=0). Indeed, for any nonzero ell_z the positive/negative contributions must occupy disjoint receiver supports at equality. When both rank-one blocks exist, their independent functionals allow any relative signs. For any two distinct of the four normalized tau_z±, choose signs placing one in the positive and one in the negative sum; if the two are from the same block choose a nonzero coordinate there. The norm equality of the positive and negative sums requires orthogonality of their supports by the same Jordan argument. Thus all 2k normalized states have pairwise orthogonal nonzero supports. The flag construction attains dimension max(1,2k). This is a derived lower bound for *simultaneous saturation* of a supplied preservation and maximization objective, not a lower bound on spontaneously supplied receiver resources, and not a premise of the blindness theorem.

## Controls and limitations

- The standalone exact verifier constructs the full isometry matrices, independently traces each output, tests states' positivity and verifies the centered-square line and block-form ranks. A common source permutation changes matrices while preserving distances. Rank-two/rank-two and rank-two/zero controls produce no receiver contrast. Rank-two/rank-one retains one third of the global trace distance for the chosen mixed contrast; two rank-one blocks allow full receiver contrast with four pointer labels. All six single label-collision controls lose some contrast.
- Releasing spanning preservation, a supplied positive-sign flag preserves one distance 3/32 and exposes that full distance to a receiver but destroys the other independent source distance. Releasing source preservation entirely, the whole state can be routed isometrically to a receiver, also giving 3/32 with a constant source. Neither violates the theorem. Identity preserves the source and gives constant receiver; this disproves any compulsory event claim.
- Simultaneous saturation is unnecessary for nonzero capacity and is never imposed in the upper bound. A unitary conjugation or label permutation carries all projectors and effects covariantly; ranks and trace norms are invariant. The result is exact in the stated model and not inferred from finite tests.
- The geometrical line and source-preservation test are supplied; actual availability of a nontrivial channel, coupled subsystem, receiver partition, interaction or occurrence is not derived. Preserving global quantum information alone does not require local preservation and does not guarantee blindness. Encoded differences, algebraically eligible records and physically consequential records remain distinct.

**Next decisive objective:** use a pre-existing empirical or inherited source-preservation operation, not an invented receiver, to test the spanning equality premise and whether the block structure applies. If the inherited operation does not preserve those distances, identify the smallest admissible preservation condition or quantify what it costs to create a receiver distinction. Do not infer initiation solely from possibility.

## Exact replay

Python 3 / SymPy 1.14, assertions enabled, no seeds or numerical search. [Standalone controls](pair_preserving_receiver.py). Frozen author-side output (two runs agreed; formal independent review pending).

```sh
python pair_preserving_receiver.py
```

```text
both rank-two ranks [2, 2]
  (1, 0) global/source 3/32 receiver 0
  (0, 1) global/source 3/32 receiver 0
  (1, -1) global/source 3*sqrt(2)/32 receiver 0
  (1, 1) global/source 3*sqrt(2)/32 receiver 0
 matrix change: True
rank-two and zero ranks [2, 0]
  (1, 0) global/source 1/32 receiver 0
  (0, 1) global/source 1/32 receiver 0
  (1, -1) global/source sqrt(2)/32 receiver 0
  (1, 1) global/source sqrt(2)/32 receiver 0
 matrix change: True
rank-two and rank-one ranks [2, 1]
  (1, 0) global/source 3/32 receiver 1/32
  (0, 1) global/source 1/16 receiver 0
  (1, -1) global/source 1/32 + sqrt(2)/16 receiver 1/32
  (1, 1) global/source 1/32 + sqrt(2)/16 receiver 1/32
 matrix change: True
two rank-one ranks [1, 1]
  (1, 0) global/source 1/32 receiver 1/32
  (0, 1) global/source 1/32 receiver 1/32
  (1, -1) global/source 1/16 receiver 1/16
  (1, 1) global/source 1/16 receiver 1/16
 matrix change: True
Four-label test: all six possible single collisions lose a contrast PASS
Nonspanning preservation: receiver 3/32 second source 0 PASS
Global-only preservation: source 0 receiver 3/32 PASS
Stationary identity PASS
PASS
```
