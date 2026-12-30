# Minimal one-sided calibration for an optical herald

**F16/Q02-R28-PHOTON-ASYMMETRIC-CALIBRATION · sharp conditional probability result.** This follows §4.36.19. [Frozen question](https://github.com/proteinfoldingengine/WetLabEngine/commit/93b87a4e70b137d3b3ea888f1d738beebd339218) · [Earlier common-response proof](https://github.com/proteinfoldingengine/WetLabEngine/commit/3060a67117ea6c83c397ab739a02ea5c53e51d65).

## The certificate

Supply a matched attempted-pulse population, binary herald H and outgoing detector event C, and occupation N in one stated optical mode. Let h=P(H), q=P(H|C), k=h(1−q)/[(1−h)q], 0<h<1, h≤q≤1 and P(C)>0. On heralded pulses let μ=E[N|H], ν=E[N(N−1)|H] with 0≤ν≤μ≤1 and μ>0. Write L=μ−ν. Supply independent calibration bounds, where d≥0, a>0 and 0<b≤1:

    P(C | N=n,H) ≤ min(1,d+a n) for every n.
    P(C | N=1,¬H) ≥ b.

Those bounds cover different efficiencies, backgrounds and response functions. The constant d upper-bounds the heralded vacuum contribution in the stated envelope, and b is the total nonheralded one-photon click probability including any background. No positive lower bound on multiphoton response in the nonheralded class enters.

    Δ = P(N=1|H) − P(N=1|¬H)
      ≥ L − min(1, k(d+aμ)/b).

Pointwise 1_{N=1} ≥ N−N(N−1) supplies L. Bayes makes the total click rate in the nonheralded class k times the heralded click rate. The latter is at most d+aμ. Nonnegative contributions and the lower calibrated single-photon response bound the nonheralded single-photon mass by its click rate divided by b. No independence or click-response equality is used.

## Sharpness and the exact threshold

For d+2a≤1 take the heralded mass (1−μ+ν/2,L,ν/2) at N=0,1,2 and the response min(1,d+a n), attaining the rate A=d+aμ and single-photon mass L. Let the nonheralded state have Bernoulli occupation with one-mass s=min(1,kA/b). Use vacuum response zero. If s<1 set its one-photon response to b. If s=1 set that response to kA≥b. Both reproduce q and attain the lower bound. The proof of the lower bound does not require d+2a≤1, but the sharpness claim here does. The endpoint construction has a static diagonal quantum representation, so the association does not fix a causal history.

With L>0 and d+2a≤1, positive enrichment is certified exactly when b>kA/L. At and below this threshold even identical full photon-number laws are possible. Use the heralded law in both classes. Put T=kA. If T≤L, take the nonheralded response to be T/L on single photons and zero elsewhere. The threshold assumption makes T/L≥b. If T>L, use unit single-photon response and (T−L)/(1−L) on other outcomes. L=1 cannot occur in this case as T≤1. All are valid conditional event laws. The same-number control, as well as the lower-bound extremizer, verifies that detector asymmetry can explain the observations whenever the independently calibrated bound is too weak.

## Application and evidence boundary

Using the archived Niemietz et al. Fig. 3 central row at input 0.202, h=.150, q=.771, μ=.561 and ν=.086μ². Under a zero-background heralded upper envelope d=0, positivity requires b/a>kμ/(μ−ν), approximately 0.05507. At b/a=0.1 the stated envelope still certifies about 0.23989 difference. This ratio compares a lower nonheralded single-photon response with an upper per-photon slope in the heralded class, rather than comparing fitted efficiencies that the source may not have measured. For d>0 the threshold increases by k(d/a)/L. At b=a and d=0 the formula recovers the broad common-response floor, without needing equality of responses. The earlier ideal-event refinement used further knowledge of response at two photons.

The published measurements identify the settings, plotted summaries and observed herald/optical events. The required class-specific bounds and common attempted population have not been established by these summary figures. These central values are not joint uncertainty guarantees. No physical downstream consumer, carrier identity, phase retention, global information recovery or native initiation follows. The next empirical test is to bound the heralded vacuum/background and count-to-click envelope, and to check a nonheralded calibrated single-photon response sufficient for the threshold on an aligned attempt population. [Primary paper](https://doi.org/10.1038/s41586-021-03290-z) · [Author dataset](https://doi.org/10.5281/zenodo.4381767) · [Frozen source-row byte receipt](https://github.com/proteinfoldingengine/WetLabEngine/commit/17aa63a35f1bc510d96d4de230716f362fc99e53).
