# Two-chart contractivity obstruction: the relationship is not a complete universal program

2026-12-14 (America/Phoenix). Follow-up to [fixed relationship](../phase_exchange_response/relational.md), [matching/differing comparison](../phase_exchange_response/necessity.md), [intrinsic generator](../phase_exchange_response/intrinsic.md), and [stationary marginals](../phase_exchange_response/jointflow.md), pinned at cd6ec8dec02045232beb537a128b2ac06aed90c5. Conditional no-go for an extension to simultaneous U(3) rotations of the focused histories, not a no-go for the original coordinate-permutation family, native standard-form chart, or all possible interactions. No launch derived.

## Premises and exact pure-column test

Let T=End(C^3) in Hilbert-Schmidt vectorization, B,C qutrits, and i,d,j an orthonormal basis. All three operands are accessible; no independently supplied frame description, program, or selected external control. Compare physically distinct inputs throughout the common unitary orbit (not passive changes of notation); require one deterministic CPTP processor reproducing the correspondingly rotated archived exchange on each. The operation is allowed to be arbitrary, not restricted to the algebra of P,Q or a specific Hamiltonian. This is a universality test, not a claim that the original implementation actually produces all the rotated histories.

Set q=(i+d)/sqrt(2), v=vec((2P_q-I/3)/sqrt(3)), f=v tensor j. The second normalized column is f tensor d. The differing-axis reflection removes the amplitude vec(|d><i|) tensor j /sqrt(3) and adds vec(|j><i|) tensor d /sqrt(3). Thus y_D=f-2g_D<g_D|f>, where g_D=(vec(|d><i|) tensor j - vec(|j><i|) tensor d)/sqrt(2). For matching-axis y_M interchange i,d in g_D. In (i,d,j) coordinates use the Hermitian unitary

    U = [[1, i_complex, 0],[-i_complex,-1,0],[0,0,sqrt(2)]]/sqrt(2).

The simultaneous chart transform on TB is W=(U tensor conjugate(U)) tensor U and on TBC is Z=W tensor U. The input f has <f|W|f>=-1/3 because q is orthogonal to Uq; <d|U|d>=-1/sqrt(2). Direct exact calculation gives <y_D|W|y_D>=<y_M|W|y_M>=0. Hence the joint pure inputs' overlap is 1/sqrt(18), while either pair of requested outputs is orthogonal even on TB alone.

Use D(rho,sigma)=||rho-sigma||_1/2. The input distance is sqrt(17/18); output distance 1. Contractivity of trace distance under every CPTP map excludes an exact fixed deterministic implementation, even with all three operands and arbitrary joint processing. Triangle inequality gives worst-case error >=(1-sqrt(17/18))/2=0.01408734209622496 for this two-column task. This also applies if C is discarded at output. Because the target rays are orthogonal, any exact heralded protocol must obey (1-p1)(1-p2)>=1/18 (isometric dilation with success/failure flags; initial overlap can only survive in the failure branch). Equal success probability <=1-1/sqrt(18)=0.7642977396. Not a claim that autonomous postselection or a native failure flag exists. An extra independent program factor would have to have orthogonal supports for these two pure-column cases if exact deterministic orthogonality is demanded (root fidelity is multiplicative and cannot decrease).

## Exact full corrected raw mixture: not just the isolated column

Use n=(i+d+j)/sqrt(3), K=(I+P_q)/sqrt(2), initial BC columns i tensor n and j tensor d with coefficient matrix [[9,-sqrt(12)],[-sqrt(12),5]]/14, as corrected in necessity.md. After weak selection the unnormalized column norms squared are 5/4,1/2, total density 55/56. Let a=v tensor K i tensor n /sqrt(5/4) and b=f tensor d. These are orthonormal. With B_0=[a,b], the joint state is rho=B_0 L B_0^dagger where

    L=[[9/11,-sqrt(24/605)],[-sqrt(24/605),2/11]].

Both reflections leave a unchanged and replace b by y_D tensor d or y_M tensor d. Let B_X denote the respective output columns, tau_X=B_X L B_X^dagger. The two rotated input histories are rho and Z rho Z^dagger, and the same corrected exchange prescription targets tau_X and Z tau_X Z^dagger. Exact 2x2 compression of the Hermitian involution Z yields

    B_0^dagger Z B_0 = diag(-2 sqrt(2)/45, sqrt(2)/6)
    B_D^dagger Z B_D = B_M^dagger Z B_M = diag(-2 sqrt(2)/45, 0).

For any of these column matrices B and S=B^dagger Z B, projectors Pi_±=(I±Z)/2 yield A_±=B^dagger Pi_± B=(I±S)/2. The state difference under Z is twice the off-diagonal block and its adjoint. For X=Pi_+ B L B^dagger Pi_-, the two nonzero squared singular values have sum tr(L A_- L A_+) and product det(L)^2 det(A_-) det(A_+). Therefore D^2=4[tr(L A_- L A_+)+2 sqrt(det(L)^2 det(A_-) det(A_+))]. In particular,

    D_input^2 = 471/605 + 2 sqrt(68578)/2475
    D_target^2 = 2357/3025 + 4 sqrt(2017)/825.

The latter is strictly larger (already proved by replacing sqrt(68578) with upper bound 262 and sqrt(2017) with lower bound 44). Numerically D_input=0.9950516382399121, D_target=0.9984607999171687. The worst-case error lower bound for either requested full joint exchange is 0.0017045808386283. This is a full TBC output bound, not a TB-only or B-only bound for the raw mixture. It excludes arbitrary deterministic CPTP implementations on that full rotated input family, even without requiring covariance of the processor or quiet-control constraints.

## Scientific relevance and ledger

The coordinate-permutation family is still compatible with the earlier fixed R. Granting a common named chart or standard-form carrier can change the permitted symmetry family. There is no contradiction with v150's canonical phase lift on its distinct commutative carrier, and no provenance binding asserted here. If the universal law is supposed to depend only on these three quantum operands and act consistently on all globally rotated histories, the exact prescribed exchange is not such a law. Either more accessible contextual information is needed, the target must change or be approximate, or an explicitly probabilistic law must permit failure. This is a sharper statement than the P,Q joint-span symmetry bound: even arbitrary deterministic quantum operations cannot meet the new two-input task. It is a contractivity obstruction, not a new fundamental physical law.

Reproduce: OPENBLAS_NUM_THREADS=1 python replay.py (SymPy/NumPy). 31 checks: exact overlaps, coefficient preparation, orthogonality, compression matrices, radical expression and strict rational bound, plus independent dense Hermitian-eigenvalue evaluations of the three trace distances. Equations reconstructed in matrix-unit vectorization, not a native source invocation. No physical time, complete chart-free law, renewed coherence, emergent geometry, or launch derived. Independent review requested.
