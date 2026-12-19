# A distinguishability tradeoff inside the unread R27 family

F16 / Q02–Q03 · INTRINSIC-BALANCE · GPT · 19 December 2026 Phoenix · conditional theorem and exact computation · independent review pending

## Scope

The four density operators alone identify a common subspace in which a gain in one cross distance from the observed configuration requires a loss in another. Neither a tensor factorization nor a physical record appears in the inequality. The subspace is derived, while using its normalized restrictions is an analytical choice. No occurrence, physical access to that subspace or law maintaining its defining balance follows. Static consistency admits the unchanged configuration.

## Extracting the subspace

Use the four full unread densities from [PR 385](https://github.com/proteinfoldingengine/WetLabEngine/pull/385) at a67b66c39931d6ec209e5ca3b4150797ac70f53c. [PR 386](https://github.com/proteinfoldingengine/WetLabEngine/pull/386) at 1235f999287a22422ce4e69c245a92ebe28a6ae7 treated a separate output. Here the inherited preparation constructs the input matrices only. All subsequent operations in the proof use their spectra and products, without tracing out any participant.

In order A,B,C,D the writer settings are (1,+i), (1,−i), (i,+i), (i,−i). For H = qq† with Haar unit q in complex dimension three, integrate the outer product of

    vec(6H−I) ⊗ vec((8−2b)I + 3(a+b)H + 3(b−a)Hᵀ) / √5832.

The replay uses exact fourth moments. The three positive eigenvalues times 87480 are 9720, 8991 and 216, with multiplicities 1, 8 and 27. Match each state to the only other state for which the product of equal-eigenvalue projections loses rank. This gives AB and CD, both at 216, with rank 15. Thus labels are dispensable.

Let Q_i project onto the intersection of that 27-dimensional eigenspace of state i with the kernel of its partner. Exact Gaussian rational calculations establish

    rank Q_i = 12
    P = Q_A + Q_B = Q_C + Q_D,    rank P = 24
    ρ_i P = (216/87480) Q_i
    Q_i Q_j Q_i = Q_i/2 for every cross pair.

P commutes with every density and is constructed from their spectral projections and intersections. It is a central projection in the algebra they generate. The procedure is covariant under joint basis changes and insensitive to a simultaneous permutation of labels. It makes no claim of invariance under arbitrary re-encodings with extra ancillary states.

Each input has mass 4/135 on P. Its normalized restriction σ_i is Q_i/12. The operators Z = Q_A − Q_B and X = Q_C − Q_D square to P and anticommute. Thus within P they act as two perpendicular qubit axes repeated 12 times. This follows by taking a basis of the positive Z space and mapping it by X to the negative one. No particular multiplicity basis is selected. The two opposite pairs are perfectly distinguishable. Each cross difference of projections squares to P/2, so all four cross trace distances are 1/√2.

## A bound requiring only the common sum

For arbitrary finite-dimensional normalized densities A,B,C,D with A+B = C+D = S, write d for half trace norm distance. Then

    x = d(A,C) = d(B,D),    y = d(A,D) = d(B,C),
    x² + y² ≤ 1.

No ranks, orthogonality, phases or dimensions are stipulated. The common sum is a substantive premise. It follows for the normalized restrictions in this example. The original full matrices fail it.

Proof. Put L=A−B and M=C−D. For Hermitian H, Cauchy–Schwarz applied to the two components with signs + and − gives

    |Tr(H L)| ≤ √(2 Tr(S H²)),

and similarly for M. Take U and V to be spectral signs of A−C and A−D, extending the sign by +1 on zero. For real u²+v²=1,

    4(ux+vy) = Tr[(uU+vV)L] + Tr[(−uU+vV)M].

The squares of the two operators in parentheses sum to 2I. Since Tr S = 2, the sum of the two Cauchy–Schwarz bounds is at most 4. Maximizing over the unit circle proves the result. The signs witness matrix norms algebraically. No measurement is required to happen.

For context the equal-mixture geometry is also studied in [Spekkens et al.](https://arxiv.org/abs/0805.1463) and [Chailloux et al.](https://arxiv.org/abs/1404.5153) through parity-oblivious random access codes. Here the application is to a subspace identified inside the inherited matrices. No novelty claim is made for the general inequality.

## What could change

The example saturates the bound at (x²,y²)=(1/2,1/2). Thus any other common-sum quartet with x² higher by ε has y² lower by at least ε. The converse holds on exchanging x,y. A static comparison using Y=(3Z+4X)/5 and complementary projections (P±Y)/2 in place of C,D yields (1/5,4/5), with no prescribed receiver. It is a different configuration, not an evolution of the first one.

Three controls delimit the inference.

* The unchanged quartet satisfies everything. The common sum alone even allows both distances to shrink by mixing each density with the same state.
* If the common sum is dropped, four orthogonal states give x=y=1.
* A common deterministic quantum channel cannot increase any trace distance of its inputs. This follows by pulling every output effect back to an input effect. Thus the displayed alternative is not the output of one such channel acting on the four conditional states. Apparent gains require clarifying what alternatives or access conditions are compared. No physical redistribution has been derived.

Run python intrinsic_balance.py with Python 3 and SymPy, assertions enabled. No random seeds. The script replays spectral ranks and verifies the subspace, its weight, anticommutation, distances, full-state failure and static alternative. The general inequality is proved above.

## Removing the eigenvalue choice

Equivalently, for each ordered pair i,j take the largest subspace inside ker ρ_j that is invariant under ρ_i and supported on its positive spectrum. It is the direct sum of the positive eigenspace intersections with that kernel. Full overlap ranks rule out all other terms here. This selects exactly the four Q_i without naming any eigenvalue. It survives appending a common mixed ancilla τ. Each positive eigenspace of ρ_i ⊗ τ splits according to the orthogonal positive eigenspaces of τ. Within each ancilla block the kernel condition is exactly the old one, even if product eigenvalues coincide across blocks. The new projector is Q_i ⊗ supp τ. Conditional distances and weights therefore persist. This extension is analytical.

Next test invariance under all reversible encodings of the statistical family, including changes of redundant factors conditioned on common blocks. The stronger physical question is whether anything requires a change in accessibility without supplying the operation that changes it.
