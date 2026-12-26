# A sharp optical test for true one-photon polarization distinction

**F16/Q02-R28-PHOTON-SECTOR-POLARIZATION · conditional finite quantum and probability theorem.** [Frozen scope](https://github.com/proteinfoldingengine/WetLabEngine/commit/268237c00ebfe5fa20a0ff5bb2f92877aa7f9610) · [Earlier occupation bound](https://github.com/proteinfoldingengine/WetLabEngine/commit/529b97cfb6cc2f7786ab03a8b059e63038ed84fa) · [Asymmetric count calibration](https://github.com/proteinfoldingengine/WetLabEngine/commit/266c2abee21d3a4044a3e0ad3018af29e0dc32ca).

## Supplied data and claim

For each of two preparations define one matched herald-conditioned pulse population and an outgoing count (N) in the same stated mode boundary. Supply its mean μ and factorial moment ν, with 0≤ν<μ≤1. Let L=μ−ν. On a true one-photon pulse supply a calibrated, polarization-independent probability η>0 of accepting a binary analysis outcome. The positive event conditioned on acceptance is a common quantum effect E on the true single-photon polarization space. Equivalently the restricted two accepted effects together sum to ηI and the positive accepted effect is ηE. Scalar η may differ by preparation. Vacuum acceptance is at most d in [0,1]. Multiphoton acceptance is bounded only by one. The outcome on any accepted non-one-photon event is otherwise arbitrary. Let r be the positive relative frequency among accepted outcomes. Subscripts identify the two sets of constants. These are measurement and matching premises, with no inferred interaction or acquisition.

Each true one-photon positive probability x=Tr(Eρ) lies in the interval

    B = d(1−μ+ν/2)+ν/2
    γ = η L/(η L+B)
    Iγ(r) = [max(0,(r−1+γ)/γ), min(1,r/γ)].

Therefore the trace distance of the two true one-photon polarization states is at least the distance between their two closed intervals. The bound is attainable for a common nontrivial binary projector in a two-dimensional polarization space, with no data supplied on total accepted fractions. For opposite target analyzer labels with observed correct fractions f₀+f₁>1, the sharp lower distance in that projector model is

    max(0, 1 − (1−f₀)/γ₀ − (1−f₁)/γ₁).

## Proof and equality

Write p_n=P(N=n). The indicator inequality gives p₁≥L. At-risk accepted weight is at most d p₀ + P(N≥2). The mean identity yields

    d p₀ + ∑_{n≥2}p_n = d(1−μ)+∑_{n≥2} [1+d(n−1)]p_n.

The ratio of the bracket to n(n−1) is 1/[n(n−1)]+d/n, maximal at n=2. This proves the bound B on accepted weight from other photon numbers. The one-photon accepted weight is ηp₁, so its fraction α among all accepted events satisfies α≥γ. The observed r equals αx+(1−α)z, where z is an unrestricted nuisance probability in [0,1]. Giving less signal weight only enlarges the possible interval, so the extrema occur at α=γ. When γ=1 the interval is the singleton r. The variational characterization of quantum trace distance gives D(ρ₀,ρ₁)≥|Tr[E(ρ₀−ρ₁)]| for the same effect E.

For equality independently choose the occupation law (1−μ+ν/2,L,ν/2) at 0,1,2, vacuum acceptance d and multiphoton acceptance one. Hence α=γ. Take diagonal two-polarization density matrices whose positive probabilities are the nearest points in the two intervals, and set the nuisance output law to match each r. They attain the interval distance and, for an overlap, give identical true polarization states. This is an exact finite-QM endpoint representation. It preserves the possibility of a static description and supplies no onset, receiver mechanism, phase-coherence transfer or retention of the same carrier.

## Controls and source boundary

- Tone down η or increase d until intervals intersect. Arbitrary nuisance responses then hide a genuinely equal one-photon polarization law behind differing observed frequencies. Checking r without its single-photon weight can fail.
- Remove the common analysis effect while keeping all other sectors silent. Let both preparations have identical state I/2, and choose their accepted positive effects to be ηr₀I and ηr₁I, with the respective complementary accepted effects. Even α=1 does not then witness state distinction. This control identifies the role of common measurement, not of equal scalar η.
- Published Niemietz et al. Extended Data Table 1 lists herald-conditioned reconstructed polarization fidelities 0.940 for H and 0.969 for V. Figure 3's archived row at nominal input 0.202 separately gives μ=0.561 and ν=0.086μ². Those fitted fidelities are not supplied as matched raw frequencies in one calibrated analyzer. To expose the required scale only, insert the table numbers as hypothetical opposing f₀,f₁ and the Figure 3 moments in both groups, set d=0 and take common η. In this sensitivity scenario a strictly positive bound requires η>(1−f₀+1−f₁)ν/[2L(f₀+f₁−1)], approximately 0.002537371837. At η=0.1 the conditional lower distance is approximately 0.885935290001. Exact replay reports the fractions. These are not experiment-certified distances or error bars. The source archive verifies the plot schema; it does not itself supply matched per-preparation number moments, vacuum bounds or the one-photon acceptance/effect audit used here.

Strongest falsifier: two matched one-photon states below the interval distance, or a failure of the exact diagonal construction at a feasible endpoint. Next physical test: obtain H- and V-tagged attempted outcomes in the same setting, calibrate vacuum and the one-photon analyzer, and independently verify number moments per preparation before testing a later consumer. [Journal paper and Extended Data Table 1](https://doi.org/10.1038/s41586-021-03290-z) · [Authors' plotted source archive](https://doi.org/10.5281/zenodo.4381767) · [Verified figure schema](https://github.com/proteinfoldingengine/WetLabEngine/commit/8d70c1a11f54e7ca205091b034af5b494aa65645).
