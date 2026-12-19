# Creating common support has a recoverability cost

F16 / Q02–Q03 · 19 December 2026 · Conditional proof and exact controls · Independent review pending

## Question and assumptions

Follow-up to [PR 403](https://github.com/proteinfoldingengine/WetLabEngine/pull/403). Consider a finite family of density matrices ρᵢ in finite dimension with zero intersection of their supports. A common quantum channel Φ produces σᵢ. Does a nonzero intersection of output supports require some loss of distinction even if σᵢ−σⱼ = ρᵢ−ρⱼ for every pair? Here “shared” means the same vector belongs to every support. Positive expectation on a vector for every state is weaker.

## A qualitative obstruction independent of priors

A shared output line exists exactly when there is a positive operator C of nonzero trace with C ≤ σᵢ for every i. One direction follows from support containment. For the other, use a unit vector in the intersection and multiply its projector by the smallest positive eigenvalue across the individual states. If a single recovery channel restored all inputs, it would take C to a positive operator of the same trace bounded above by every input. This contradicts zero intersection.

More generally the maximum common weight w = max Tr C over those positive lower bounds cannot decrease under a channel. The feasible set is compact and each feasible C maps to a feasible operator of unchanged trace. Thus any increase rules out exact recovery. These observations do not need the difference constraint, a measurement, priors, or a selected shared direction.

## Quantitative cost for every full-support prior

Let pᵢ > 0 sum to one, let Pᵢ project onto ker ρᵢ, and put δ = λ_min(Σ pᵢ Pᵢ). Zero input intersection implies δ > 0 because the kernel of that sum is the common support. For any recovery channel R, write τᵢ = R(σᵢ). Since τᵢ ≥ R(C),

    Σ pᵢ Tr(Pᵢ τᵢ) ≥ Tr[(Σ pᵢ Pᵢ) R(C)] ≥ δ w.

The same lower bound holds for average trace distance to the originals, since each Pᵢ has zero input probability. This also directly proves a strictly positive error for any attempt at reversal.

In bits, let χ = S(Σ pᵢ ρᵢ) − Σ pᵢ S(ρᵢ) be the Holevo information between the label and system. Then

    χ(input) − χ(output) ≥ −log₂(1 − δ w) > 0.

Proof. Corollary 4.2 of [Junge, Renner, Sutter, Wilde and Winter](https://arxiv.org/pdf/1509.07127#page=16) supplies a common recovery channel for which the loss is at least −2 log₂ Σ pᵢ F(ρᵢ,τᵢ), with root fidelity. By projecting onto the input support versus its kernel, fidelity is at most √(1−Tr(Pᵢ τᵢ)). Jensen's inequality gives the displayed bound. The specialization to δ and w is derived here. No priority claim is made.

The priors quantify the consequence. None is selected to make the sign positive. Holevo information is label–system mutual information. A strict decline does not imply every guessing task worsens.

## Exact-difference example derived from the pair

Use any two distinct nonorthogonal pure qubit states. Their difference D has eigenvalues ±x, 0<x<1. In suitable Pauli coordinates the states are (I ± xX + zZ)/2 with z=√(1−x²). The involution U = D/x and the dephasing basis are determined by the pair up to irrelevant signs and phases. The candidate channel

    Φₜ(A) = (1−t)A + t U A U†

fixes D, hence all normalized mixture differences. The outputs have Z coordinate (1−2t)z and determinant t(1−t)z². Both supports become the entire original plane for every 0<t<1. The occupied span is unchanged. Individual ranks rise from one to two. The common-support dimension jumps from zero to two even as t tends to zero and the Holevo loss tends to zero. No universal positive cost in bits follows from the dimension jump alone. The parameter is a mixing probability. The identity remains possible and no onset law is obtained.

For x=3/5, z=4/5 and t=1/2 the outputs commute in the X basis. Their diagonal entries are (4/5,1/5) and (1/5,4/5). The maximum common weight is 2/5 by summing the smaller diagonal entries, attained by I/5. Equal priors give δ=1/10. The lower bound is 0.058894 bits and the actual loss is 0.190924 bits. Equal-prior optimal guessing stays at 80%. At priors 3/4 and 1/4, the weighted difference has form (I/2 + xX + zZ/2)/2 before and loses its Z term after. The binary optimum (1 + trace norm of the weighted difference)/2 falls from (5+√13)/10 to 4/5. This supplies one concrete operational cost.

## Capacity and correlations

A closed unitary or isometry preserves intersections of support subspaces and cannot do this. A reduced channel need not enlarge the system or its total occupied span. A reversible dilation of a nonisometric channel requires additional degrees of freedom relative to that system. They may already exist. No claim of resource-free physical implementation follows.

A separate control uses ρ± = (I₄ ± x Z⊗X + z I⊗Z)/4 and the equal mixture of identity and conjugation by I⊗X. The two rank-two input supports intersect trivially. Their difference stays fixed and both outputs have full rank. In the two-Kraus isometry the environment is I₂/2 for either label because Tr[(I⊗X)ρ±]=0. Global isometry preserves label information. The chain rule identifies the system loss with conditional mutual information I(label:environment | output). Here neither environmental marginal distinguishes the label, so joint access is essential to recover the missing information.

## Replay and boundary

Run python common_weight_cost.py with Python 3 and SymPy. The text output contains exact matrix checks and rounded entropy values. The quantitative proof applies in finite dimensions with a finite ensemble. The common-weight obstruction uses no exact-difference assumption. No dynamics, preferred channel, conservation law or interaction is derived. A natural next question is which constraints on joint access prevent reversal when the environment alone carries no label distinction.
