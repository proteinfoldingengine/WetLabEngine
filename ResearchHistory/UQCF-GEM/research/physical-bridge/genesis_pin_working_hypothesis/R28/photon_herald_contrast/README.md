# When the atomic herald enriches the outgoing single-photon population

**F16/Q02-R28-PHOTON-HERALD-CONTRAST · conditional probability theorem and source audit.** [Prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/commit/358dfc9695b658a5370b227ff36685fb5bda8c0c). [Prior §4.36.18 packet](https://github.com/proteinfoldingengine/WetLabEngine/commit/529b97cfb6cc2f7786ab03a8b059e63038ed84fa).

The prior result bounds how often the herald and one outgoing photon coexist. This result asks whether an experiment matching the reported summaries can make the single-photon fraction the same with and without the herald. The mathematical answer depends on whether the outgoing comparison shares a detector response across the two herald classes.

## Setup and sharp bound

Use one population of attempted pulses, with binary atomic herald H and nonnegative integer outgoing occupation N in a specified mode. Supply h=P(H), q=P(H|C), conditional mean μ=E[N|H] and factorial moment ν=E[N(N−1)|H]. C is either the ideal nonvacuum indicator or a calibrated outgoing event. Assume 0<h≤q≤1, 0≤ν≤μ≤1, μ>0 and P(C)>0. Define

    k = h(1−q) / ((1−h)q) = P(C|¬H)/P(C|H),  with h<1, 0≤k≤1.

For both herald classes, let P(C|N=n,H)=P(C|N=n,¬H)=a r_n on the respective supports. Require a>0, r_0=0, r_1=1, 0≤a r_n≤1, r_n≤n, and 1≤r_2≤2. The ideal event has a=1 and r_n=1 for n≥1. Independent uniform loss at efficiency η>0 before an ideal threshold gives a=η and r_n=[1−(1−η)^n]/η. The theorem also allows non-binomial responses under the stated inequalities.

Then the sharp difference is

    Δ = P(N=1|H) − P(N=1|¬H)
      ≥ μ − ν − k [μ − (2−r_2)ν/2].

Write p_n=P(N=n|H). The non-heralded single-photon probability is bounded by its whole normalized click expectation, since r_1=1 and r_n≥0. Bayes gives that expectation as k Σ r_n p_n. Consequently

    Δ ≥ p_1 − k Σ r_n p_n
       = (1−k)μ − Σ_{n≥2} [(1−k)n+k r_n] p_n.

Dividing the coefficient by n(n−1) puts the n=2 ratio at 1−k+k r_2/2 ≥1/2. Every n≥3 ratio is at most 1/(n−1)≤1/2. Substitution of the factorial moment proves the bound. It is attained with heralded masses (1−μ+ν/2, μ−ν, ν/2) on 0,1,2, and non-heralded masses (1−b,b) on 0,1, with b=k[μ−(2−r_2)ν/2]. In the stated domain all masses are nonnegative and b≤1. Because μ>0, r_2≥1, this equality model has P(C)>0. Direct recomputation recovers h, q, μ and ν. The same population can be represented as a diagonal joint quantum state on herald and number registers. Thus the result fixes a statistical contrast within the assumptions and does not select a history, invoke an operation or require a supplied receiver interaction.

For the entire detector class, the uniform sharp floor is μ−ν−kμ, attained for an admissible response with r_2=2 (for example a=1/2 and r_n=min(n,2)). For uniform-loss threshold models alone, it is an infimum as η→0 from above when kν>0. The ideal nonvacuum floor is μ−ν−k(μ−ν/2). At ν=0, both become (1−k)μ. At q=h, an independent number distribution meets the data and silence cannot be ruled out. The theorem is one-sided: where the bound is nonpositive it does not certify positive enrichment.

## Primary data and physical boundary

[Niemietz et al., Fig. 3 and Methods](https://doi.org/10.1038/s41586-021-03290-z) describe the blue series q as the atomic-herald probability conditional on successful outgoing reflection (nonvacuum) and report dark-count sensitivity at small input. The blue, green, mean and second-order-correlation series occupy distinct columns in the [author dataset](https://doi.org/10.5281/zenodo.4381767). The publicly archived plotted row 0.202 from Figure3_data.csv gives h=0.150, q=0.771, μ=0.561 and g^(2)(0)=0.086. Set ν=g^(2)(0) μ² only under the calibrated same-population moment interpretation. The [prior raw-source receipt](https://github.com/proteinfoldingengine/WetLabEngine/commit/17aa63a35f1bc510d96d4de230716f362fc99e53) checked the marked public CSV row and bytes. The nominal input mean selects the row; no bound on unconditional output energy or photon-count passivity is used.

Under the ideal nonvacuum meaning, the central values imply a sharp difference of approximately 0.50524 (50.52 percentage points) in single-photon fraction between heralded and unheralded groups. Under a common zero-background sublinear calibrated response, the sharp uniform floor is about 0.50453. These are conditional central-value certificates, not uncertainty intervals. The public row does not independently establish that Fig. 3a and 3b have aligned attempt populations, the same detector response across herald classes, and the requisite calibration. Do not substitute an uncorrected click with unequal or unknown backgrounds. A common background d with additive form d+a r_n would strengthen the common-response lower bound by (1−k)d/a when moments and feasibility are otherwise unchanged. Class-dependent background or efficiency requires new calibration. None of this establishes that the outgoing photon is the same carrier, phase or polarization retention in these matched groups, globally preserved information, a consuming receiver, or physical initiation.

## Rejecting controls and next test

- With the very same number law in both classes, let the reported outgoing-event response in the non-heralded class be k times the heralded response. It reproduces h, q, μ and ν with Δ=0. The control changes only conditional detector response and shows why one cannot infer unconditional optical enrichment from the public row alone.
- With ν unmeasured, support 0 and 2 in the heralded group matches μ with no one-photon mass, while a Bernoulli non-heralded group still reproduces q for the ideal outgoing event. With q unmeasured, the two groups can be identical at the frozen μ and ν.
- The extremizing endpoint law also has a static diagonal preparation. Any interpretation as a native trigger would need to exclude this control independently.

Strongest next test: obtain outcome-level attempted pulses or a provenance-backed calibration relating Fig. 3a and 3b, by preparation and herald class. Check the outgoing detector response and dark counts in both groups; then ask whether an existing, independently identified downstream response consumes the difference.
