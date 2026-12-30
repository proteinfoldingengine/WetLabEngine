# How much receiver distinction can imperfect source preservation allow?

20 December 2026 MST · F16 / proposed Q02-R28-APPROX-PAIR-RECEIVER · retrospective, unnumbered conditional theorem, independent scientific review pending · existing proposed Revision 28 manuscript PR #395. No new numbered scientific closure, no numerical campaign, no promotion of STATUS. Dependencies: [§4.31 pair-preserving receiver](https://github.com/proteinfoldingengine/WetLabEngine/blob/c964899a8122bcaf5ded75b78e33fff82e1409cb/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/PAIR_PRESERVING_RECEIVER.md), [its scoped Grok review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7890029504), [§4.25 square geometry](https://github.com/proteinfoldingengine/WetLabEngine/blob/c340a086d01e277ef2b40530e0e76c1618fe89c5/ResearchHistory/UQCF-GEM/research/physical-bridge/shared-blindness/shared_blindness.md).

## Question and scope

Can a small loss of source trace distinguishability bound a receiver's access to previously blind directions, without supplying compatible receiver effects? Success: a dimension-independent necessary bound for an individual perpendicular contrast in each scalar-square block, continuity for an arbitrary spanning list and all contrasts, and an exactly saturating example that rejects a linear-in-loss bound. Failure: a deterministic channel in the stated geometry violating the bound. We do not seek or assume an optimal physical process.

SUPPLIED: finite-dimensional standard QM, the §4.25 family of density matrices, real contrast span V, its derived spectral blocks P_z and scalar-square identities D_z²=q_z(D)P_z, Tr D_z=0. Write b_z for the polar bilinear form of q_z. A hypothetical common deterministic joint channel with source marginal N and receiver marginal M (arbitrary finite output dimensions and discarded system), and a spanning list of original pair differences A_j. The input geometry determines the blocks; the channel and physical source/receiver partition are not derived. Let d(B)=||B||_1/2 for traceless Hermitian B, and Delta_j=d(A_j)-d(N(A_j))>=0. All comparisons below are mathematical; the variational tests are not prescribed measurements in a physical occurrence.

## Sharp perpendicular tradeoff

Fix any block z, a test A=A_j with a_z=d(A_z)>0, and any contrast B_z satisfying b_z(A,B)=0. Set r_z=max(0,1-Delta_j/a_z). Then

    d(M(B_z)) <= d(B_z) sqrt(1-r_z²).                         (1)

Indeed if B_z=0 there is nothing to prove. Otherwise scalar-square and polarization give two traceless anticommuting Hermitian involutions J=A_z/sqrt(q_z(A)), K=B_z/sqrt(q_z(B)) on P_z, both with eigenvalues +/-1 of equal multiplicity m. K maps the + eigenspace of J unitarily onto the - eigenspace. Let tau_+=N(Q_+)/m and tau_-=N(Q_-)/m, where Q_+/-=(P_z +/- J)/2. Define s=d(tau_+-tau_-)=d(N(A_z))/a_z. Let Q be the positive spectral projector of tau_+-tau_-; if Q is defined on a zero eigenspace either choice works. The two (analytically defined) errors are e_+=Tr((I-Q)tau_+), e_-=Tr(Q tau_-). They satisfy e_+ + e_-=1-s by the Jordan decomposition.

Dilate the joint channel to an isometry W into S tensor R tensor E. Choose an orthonormal basis v_i in Q_+, and w_i=K v_i in Q_-. Thus K=sum_i (|v_i><w_i|+|w_i><v_i|). For any Hermitian receiver contraction L (operator norm <=1), put T=I_S tensor L tensor I_E. Its commutation with the lifted Q and I-Q splits each off-diagonal expectation into two terms. Cauchy-Schwarz over the vectors and i gives

    |Tr(L M(K))|/(2m)
       <= sqrt((1-e_+)e_-) + sqrt(e_+(1-e_-))
       <= sqrt((2-e_+-e_-)(e_++e_-))
       = sqrt(1-s²).

The second inequality is ordinary two-vector Cauchy-Schwarz. Taking the supremum over Hermitian contractions gives d(M(K))/m <= sqrt(1-s²), proving the local inequality. No measurement postulate beyond standard operator calculus is needed; Q is a variational witness, not an operation actually performed.

Now d(N(A_j)) <= sum_z d(N(A_j,z)) by the triangle inequality, while d(A_j)=sum_z d(A_j,z). Each block-local loss is nonnegative by trace-norm contraction of CPTP maps. Hence

    0 <= a_z - d(N(A_j,z)) <= Delta_j.

This gives s>=r_z and proves (1) using only the tested whole-source losses. It does not assume a physically accessible block or source-preserving matrices.

## Every contrast under approximate spanning preservation

On a rank-zero block B_z=0. On rank-one blocks contractivity gives the old bound d(B_z). For rank>=2, select any two original test restrictions U,V which are linearly independent in the Euclidean quotient V/ker q_z (they exist since the tests span). Normalize them to q-unit vectors u,v, with gamma=b_z(u,v) in (-1,1). Given arbitrary B_z, put

    Y = b_z(u,B) (u - gamma v)/(1-gamma²),
    X = B - Y

