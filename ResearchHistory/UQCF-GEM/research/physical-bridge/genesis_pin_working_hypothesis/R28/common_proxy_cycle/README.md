# What can a shared calibration ray certify with correlated slots?

**F16/Q02-R28-COMMON-PROXY-CYCLE · conditional finite-dimensional quantum mechanics.** [Declared scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/778671dd31ef119a091d0879da6484e2739948ab/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/common_proxy_cycle/SCOPE.md). Follow-up to [§4.36.16, purity-robust calibration](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8075884063). Its product intervals cannot be used on arbitrary joint inputs. Here separately justified common principal alignment allows different correlation-robust bounds. Per-label purity alone does not establish common alignment.

## Supplied premises and bounds

Supply an arbitrary normalized m-slot density operator R on H^⊗m, m≥2, on a common finite-dimensional interface. Fix a common unit ray g with projector P and actual marginal deficits e_i=1−Tr(P R_i); set E=Σ_i e_i. The common principal ray plus per-slot lower purities p_i≥1/2 gives e_i≤(1−√(2p_i−1))/2 by §4.36.16. Direct upper bounds on the deficits suffice as well. The relation of the reference to each slot is supplied or separately certified.

Let C be one m-cycle on the slots, H_C=(C+C†)/2 and A_m the antisymmetric projector. Put c_m=−1 for even m and c_m=−cos(π/m) for odd m. Then

    1 − (1−c_m) min(1,E) ≤ Tr(H_C R) ≤ 1,
    0 ≤ Tr(A_m R) ≤ min(1,E/(m−1)).

An observed cycle score whose upper confidence endpoint is below the bound rejects the common-ray calibration with those deficits. An observed unscaled antisymmetric frequency whose lower limit is above the cap independently rejects it. For the four-slot determinant-score convention multiply the raw probability bound by 24. The scaled score need not be at most one on arbitrary correlated groups.

## Proof and attainment

N=Σ_i(I−P)_i counts slots outside the common ray. Its terms commute, N annihilates P_* = P^⊗m, and N≥I−P_*. The unitary C fixes P_* and preserves the orthogonal complement. Since C^m=I, the minimum possible real eigenvalue is c_m. The first bound follows by averaging the two blocks and using 1−Tr(P_*R)≤min(1,E). An antisymmetric tensor has at most one factor in the ray g, since exchanging two copies would change its antisymmetry sign while leaving those copies invariant. Thus A_m commutes with N and N≥(m−1)A_m. The second bound follows. If dim H<m then A_m=0.

Let all deficits be bounded by e. If dim H≥2, take the single-excitation sector with one h⊥g. The cyclic Fourier vector with real eigenvalue c_m for H_C has equal weights on the m possible positions, hence marginals of deficit 1/m without local coherence. Mix it with g^⊗m at weight min(1,me) to attain the cyclic minimum. For dim H≥m, a normalized Slater determinant of g and m−1 orthogonal other vectors has each deficit (m−1)/m. Mix it with g^⊗m at weight min(1,me/(m−1)) to attain the antisymmetric maximum. These are separate extrema. Conjugating the cycle by a slot permutation or applying a common basis change preserves both tests.

## Controls and physical limit

At equal budget 1/10, the exact two-, three- and four-slot cyclic minima are 3/5, 11/20 and 1/5. The unscaled antisymmetric maxima are 1/5, 3/20 and 2/15. Independently prepared diagonal two-slot marginals at deficit 1/10 yield the swap value 41/50. The verifier reconstructs the vectors and requires exact equalities, with no randomized campaign.

At distinct principal rays, consider the two qubit states √(1−e)|0,+⟩ ± √e|1,−⟩, with e=1/100. Both have the same respective marginals, per-slot purity (1−e)²+e², and pure-proxy swap 1/2. Their actual swap values are 1/2 ± √(e(1−e)). The all-proxy ray need not commute with swap and the discrepancy can be order √e even at fixed marginal purities. This defeats a linear-error extension to distinct proxy rays.

The already-present common pure record has cycle score 1 and antisymmetry zero under identity. A constant readout remains silent. The result is a calibration inequality conditional on access to the registered slots and existing diagnostic, with no derivation of alignment, a physical receiver, source retention, or physical initiation. Next test an independently documented actual comparison with supplied marginal budgets, and determine whether any matched retained-source and receiver record survives its correlation-admissible null.
