# Where is the distinction when one part sees identical states?

F16 · proposed Q01-R27-HIDDEN-PAIRS · 19 December 2026 MST · [coordination](https://github.com/proteinfoldingengine/WetLabEngine/pull/284) · conditional mathematics · independent scientific review pending

**No new event is required.** But in the archived 14-loss case a distinction hidden in one part must already be present in the other. One of the two hidden pairs retains its full input trace distance there. The other retains strictly less than its full distance, but at least a fraction 0.54663518. The lower bound is sharp to the digits indicated below.

## Without the archived constraints

Take the normalized vectors (|00⟩ + |11⟩)/√2 and (|00⟩ + exp(iθ)|11⟩)/√2. Both individual marginals are I/2 for every θ. The global trace distance is |sin(θ/2)|. Thus even nonorthogonal pure alternatives can differ entirely in correlations at any specified nonzero distance up to one. A common local description cannot distinguish equal density operators by itself. The example uses two factors to exhibit possibility. The premise of local identity already presumes a restriction. No particular physical receiver or operation is entailed.

## Which additional conditions matter?

Keep the [archived quartet and its three intersection rays](OVERLAP_COST.md), using half trace norm as distance. Let any common isometry give complementary descriptions N and E. Exactly 14 of the 21 distances decrease in N and E has a nonconstant output on the four original rays. No actual minimum principle is derived or assumed to operate. We examine the boundary identified by the [previous calculation](COMPATIBILITY.md).

E groups the original rays into two equal pairs. For every one of the 16 allowed preservation patterns, exactly one within-pair edge belongs to the seven preserved edges. Call its plane A and the other pair's plane B. Let their respective E outputs be σ and τ, with σ ≠ τ. In particular, one hidden pair is fully distinguishable **to the original degree**, which is below perfect discrimination.

## The two planes have distinct roles

The real nullspace for the seven preserved edges is two-dimensional. Its identity direction and a unique Hermitian H normalized to expectations 0 on pair A and 1 on pair B span the pullbacks of all E observables. Consequently for all input operators X,

    E(X) = tr(X) σ + tr(HX) (τ−σ).

This follows by evaluating every pulled-back linear functional on the two pairs. H is a coefficient matrix, not a prescribed physical observable. The [verifier](hidden_pairs.py) checks the following identities for all 16 cases, using the earlier modular exclusion of other candidates.

* H compresses to zero on A. Every normalized ray in A has E output σ, including every superposition. The usual pure-code recovery argument in [direction recovery](DIRECTION_RECOVERY.md) gives recovery on A from N.
* The line A ∩ B is the kernel of H. Write m for its unit vector and b for the orthogonal unit direction in B. The compression on B equals γ |b⟩⟨b|. Both original rays of B have squared b component 1/γ. Their diagonal populations in this basis agree.
* H has eigenvalues l < 0, 0, u with u ≥ γ > 1. In particular, the intersection is not supplied independently as a preferred direction.

| Equal pairs seen by E | Patterns | γ |
|---|---:|---:|
| 01 and 23 | 12 | 72/67 |
| 02 and 13 | 2 | 24/23 |
| 03 and 12 | 2 | 9432/847 |

Hence E has no sensitivity to the relative phase within B. It can nonetheless distinguish the two intrinsic directions m and b, with distance γ D(σ,τ). The latter statement concerns mathematical arguments of the same encoding. It does not imply those inputs can be prepared.

## An exact retained-distance formula

Set ρ(x) = σ + x(τ−σ). Then E(|m⟩⟨b|) = 0, while the E states of m and b are ρ(0),ρ(γ). The N states of m and b have orthogonal supports, because the vanishing E cross term says that every pair of their N slices is orthogonal. The difference of the two original B projectors has only off-diagonal entries in the m,b basis. It follows that

    D_N(B pair) / D_input(B pair) = ‖N(|m⟩⟨b|)‖₁ = F(ρ(0),ρ(γ)),

where F is root fidelity. For the first equality the two cross blocks lie between orthogonal supports, so the trace norm of their Hermitian sum is twice the norm of one block. For the second, write the two pure outputs as amplitude matrices M,L with E indexing columns. The N cross block is ML†. Polar decomposition gives the trace norm of √(M†M)√(L†L), which is the stated fidelity since simultaneous transposition preserves it.

## Sharp floor without choosing an output dimension

Both ρ(l) and ρ(u) are states since they arise from eigenvectors of H. Every intervening ρ(x) is their mixture with weights (u−x)/(u−l) and (x−l)/(u−l). Purify these mixtures with common endpoint purifications and orthogonal branch labels. Their overlap lower bounds root fidelity by trace-norm duality. Thus

    F(ρ(0),ρ(γ)) ≥ [√(u(u−γ)) + √((−l)(γ−l))] / (u−l) > 0.

Equality is attainable. Take orthogonal endpoint labels with probabilities from the two effects (uI−H)/(u−l) and (H−lI)/(u−l). Use their square roots in the N output and copy the branch label coherently into both factors. The E output is diagonal and its root fidelity equals the displayed bound. Since the pullback span is exactly I,H, the contrast test preserves precisely the prescribed seven edges. These witnesses prove sharpness. They do not require physical execution.

The smallest value occurs in the two 03 and 12 patterns. Here l,u solve t² − 36t/5 − 3537/80 = 0 and γ = 9432/847. Rational comparisons after squaring certify

    0.54663518 < minimum retained fraction < 0.54663519.

In the other 14 patterns the fraction exceeds 0.95. These are fractions of the particular pair's original distance. They are neither detection probabilities nor the fraction of global information retained.

## Scope and verification

The proof pinpoints a compulsory distinction in a pre-existing description, with no need for a later signal to be produced. The full joint configuration may remain fixed. Applying the result outside the specified geometry, at other loss counts or without a complementary split is unwarranted.

Run hidden_pairs.py with overlap_cost.py in the same directory using Python and SymPy with assertions enabled. The [replay](HIDDEN_PAIRS_REPLAY.txt) lists both pairs, γ, the polynomial for nonzero eigenvalues and decimal floors. The proof and finite checks are author work. Independent scientific review is pending.
