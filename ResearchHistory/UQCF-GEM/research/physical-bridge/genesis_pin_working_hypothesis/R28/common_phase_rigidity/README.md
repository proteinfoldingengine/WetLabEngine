# When a fixed recovery score forces a common phase explanation

F16/Q02-R28-COMMON-PHASE-RIGIDITY (CPR) · 28 December 2026 UTC · F16 prior access, geometry companion to [195] · provisional conditional theorem.

[Reservation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8161246773) · [prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/01e901867bcb65389a684094ec411fe35c2e068d/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/common_phase_rigidity/SCOPE.md) · [frozen code](https://github.com/proteinfoldingengine/WetLabEngine/tree/a62227ab12e866ac6b328be46b7fd7129ca454ae/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/common_phase_rigidity) · [working parent §§5.10.16.15, 31–36](https://github.com/proteinfoldingengine/WetLabEngine/blob/57a4836338f8e437160b19b01e7bccb4934a4c3c/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md) · [FGPCO](https://github.com/proteinfoldingengine/WetLabEngine/tree/79fc8583af3e05bb2513a52f008d048dbc5dc9bc/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/observer_full_gram_phase) · [initiation comparison](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8137041842).

## Question and supplied evidence class

Could a stationary ensemble explain the accessible relations of all five alternatives at once, including the cross blocks? The two-label density calculation alone leaves the other blocks open. We derive a shared representation even from one retained signed score. The theorem is conditional on a particular consistency requirement.

Use finite complex quantum mechanics. In the inherited strict FCR family take the five unit vectors x_i, comprising three independent singleton rays spanning A with connected graph of nonzero overlaps, and b,z. Write V=A⊕H for the five-dimensional occupied space. H has dimension two. Use A,H also for their projectors. In aligned representatives b=√q r+√(1−q)u and z=√q r+√(1−q)v, with unit r in A, unit u,v in H, 0<q<1. Set s=|⟨u,v⟩|∈(0,1), d=√(1−s²). Write P_x=|x⟩⟨x|. As in FCR, squared overlap signatures select the singleton set and the unordered pair. The original complex representatives supply the Gram information beyond squared overlaps. The same contrast and rule are used throughout.

Compare all positive semidefinite block matrices B=[B_ij] on five labels with blocks on V satisfying

    Tr B_ij = ⟨x_j,x_i⟩,        B_ii = P_(x_i) for each singleton.

Here the inner product is linear in its second entry. This is a hypothetical joint consistency test. Positivity across labels is stronger than positivity of five individual densities. Because the x_i form a basis, it is equivalent to requiring one completely positive trace-preserving linear assignment on their outer products |x_i⟩⟨x_j|, by congruence with the basis matrix. No action of such an assignment is assumed to occur. In particular this premise supplies a comparison against the fixed original singleton projectors. No data here compel a physical partition, extra system, transition, reading or chosen output.

Define two Hermitian diagnostics supported on H,

    Z=(P_u−P_v)/d,     X=(P_u+P_v−H)/s,
    D=Tr[Z (B_bb−B_zz)]/[2(1−q)],    N=Tr[X (B_bb+B_zz)]/[2(1−q)].

Both operators square to H, anticommute, and are extended by zero on A. Z is the sign observable of the original pair contrast on H. X uses their sum and has equal original expectation s on both normalized residuals. It need not be neutral on arbitrary proposed outputs. The denominators use the original weight, without postselection on a possibly altered weight. The original readings are D=d, N=s. Decoder success on the original normalized H pair is (1+d)/2, strictly between guessing and perfect. All effects on the normalized A pair are blind because both states equal P_r. One guessing score by itself would not imply such blindness.

## Theorem 1 · A common ensemble from decoder retention alone

Under the block premises D≤d. Equality holds if and only if one probability distribution on unitaries

    U=A+λP_+ + μP_−,    |λ|=|μ|=1,    P_±=(H±Z)/2

represents all 25 blocks simultaneously as the average of U|x_i⟩⟨x_j|U†. A finite distribution suffices. The phase weights and operators are common to all i,j. This ensemble is a representation of the evidence, with no assumed random physical source.

**Proof.** Factor the single PSD block matrix into rows of matrices, B_ij=F_i F_j†. The trace condition makes x_i ↦ F_i a linear isometry W into matrices with the Hilbert–Schmidt inner product. These columns are algebraic coordinates of a factorization. No extra physical state is used. Unit rank-one singleton diagonals give W a_j=a_j e_jᵀ for unit column vectors e_j. Every nonzero overlap forces ⟨e_i,e_j⟩=1, hence connectedness gives one e and W a=a eᵀ for all a in A. Apply the assignment Φ(|x⟩⟨y|)=(Wx)(Wy)† by linear extension. It preserves trace and positivity.

The A input terms cancel from the difference and every A/H input cross term has zero Z or X trace after this assignment, since Z and X annihilate A. Hence

    D=(d/2) Tr[Z (Φ(P_+)−Φ(P_−))].

Both outputs have trace one. The two signed expectations are at most one each, and equality forces each output entirely into the corresponding one-dimensional extremal eigenspace. Thus W|±⟩=|±⟩ f_±ᵀ with unit f_±. This also rules out leakage into A at equality. On the three sectors A,+,− the assignment multiplies each cross block by C_ab=⟨f_b,f_a⟩, f_A=e. C is a complex correlation matrix.

For completeness every 3×3 complex correlation matrix is a convex combination of phase matrices. Write C=YY† with three unit rows and rank k. At k≥2 the real dimension k² of Hermitian k×k matrices exceeds three. Choose a nonzero Hermitian L with diag(YLY†)=0. It must be indefinite since the rows span. At the two endpoints of the interval I+tL≥0, Y(I+tL)Y† has lower rank and unchanged diagonal. Their convex combination at t=0 is C. Repeat down to rank one. Each rank-one term is a phase column times its adjoint, with common phase removable. This proves the shared representation. The converse follows by direct substitution. This is an application of finite-dimensional correlation-matrix geometry, with no claim of literature priority.

## Theorem 2 · The additional neutral reading locks the two sign phases

At D=d the full range is −s≤N≤s. In the preceding representation X is off diagonal in the sign basis, so N=s Re E[λ conj(μ)]. Every value occurs by a fixed relative phase. At N=s, λ=μ almost surely. Therefore only a common A/H phase remains and all blocks, including off-diagonal ones, have the same multiplier k on the A·(input)·H matrix corners and its conjugate on reverse corners. Here k=E[conj(λ)] for A B H. Any disk k is represented with at most two opposite phases with weights (1±|k|)/2. The zero case includes complete pinching. Thus the same static alternative works even if tests could inspect the entire comparison matrix. No claim equates the underlying global pure and mixed states.

Equivalently the single calibrated inequality dD+sN≥1 suffices, since D≤d and D²+N²≤1. To see the disk bound, for real a²+b²=1 use aD+bN. After removing the A terms its two expectations on Φ(P_u), Φ(P_v) use ±aZ+bX, both contractions. Their mean is ≤1. Cauchy equality at (d,s) forces both coordinates. This scalar combines two generally incompatible diagnostics in a mathematical comparison and does not supply a joint readout.

**Controls.** Keeping D alone permits sign dephasing with N=0. Keeping N alone permits pinching H in the X basis with D=0 (and hence identical H output densities for this pair), preserving A. The latter is outside the commuting sign-phase ensemble. At s=0 there is no distinguished bisector X and distinct sign phases can remain. At d=0 the decoder is undefined. Simultaneous unitary change of frame and arbitrary ray representatives transport the entire test, including label phases in B. Exchange flips Z and the ordered difference together, preserving D, X and N. Complex conjugation conjugates all phase profiles. A sign convention cannot supply an order of events. The reverse assignment D=−d swaps the sign supports and is excluded by retention of the same signed rule. Independent per-label rotations without common PSD consistency can give both scores but distinct A/H multipliers: take pure target phases +1 and −1. If trace constraints alone are desired, set all off-diagonal B_ij=⟨x_j,x_i⟩ I_V/5 with these diagonals and their unchanged singleton projectors. This Hermitian array cannot be PSD: a nonzero off-diagonal block at a pure diagonal must have range in that diagonal's support.

## Keeping only the aggregate is different

On this same V split A into P_r and A−P_r. Use the four sectors in order P_r,A−P_r,P_+,P_− with coefficient vectors

    (1,0), (1,1)/√2, (0,1), (1,i)/√2.

The corresponding Schur rule constructed as above is completely positive, fixes A as an aggregate projector, preserves its weight for every input, and retains D=d. It changes the individual A rays with both components. It is not even a mixture of unrestricted unitary conjugations. Indeed every unitary of such a mixture must fix each basis ray selected one per sector because their outputs are pure and unchanged. On these four rays it must then give a mixture of rank-one phase correlations. But this rank-two correlation is extreme. In a convex decomposition each positive summand has support inside ran Y, hence has form YLY†. Its unit diagonal forces L=I because the four coefficient projectors span the Hermitian 2×2 matrices (Pauli-coordinate determinant of magnitude two). This contradiction also shows why replacing three sectors by four is substantive. The counterexample weakens the singleton hypothesis. It does not refute the original theorem or exclude other stationary models.

## Reproducibility and implications

Python 3.12.16, NumPy 2.3.5, SymPy 1.14.0, assertions enabled. Run python3 -I matrices.py and python3 -I exact.py in order and concatenate stdout. Both exited zero on first execution. [Frozen sources](https://github.com/proteinfoldingengine/WetLabEngine/tree/a62227ab12e866ac6b328be46b7fd7129ca454ae/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/common_phase_rigidity), SHA256 matrices.py 5c78634e1bcbe35b2b6dfb85e14d057203a3d8fe74ebdd3d0e458c369c834da2, exact.py 7bbece04bf358ec9a7181c3b299042855be983539ad6d71adb3a41ccea7d03c2, REPLAY.txt 07c5a30bbf85a95bcf05e73bc10b9d56324c4c85e4068599da0b66b58d5e7b3d. The finite inventory contains 144 representations of six inherited fixtures times five cases. Independent explicit phase profiles reconstructed 14,400 blocks for 576 admissible kernels. The 144 aggregate-only counterexamples have the same decoder score but violate individual retention. Two cases per representation retained both scores. Five corrupted inventories and a nonpositive block were rejected. Fixed tolerance 1e−8. Separate symbolic checks use an abstract residual pair and the four-sector determinant. The coordinate reconstruction checks the chosen cases, not every positive kernel. The theorem carries the universal quantifier. No foundational stack, independent review or adoption is claimed here.

The observer FGPCO result permits a full phase orbit under its invariant data. This result starts from a different premise: joint positivity, full Gram traces, fixed singleton outputs and a retained decoder. Even without postulating a common phase law, it derives one static ensemble for the entire kernel, and with the neutral reading a single relative-phase distribution. The initiation never-read rival remains viable. Encoded coherence, statistical distinguishability, physical access and a past read are different claims. Identity is admissible at the original data. At other permitted data a common ensemble accounts for the comparison without requiring any mixture to have been physically prepared. No history or global information destruction is inferred.

A counterexample must preserve the exact block premises and signed score and defeat all such common ensembles, or refute the extremal argument. Next ask how much of the obstruction survives a small score deficit, or whether a weaker already available relation than pointwise singleton retention rules out the four-sector exception. Separate the evidence for an actual read from the existence of an admissible representation.
