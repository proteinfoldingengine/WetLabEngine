# Does the full receiver contrast spectrum distinguish relative rank loss?

**F16/Q02-R28-RECEIVER-CONTRAST-SPECTRUM · exact conditional theorem and control · prospective scope e2d6e7e56d4ac114071521cfc3e7388bd2e584c9 · 24 December 2026 UTC.**

In the matched six-slot triplet, the entire signed contrast range over the possible rank-one pointer diagnostics is identical for a rank-equal completion with a silent direction and two rank-loss completions with no silent direction. Even when both prior responses are positive for every pointer direction, their difference vanishes in an exact direction. A requirement of response is not a requirement of prior differentiation, much less an actual physical event.

## Framework, question and premises

Use standard finite quantum mechanics and the inherited calibrated six-row coefficient model and original 27D effects, not a new interaction. The rows A=A0,R,U,C=A3,V,S are 3 by 2 weighted matrices; a=9/14, b=5/14, D=diag(a,b), W=sqrt(D), X interchanges the two logical basis vectors. The actual priors are B0=D−sqrt(3) X/7 and B1=D−3X/7; both are positive definite (ab=45/196, and subtracting respectively 3/49 or 9/49 from ab leaves a positive determinant). The 30 actual comparisons, seven scalar stocks, full signed K, weighted Gram, second null and full six-row independence are tested against the inherited matched triplet, with fixed other five rows and identical seven full stock matrices. Neither rank loss nor any new diagnostic direction is selected.

For the original diagnostic formula generalized only as a static directional comparison, let n be an arbitrary unit pointer vector in C^3 and define the same J_B(n) as inherited.py, using the unweighted coefficients A W^-1,R W^-1,U W^-1. The direction need not be an actual physical event or part of the original calibration. The question is whether the *whole possible signed difference* separates the two geometric strata. It does not.

## Exact spectral theorem (restricted subclass)

For w=(1,22,1) and L=(A,R,U), write
J_B(n)=(17/2592) n† [sum_i w_i L_i W^-1 B W^-1 L_i†] n.
Since W^-1 X W^-1 = X/sqrt(ab), put
C_X=A X A†+22 R X R†+U X U†,
κ=17(3−sqrt(3))/(18144 sqrt(ab)) > 0.
Then J_B1(n)−J_B0(n)=−κ n† C_X n exactly.

Assume only Tr(X A†A)=0 and R X R†=U X U†=0, as in the inherited matched triplet (each spectator occupies one logical column). If rank A=2 and P=A†A, then C_X=A X A† has rank 2: A is injective, A† is surjective and X invertible. The two nonzero eigenvalues, including multiplicities, coincide with those of X P (by the AB/BA nonzero-spectrum identity, or restriction to ran A in the basis given by its columns). They sum to Tr(XP)=0 and have product det(XP)=−det P. The Hermitian spectrum is thus {−sqrt(det P),0,+sqrt(det P)} in dimension 3. Consequently the exact entire static signed range is [−κ sqrt(det P),+κ sqrt(det P)]; endpoints are attained by eigenvectors and every intermediate value by a unit superposition of the two orthogonal extremal eigenvectors. The kernel is ker A†. For rank A≤1 the same trace constraint and rank≤1 imply C_X=0, so the range collapses to {0}. This is a rank and stock theorem, not a new physical law.

Independently, for either positive definite B and strictly positive weights, J_B(n)=0 iff n is orthogonal to the column spans of A,R,U. Indeed it is a positive sum of squared norms with the positive definite matrix W^-1 B W^-1. Thus both priors vanish on precisely the same null subspace, which depends on the three-row joint span, not on the spectrum of C_X. If their columns span C^3 then both rates are positive at every n, although the signed contrast still vanishes on ker C_X and generally on other balanced superpositions.

## Concrete inherited triplet

Use the exact rows of [TRIPLET.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/58002e7cd10479072f628887a8c26919b84fe554/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/intrinsic_relative_rank/TRIPLET.md), reviewed in [8034912085](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8034912085). All three have det P=98415/3389281 and the squared contrast radius 289(2−sqrt(3))/433827968. The rank-equal case has span dimension 2, kernel z, and J0=J1=0 there. The rank-loss cases have span dimension 3, so neither rate can vanish at any unit direction. In each rank-loss case the first row has support in span{z,x−εku}, where k²=243/20 and ε=±1. The orthogonal unit vector n=(εkx+u)/sqrt(1+k²) annihilates A† and therefore C_X. R and U are the unchanged single-column rows sqrt(a)x e_x and (9/10)sqrt(a)u e_x. Thus at n both rates equal
(17/2592) a (22k²+81/100)/(1+k²) = 50643/589120 > 0,
with exactly zero signed difference. At the original z diagnostic the two loss cases retain their opposite strict orderings, and the rank-equal case remains silent. All three have the same whole directional contrast interval. The calibrated identity rows have C_X=0, yet positive J0=J1 for every unit n.

The exact replay uses independent Hermitian spectral projectors Q±=(C_X²/det P ± C_X/sqrt(det P))/2, Q0=I−C_X²/det P, verifies their ranks through idempotence/Hermiticity/trace, and tests the contrast endpoints by traces against the projectors. It reuses and executes the frozen original triplet audit for all 30 comparisons, full stocks, K, Gram, ranks and original response values. It tests simultaneous complex pointer-coordinate permutation and simultaneous logical label/stock/prior permutation. The latter is not a change in which prior is physically selected. Two algebraic premise-removal controls (not calibrated completions) show removing the trace stock can shift the eigenvalue sum, and allowing spectator contrast can make C_X full rank. The original first author assertion failed because the predicted kernel rate mistakenly omitted a; the correction and original output are preserved. No randomized search, no numerical campaign.

## Limit and next test

The distinction is mathematical: a nonzero possible contrast spectrum is fixed by an existing logical stock in this subclass but does not distinguish the geometry of rank loss, force any available receiver to use its nonzero eigenline, or guarantee a prior-dependent consequence even when a response cannot vanish. This does not claim the class covers every physical relationship or that orientation-free optimization is an operation. Neither the spectrum nor the positive response is an actual observed or initiated event. The stronger §5.6.80.5.2 results on which extra values force relative rank loss are a separate investigation; no cross-version independent endorsement here. Next test: can an independently inherited occurrence carry a relationship that excludes the balanced set n†C_X n=0, without prescribing a diagnostic or new coupling? Failure to identify that premise leaves native occurrence open.