in that quotient (or use the corresponding restricted matrices). Then b_z(u,X)=0, b_z(v,Y)=0 and B_z=X_z+Y_z. Hence by (1)

    d(M(B_z)) <= min{ d(B_z),
                  d(X_z) sqrt(1-r_U,z²)+d(Y_z) sqrt(1-r_V,z²) }.

Here r is evaluated using the original unnormalized test, not an untested mixture. Choose any admissible original pair of tests, either order; taking the smallest of these upper bounds is valid but not asserted sharp. Summing these bounds and the rank-one contributions over blocks gives an explicit finite upper bound for d(M(B)). At zero tested losses it exactly recovers §4.31; for fixed geometry and spanning list the rank>=2 terms vanish continuously as the losses vanish. The constants can deteriorate as a test restriction weight tends to zero or as the two directions become parallel. No uniform claim over ill-conditioned geometries follows. The normalized terms are independent of a common unitary or label permutation, and scale consistently under rescaling a tested difference.

## Sharpness and rejecting controls

Take a three-dimensional input with two noncommuting contrast directions X and Z on a 2D block and a zero on the third direction; X,Z are Pauli matrices. Density matrices rho0=I/3, rhoX=rho0+X/16, rhoZ=rho0+Z/16 are positive trace one. Their centered pair squares span the nonzero centered line diag(1,1,0)-2I/3; the active form has rank two, the remaining form rank zero. Thus this is a genuine §4.25 configuration, not the degenerate single-qubit square line.

A SUPPLIED isometry maps |0> to |0>|0>, |1> to |1>(s|0>+t|1>), |2> to |2>|0>, for s,t>=0 and s²+t²=1. It preserves global inner products and every Z source distinction, while N(X)=sX and d(M(Z/16))=(1/16)t. With A=X/16, B=Z/16 one has Delta/a=1-s, and (1) is equality for the entire range 0<=s<=1. Thus a receiver contrast proportional to sqrt(2 Delta/a-(Delta/a)²) is possible within the supplied model. The loss is second order in a small flag amplitude while the receiver contrast is first order. With s=(1-h²)/(1+h²), t=2h/(1+h²), (t²)/(1-s)=2/(1+h²) tends to 2 as h approaches zero. No bound linear in Delta at fixed geometry can be uniform over these channels. This is the familiar complementary distinguishability inequality derived here directly on the inherited blocks and whole-source pair tests, not a claim of novel universal physics.

At h=0 stationary identity has no receiver distinction. At h=1 source X distinction vanishes and full Z contrast is possible; observing only the preserved Z test would miss the loss. Removing local preservation entirely, a supplied state swap permits full receiver distinction. A common source relabeling preserves all norms. The exact verifier uses rational parameter samples only as controls of the analytic identities; no simulation, randomized sweep, or experimental occurrence. It separately checks the block-square line, positivity, isometry, explicit partial traces, inverse tradeoff and permutation. It also checks the aggregate-loss inequality on a two-block exact example with different flags.

The lower bound on loss for a requested normalized perpendicular receiver contrast b>0 follows from (1): Delta_j/a_z >= 1-sqrt(1-b²). This is a necessary disturbance budget under stated assumptions, not a law compelling an occurrence. The factor can be tight on the constructed single active block.

## Consequence for Genesis Pin

Encoded noncommuting distinctions can remain globally preserved but nearly inaccessible to an unrestricted hypothetical receiver if the source keeps a spanning set of distinctions almost intact. The sharp square-root opening shows exact blindness is a boundary, not robust zero under arbitrary small imperfections. This replaces an all-or-nothing access criterion by a quantitative information-disturbance constraint without supplying receiver effects. It does not select the channel, the split, a capacity, a coupling, an occurrence, or a particular nonzero loss; identity is admissible. Global conservation alone is insufficient. The receiver-side result and §4.34–4.35 static participation constraints are independent conditional models. Neither supplies an actual native consumer.

Next: identify a physically inherited operation with independently established source-retention errors and the square geometry, then test whether it actually changes a receiver distinction and meets this budget; contrast it with identity, global-only swap, and lossless-but-silent alternatives. A verified existing occurrence violating the budget under the actual premises, or an exact finite counterexample to (1), falsifies this route. No C3 Path-A work.

Replay: Python 3, SymPy 1.14, assertions enabled, no seeds. Run `python approx_pair_receiver.py`; compare frozen `APPROX_PAIR_RECEIVER_REPLAY.txt`. Author-side controls only, not an independent scientific verdict.

Development receipt: initial author control run failed before scientific checks because the centered-matrix helper subtracted the scalar zero (TypeError); corrected to H - I Tr(H)/dim(H). The analytic proof is unchanged. The final script also checks a nonorthogonal spanning decomposition and the explicit constant-source swap.
