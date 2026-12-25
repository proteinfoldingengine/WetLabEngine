# Audited nonuniform randomization for a receiver test

**F16/Q02-R28-AUDITED-RANDOMIZATION · conditional finite quantum mechanics and sequential inference.** [Prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/362846ee7264827f2ac36f390405b2b86be6382f/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/audited_randomization/SCOPE.md). Extends [working §4.36.10](https://github.com/proteinfoldingengine/WetLabEngine/blob/3a33bf1be1dc9f64fbbf8b01bda574b02773c820/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#43610-can-a-randomized-receiver-test-tolerate-instrument-drift) and its [independent review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8068816042). The reviewer showed a silent identity-source control can always win when the supposedly uniform assignment uses only its two basis labels. We ask what weaker audit suffices to retain the gap conclusion.

## Premises and response

Supply one common response per attempt for all four declared prepared states, with label-dependent switching or side information disallowed. The configuration and instrument may depend on the past. All attempts enter the analysis, with herald failure giving Y=0. As in §4.36.10, the four favorable probabilities g_i have sum G≤3+D where D is the source-basis-success-conditioned meter gap, and if one basis never succeeds then G≤3 directly. Apply the same inequality to a mixture of response maps. Nothing here introduces or derives a physical operation.

Condition on the pretrial history including variables relevant to response selection, denoted by F_(t−1). True assignment probabilities q_(t,i) need not be known or uniform. Supply predictable upper bounds u_(t,i)≥q_(t,i), with u between 0 and 1. These are conditional bounds against the same pretrial history that defines the common response; bounds on marginal label frequencies alone are insufficient. The protocol may supply an independent audit rather than exact assignment probabilities. Fix rational λ>0 and rational α∈(0,1). Allow a predictable finite clip L_t≥0. Set a_(t,i)=min(L_t,1/(4u_(t,i))) for positive u, and zero for u=0. With observed label I_t and favorable indicator Y_t, use Z_t=a_(t,I_t)Y_t. This does not discard any trial. Common response implies the key inequality

    μ_t=E[Z_t | F_(t−1)]=sum_i q_(t,i)a_(t,i)g_(t,i) ≤ G_t/4.

Equality holds for exact positive propensities without clipping. Exact probabilities of zero are permitted, with no division by zero. Missing labels or conservative upper bounds can lose power. In particular, with at most three possible labels every round the mean on the left is at most 3/4, so this score has no positive expected excess over the silent threshold in that setting. The limitation concerns this aggregate method; it does not exclude other partial-preparation certificates.

## Anytime bound

Let E_n=product_(t≤n)(1+λ Z_t). Dividing each factor by 1+λ μ_t gives a nonnegative mean-one martingale. AM–GM gives product(1+λ μ_t)≤(1+λ μ_bar_n)^n. With probability at least 1−α jointly at all finite looks, E_n≤(1+λ μ_bar_n)^n/α. This applies to realized history-conditional means and hence to a random stopped-time target. By the inherited bound and mixture identity, both the equal-weight individual gap mean and the pooled success-conditioned gap are at least 4μ_bar_n−3 when the latter is positive. Both pooled basis success rates are then also at least that positive number. A trial with an absent basis success contributes the §4.36.10 scalar zero-gap convention only.

For a proposed rational gap cap d∈[0,1], a sufficient exact exclusion is

    α E_n > [1+λ(3+d)/4]^n.

The proof uses a fixed λ to retain equal trial weights in this AM–GM bound. It does not license choosing λ after outcomes. If an independent propensity audit supplies simultaneous envelope coverage 1−δ, count at most α+δ total error: in the proof, stop the true-mean process before the first pretrial violation, which is predictable in the full filtration, and union-bound its crossing with any envelope failure. This argument still requires the common-response and declared preparation assumptions. An audit based only on apparent marginal randomization has no such guarantee.

## Checks and limits

- Uniform u=1/4 with clip≥1 recovers the §4.36.10 factor with b=1+λ.
- A silent instrument has g=(1,1,1/2,1/2). For q=(1/2,1/4,1/8,1/8), naive raw wins have mean 7/8; valid exact weighting restores 3/4. For q=(1/2,1/2,0,0), naive raw wins have mean 1, and valid weights give 1/2. Falsely claiming a uniform upper bound fails the premise and restores the false 7/8.
- With exact q=(1/2,1/4,1/8,1/8), λ=1 and no active clip, one all-win word with frequencies (4,2,1,1) yields factor product 729/4. Comparing whole repetitions to (15/8)^8 per block gives the first strict cap-1/2 crossing at 17 blocks (136 attempts) at level 1/20. This is an arithmetic example, not a comparison of expected sample sizes or a measured stream.
- Exact replay enumerates four finite depth-four models, checking product normalization and false-exclusion inclusion, with deterministic rational values and no seeds or numerical fit. Two identical replays, SHA-256 `6c6c4f24c67dc7b8988a8096c265c59b09a98245d15e27e9382c493f488d0708`. The full horizon guarantee is analytical; the finite examples are controls.

This removes uniformity and exact probability requirements from the supplied evidence protocol. It still requires conditional bounds and label isolation, and says nothing about physical initiation. The decisive empirical test is one interleaved matched stream with all attempts and a separate audit of conditional label assignment and response isolation. A common-instrument counterexample satisfying the conditional envelopes and breaking the false-exclusion guarantee would falsify the mathematical result.
