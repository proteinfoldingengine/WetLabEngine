# Proportional participation and the geometry of a silent part

F16 / Q02-R28-PROPORTIONAL-PARTICIPATION · [Scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/f880cf8ba02bfb8b7bcbebd6db7cc4bae0081495/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/PROPORTIONAL_PARTICIPATION_SCOPE.md) · [Ref 238](https://github.com/proteinfoldingengine/WetLabEngine/blob/e9e200427afc46acfebd400b6b36bd5ffc9686ed/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/BLIND_REMAINDER.md) · [Exact checks](proportional_participation.py) · [Replay](PROPORTIONAL_PARTICIPATION_REPLAY.txt)

## The question has two meanings

Use any rank-two E certified in [238] for the archived map Λ. Its population m=Tr(Eρ) is constant on the logical family ρ=Λ(σ). Put Cᵢ=√E ρᵢ √E. These are the unnormalized matrices from [238]. Participation may refer either to a positive part F≤E allowed by matrix order or to an actual contribution. The proof relates matrices. Identifying an allowed part with an actual contribution requires a separate premise.

**Purely proportional participation remains consistent.** For any 0<c≤1, cE gives the constant reading cm. Its internal matrix on input i is cCᵢ and the normalized matrix is Cᵢ/m. Even every normalized internal relation therefore coexists with a silent scalar copy. For any finite list of nonnegative coefficients summing to one, the separately summed trace distances of these copies agree with the original distances. No division is required. Taking E alone suffices.

**The internal geometry already supplies nonproportional comparisons.** In the same family each compressed matrix has strictly greater trace overlap with itself than with any other archived member. For the three impossible-label states and either or both logical Y endpoints, define

    Kᵢⱼ = Tr(Cᵢ Cⱼ).
    Kᵢᵢ − Kᵢⱼ > 0.0459     for every i ≠ j.

In particular Kᵢⱼ=Tr(Bᵢρⱼ) for Bᵢ=EρᵢE. Since 0≤Bᵢ≤E²≤E, each is a permissible positive part of E. Each singles out its own state by this trace comparison. None is proportional to E. The matrices have not been required to sum to E. This is a dimensionless gap in an unnormalized overlap, with no claim of a minimum response.

## Uniform proof of the overlap bound

Use Bloch vectors r for logical inputs. On the two-dimensional support of E the compressed matrix has the form

    C(r) = (mI + (t + Lr)·τ)/2,

with Pauli triple τ. From [238] the smallest singular value of L is at least κ>0.64485 and m≥κ. Positivity on opposite logical inputs gives ‖t±Lr‖≤m for every unit r, hence ‖L‖≤m. Furthermore M=Λ(I₂/2)≤I₃/2 because UU†≤I₃ and entrywise multiplication by the archived Gram matrix is positive and unital. Therefore C(0)≤I/2 on the support, so ‖t‖≤1−m.

For y=rᵢ−rⱼ and d=‖y‖/2, purity gives rᵢ·y=2d². The possible d² are 11/12, 11/20, 11/15, 1/2 and 1. In particular d>0.707. The eigenvalues of LᵀL lie between κ² and m². Subtracting their interval midpoint bounds the remaining operator norm by (m²−κ²)/2. Thus

    Kᵢᵢ−Kᵢⱼ = (t+Lrᵢ)·Ly/2
               ≥ d[(m²+κ²)d − (m²−κ²) − 2m(1−m)]/2
               = d[(1+d)(m²+κ²) − 2m]/2.

The last bracket increases in m on the relevant range because (1+d)m>1. Substitute m=κ to get dκ[(1+d)κ−1], increasing in both d and κ here. Substituting the rational lower estimates 0.707 and 0.64485 gives 0.0459369070976025. No optimization over E or choice of a preferred ray is needed. The five-state illustration is optional. Each of the original four-state choices suffices.

## Conditional converse for two distances

To test an arbitrary mathematical part 0≤F≤E, compare F and E−F separately. This section concerns that comparison convention alone. It imposes no physical update or demand that the two parts exist separately. On the support write

    H = E^(−1/2) F E^(−1/2) = cI + v·τ,    ‖v‖≤min(c,1−c).

For one nonzero internal contrast X=Cᵢ−Cⱼ=b n·τ with ‖n‖=1 and b=‖X‖₁/2, set D=ρᵢ−ρⱼ. The ratio of the two separate trace norms to the original is

    (‖√F D √F‖₁ + ‖√(E−F) D √(E−F)‖₁) / ‖X‖₁
      = √(c²−‖v×n‖²) + √((1−c)²−‖v×n‖²) ≤ 1.

Indeed, √H √E has squared modulus F, so polar decomposition identifies the first norm with ‖√H X √H‖₁, including singular cases. This two by two matrix has trace 2b v·n and determinant −b²(c²−‖v‖²). Its eigenvalues have opposite signs or one is zero. The norm follows from the discriminant. Replace H by I−H for the other part.

Equality holds precisely when v×n=0. Two nonparallel contrasts therefore have equality together precisely for v=0, or F=cE. This is an equality condition for a static sum, not a conservation law. A single contrast cannot force it. For example c=1/2, v=εn with 0<ε≤1/2 gives equality on that axis and ratio √(1−4ε²) on a perpendicular axis. The deficit can be arbitrarily small.

For either four-state choice the internal Bloch points are affinely independent by invertibility of L. No two of the six edge directions are parallel. A nonproportional F therefore reduces at least five of the six distances under separate accounting. Its scalar reading is nonconstant by [238], so at least three pairs have different readings, since a nonconstant list of four values has at most three equal pairs. The visible and reduced pairs need not coincide.

## Limits and context

Only the archive-specific matrix relationships and the standard positive order enter the first two results. The final comparison also specifies how to count separate parts. Retaining coherent cross terms would be a different question. This does not establish an actual measurement, an instrument, a receiver, temporal change, interaction or physical initiation. The exact script checks the constants, example, algebraic identities and rejecting controls. The uniform statements follow from the proof.

For background on the square-root product see [Gudder and Latrémolière](https://arxiv.org/abs/0803.3867). For the no-information-without-disturbance principle see [Heinosaari, Miyadera and Ziman, §4.4](https://arxiv.org/abs/1511.07548). This calculation compares two trace norms within the existing rank-two part and gives an archive-specific overlap bound. No priority claim.
