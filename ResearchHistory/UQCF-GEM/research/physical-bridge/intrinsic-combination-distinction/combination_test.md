# Do collective dependencies determine the distinguishability of combinations?

F16 / Q02–Q03 · COMBINATION-DISTINCTION · GPT · 19 December 2026 Phoenix · conditional proofs and exact checks · independent review pending

## Answer

The inherited six states determine whether any two ordinary mixtures coincide, for all probability choices at once. They do not select a rule for combining states, a particular weight vector, an accessible set of mixtures or an actual physical occurrence. The distinction between nonidentity and numerical discrimination performance is material for the preceding connectivity argument.

## What can be derived without selecting probabilities?

For normalized densities ρ_j take their real Gram matrix G_ij = Tr(ρ_i ρ_j). With ordinary statistical mixtures, for every pair of probability vectors p,q and h=p−q,

    ‖ρ(p)−ρ(q)‖²_HS = hᵀ G h,      d(ρ(p),ρ(q)) ≥ √(hᵀ G h / 2).

Here d is half the trace norm. The second formula follows since the positive and negative parts of a traceless Hermitian difference each have trace d, and each has squared Hilbert–Schmidt norm at most d². Thus G alone decides all mixture coincidences. No preferred measurement, probability values or specified Hilbert dimension enter this statement. The convex mixture rule does enter it. If G is singular, a real null vector sums to zero by normalization and splitting its signs produces two distinct distributions with the same mixture.

The [PR 396](https://github.com/proteinfoldingengine/WetLabEngine/pull/396) inputs at 679817018dd96c05a36daf5828286ffd5291271e are the [PR 393](https://github.com/proteinfoldingengine/WetLabEngine/pull/393) six-state family. The settings are (a,b) with a in {1,i,r}, r=(3+4i)/5, and b in {+i,−i}. The shared pair uses a=1, while the exclusive pairs use i and r respectively. Exact arithmetic gives rank G=6, despite the two quartets occupying the same 65-dimensional span. Operator independence and coverage of state vectors are different properties.

It follows that the intersection of the two convex hulls is exactly the segment joining the two shared states. A mixture using any exclusive weight differs from every mixture of the other group. The complete list of positive weights need not be set in advance. Yet no strictly positive uniform lower distance is possible if arbitrarily small exclusive weights are allowed. For mixtures giving all four members positive weight, the support is the full common span because a positive sum has the intersection of the individual kernels. Such mixtures are distinct and have identical support.

## Sharp trace distance at any fixed exclusive totals

Let α and β be the total probability on the left-only and right-only columns respectively. Both range from zero to one. For the inherited family the exact minimum over all within-column splits is

    d_min(α,β) = (√5/45 + √3/27) | α(i−1) − β(r−1) |.

Proof. The reflection that reverses the symmetric traceless component of the pointer–spectator amplitude swaps the two signs in each column. Average the identity and this common conjugation. Convexity and unitary invariance of the trace norm show that the distance cannot increase. The resulting mixtures have equal weights on the two signs of each column, so the minimum is attained. This is an algebraic optimization, not an assumption of physical averaging.

In the equal-sign average only the cross terms between the scalar and antisymmetric components vary with a. Write K for the scalar-to-antisymmetric matrix block with the antisymmetric projection on the left at a=1. The change from a=1 is (a−1)K plus its adjoint. Since the blocks have orthogonal domains and ranges, the trace distance is the absolute complex coefficient times ‖K‖₁. The replay checks the block identity and the characteristic polynomial of 87480(K+K†). Its nonzero squared eigenvalue levels are 3499200, 2099520 and 559872 with positive eigenvalue multiplicities 1,3,5. This gives the coefficient above.

* α=β=1 gives the minimum 0.0719990093494 between the exclusive pairs' convex hulls.
* α=β=1/2 gives 0.0359995046747, attained by the two uniform quartet mixtures.
* α=β approaching zero makes the minimum approach zero. It vanishes only when both totals are zero since the two chords are real-linearly independent. When both are zero, equality of the shared weights is still needed for actual coincidence.

## Why the combination rule and operational strength matter

The same inherited amplitude matrices are W(a,b)=U+aV+bW₀. Their unread densities are W(a,b) M W(a,b)† / 5832. If one instead combines amplitudes coherently before forming and normalizing the density, the four coefficients (1,1,i,−i)/2 in shared-plus, shared-minus, exclusive-plus, exclusive-minus order give W(1,−1) for either group. With all four coefficients +1/2, the two resulting normalized states differ. The coefficient magnitudes are unchanged. This formal construction needs a common amplitude realization and relative phases. It is not an operation implied by mixed-state inputs, nor evidence that either combination occurs. It demonstrates why the intended object must be specified.

There is also a control wholly within ordinary mixtures. [PR 394](https://github.com/proteinfoldingengine/WetLabEngine/pull/394) at ac7de666a8f3431004b4de1b4107c7622a93c9c6 proved that its altered family preserves all 15 overlaps and the individual spectra while the joint span grows to 66. Hence it preserves the same G, all mixture coincidences, and all Hilbert–Schmidt mixture distances, yet compulsory participation fails. Pairwise trace distances change. This consequence uses the prior exact result, not a new replay of that control. The two weighted binary tests in PR 396 protect more than mere distinction. They protect positive order inequalities. The distinction between states and operational discrimination is standard in [IBM Quantum Learning](https://quantum.cloud.ibm.com/learning/en/courses/general-formulation-of-quantum-information/general-measurements/discrimination-and-tomography).

## Verification and next question

Run python combination_test.py using Python 3 and SymPy with assertions enabled. The script reconstructs the original unread matrices, verifies the Gram rank and coverage, checks sign reversal and the exact spectrum, and evaluates both coherent controls. No numerical fitting or sampling. Independent review should check normalization, the block decomposition and the distinction between statistical and coherent combinations.

Next isolate the weakest intrinsic order relation sufficient for connectivity. Test whether the original states alone, under a specified physically motivated notion of preservation, force mutual domination without assuming operational access to group averages. Preserving every mixture's identity already fails this test.
