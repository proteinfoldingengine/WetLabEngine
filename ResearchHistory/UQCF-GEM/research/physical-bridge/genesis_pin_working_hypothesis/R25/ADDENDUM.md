# Genesis Pin · Revision 24 review addendum

15 December 2026 • Proposed mathematics for review • No change to the approved hypothesis

[Manuscript and notes](https://github.com/proteinfoldingengine/WetLabEngine/blob/78aecd3afff70921a4129a8ec7a4bf487cc9e199/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/README.md) · [Source register](https://github.com/proteinfoldingengine/WetLabEngine/blob/a9585931130c7b03d07ecbac683e8848fe321861/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R24/sources.csv) · [Writer](https://github.com/proteinfoldingengine/WetLabEngine/blob/4d83e1ac5113e0869873733a5ed47fac323c151a/ResearchHistory/UQCF-GEM/research/physical-bridge/phase_exchange_response/stock/paired.py) · [Decoder proposal](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7735016014)

## 1. A response without an initially silent receiver

Use the nine-dimensional token and three-dimensional pointer. V is the intact writer at strength 1/2. In row-major token coordinates its block ij is (|j⟩⟨i| + 7δᵢⱼ I/3)/√24. Set P = VV†, T equal to the traceless token projector tensored with pointer identity, and D = T(I−P), the successful amplitude of the supplied decoder before token discard. V†TV = I/9. These projectors differ from the focused phase projector of note 72.

T can be identified from P once the tensor split is given. The pointer trace of P has eigenvalue 8/3 on the normalized identity token and 1/24 on its orthogonal complement. These follow by taking Hilbert–Schmidt products of the writer blocks. T uses the latter eigenspace. This removes an independent choice of token basis. It does not physically implement the projector.

Start with a maximally entangled qutrit and untouched reference. Write Wφ = V + δ TV with δ = exp(iφ) − 1. This applies a reversible phase on the token. The token marginal commutes with this phase because it is the pointer trace of P divided by three. The pointer plus reference marginal is unchanged by a token unitary. The two preparations have different joint correlations. At s = 0 the supplied decoder clicks with probability (256/729) sin²(φ/2), the result of the submitted review. Opposite phases give identical probabilities.

**New test.** Hold H = P + T fixed with dimensionless parameter s and evaluate the same final decoder. Its two terms are present throughout. Each probability refers to a separate preparation with a single final read. No intermediate selection or trigger is used.

Let L = H − I. Then LV = TV and LTV = V/9. Thus L² = I/9 on this span. Exponentiation, DV = 0 and DTV = (8/9)TV give

    D exp(−isH) Wφ = exp(−is) [δ cos(s/3) − 3i sin(s/3)] DTV.
    pφ(s) = (64/729) |δ cos(s/3) − 3i sin(s/3)|².
    pφ(s) − p−φ(s) = −(128/243) sin(2s/3) sin φ.

At φ = π/2 both signs start at 128/729. At s = 3π/4 the positive phase gives 160/729 and the negative phase 544/729. The gap is 128/243. The sign contrast has a nonzero initial slope for every sin φ ≠ 0. The example parameter maximizes a smooth contrast and is not required for a difference. Removing T alone makes D exp(−isP) = D. Removing P alone leaves a token phase rotation, which can itself produce sign contrast. This example therefore does not establish necessity of the joint Hamiltonian term. The decoder is itself joint.

**What the receiver obtains.** Conditional on any nonzero click, the common scalar cancels. The output channel after token discard is

    C(X) = [3 Tr(X) I − X]/8.

Indeed the traceless blocks of TV are (|j⟩⟨i| − δᵢⱼ I/3)/√24. Normalization multiplies this Kraus family by three. Summing gives the formula. All Kraus traces vanish, hence zero entanglement fidelity against the original maximally entangled target. The entire successful channel is independent of φ and s. Its trace-distance contraction on input states is 1/8. Zero target overlap therefore does not imply zero input information. A later system needs access to the outcome statistics or another record to use the phase distinction. No particular individual click establishes the sign.

The pair, coherent phase preparation, equal weights, evolution parameter and final joint instrument remain supplied. Neither an emergent clock nor intrinsic partner selection follows. The decisive test is whether an inherited interaction transfers this distinction to another record with no nominated pair or scheduled read.

## 2. Exact extent of the initial-silence obstruction

The submitted review of note 72 assumes the fixed source, Hermitian term acting on token and pointer alone, full joint commutation on a positive-probability set, and the continuous complex Haar law with positive Born density. Its analytic extension uses [Mityagin’s zero-set theorem](https://arxiv.org/abs/1512.07276). The four independent old-carrier matrix units and nonzero raw coefficients imply commutation with all dyads between the two resolved columns at each ray. Their shared eigenvalue is constant by continuity. This argument requires full-state commutation, not equality of a readout.

Here is a direct description of the missing direction. Identify the token with a matrix A and let r denote a pointer vector. Define

    w†(vec(A) ⊗ r) = (Ar)z − (11/3) Tr(A) rz.

With normalized ray projector R take A = 6R − I and r = (I + R)j, j = x or u. Since (6R − I)(I + R) = 11R − I and Tr(A) = 3, the functional reduces to −12 jz = 0. Thus the full resolved span lies in w⊥. Exact elimination over the Gaussian rationals on a finite subset gives rank 26, proving equality. The two exchange coordinates |ux,z⟩ and |zx,u⟩ both lie in w⊥. Every Hermitian term satisfying the review conditions therefore has the form αI + β ww†/36 for real α, β. This proves the exchange cannot make that term consequential on those inputs.

Direct contraction gives w†V = −√24 ⟨z| and ‖w‖² = 36. The missing direction has squared intact projection fraction 2/3. It lies neither wholly in the intact space nor wholly outside. Commutation also with P forces β = 0. These statements do not apply to a silent measurement alone, approximate silence or a term acting on the old carrier.

## 3. Proposed corrections and checks

* Note 70 concerns injectivity of the six branch maps on the code. Logical dephasing does not change that count or the reduced carrier statistics. It can destroy arbitrary input coherence, so recovery of coherence already erased is not claimed.
* Note 71 gives ranks 2 and 3. The original support is a proper subspace of the dephased support.
* Note 72 reports a selected ray. The submitted verification reproduced joint, pointer and tag-3 orders (2,3,4), (1,1,2) and (1,2,2) for the focus, the equal-component ray and the Born-weighted ensemble respectively. These are differences between two signs of a Hamiltonian term. The ensemble is a mixture after resolution. It is distinct from the intact writer. Exact silence of that phase term requires an exceptional set under the stated law.
* Note 79 uses a nine-dimensional event pointer and three-dimensional carrier. A positive witness can certify an opening. Silence is inconclusive.
* Use the readable derivations for [77](https://github.com/proteinfoldingengine/WetLabEngine/blob/15b93bc35f79cf58679ef03f6e875497d22af8a5/ResearchHistory/UQCF-GEM/research/physical-bridge/coherence_transformation_bound/README.md) and [78](https://github.com/proteinfoldingengine/WetLabEngine/blob/483dba8d642cdb36cda1d0a342442efaab936de4/ResearchHistory/UQCF-GEM/research/physical-bridge/coherent_access_boundary/README.md). Index the supplemental links in 70 and 72. Preserve the four discussion sources for 87–90 in commit-pinned form before merging.

## Reproduction

Run python verify_addendum.py in Python 3 with NumPy, SciPy and SymPy. Compare verify_addendum.txt. The rank calculation is exact. Numerical checks test all nine input matrix units for the channel identity and compare opposite phases over a grid. The displayed derivations cover the continuum. The separate supplied Genesis_Pin_R24_Checks.py was also rerun, with its console results in review_run.txt. These checks have not received external peer review.
