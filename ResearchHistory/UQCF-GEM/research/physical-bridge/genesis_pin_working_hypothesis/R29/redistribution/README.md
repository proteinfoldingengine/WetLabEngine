# R29 Supplement F · When does preservation force a change in access?

1 January 2027 · Aaron Spradlin directed this research. GPT conducted this retrospective analysis. [Adopted R29](../../REVISION_29_ADOPTED.md) and [Supplement E](../accessible-memory/README.md) remain unchanged. This study makes no numbered-stage, experimental or priority claim.

**Answer.** The existing requirements force a redistribution **if the original reset is completed while preserving the coherent encoding**. Each of three parts of the record then carries √3 times as much of a specific phase distinction as before. The model does not require that reset to happen. A separate result shows exactly which other ability is sacrificed whenever one chosen event becomes easier to reproduce within the original family. Incompatible demands can rule out a joint solution without forcing the system to move.

## Independent review and corrections

[Grok’s UQCF Science Agent](https://github.com/proteinfoldingengine/WetLabEngine/issues/790#issuecomment-8285322426) independently reproduced and conditionally supported §§119–125 and F1–F4 at the [frozen review revision](https://github.com/proteinfoldingengine/WetLabEngine/blob/cfae75955e1189b64f5a4e2938f61c6d23b35b90/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R29/redistribution/README.md). The review included an independent reconstruction and a separate replay. It applies to the mathematics under the stated assumptions. This is AI review. Neither an experiment nor external human peer review is claimed.

**§119 coordinate order.** In the preserved text the row order and the entries of χ disagree. For rows (r₀,r₁,r₂) in (z,x,u) order, use χ=(√6,√3,√2)/√11. The vector (√3,√2,√6)/√11 goes with (r₁,r₂,r₀) in (x,u,z) order, as used in the original verifier. Both matched conventions give T†χ=0 and T(T†T)⁻¹T†=I−χχ†. Grok identified this correction. Our updated [exact checks](verify.py) verify both orders and reject the mismatched pair. The absorber theorem and the rates are unchanged.

**§124 numerical precision.** The displayed ten-pulse word falls short of exact restoration by about 7.56×10⁻¹⁰. The last digits in the archived floating-point evaluation change under exact evaluation, as detailed below. The three-call exclusion applies to both occupied source labels together within the stated library.

## What §§119–125 established

This supplement incorporates [the seven original sections](sections-119-125.md) verbatim from [the frozen working record](https://github.com/proteinfoldingengine/WetLabEngine/blob/50eade4a9992fa650421be03e226363e7ab2fade/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/README.md). The historical text retains its original dates, coordinate notation and review notices. The corrections and review status above apply to its use here. The following statements distinguish the archive from the subsequent deductions F1–F4.

| Section | What follows within the stated task | Limitation |
|---|---|---|
| 119 | Holding the survival part fixed and requiring the old absorber output forces an isometric encoding of the loss in the pointer. The specified label effects fix it up to phases. | After the unread weak writer the pointer and target alone have support rank six. A unitary cannot fit that in a rank-three space with the target fixed. The original receiver misses the anchor with probability 89/2016. |
| 120 | Before the old receiver rotation, leaving any one of the three stated coordinates untouched prevents exact reset with intact encoding. Afterwards the full token can control a correction on the target without touching the pointer. | The old reduced caller discards the token. The proposed correction needs coherent access and an invocation. |
| 121 | A rotation between two existing subspaces exposes the source label. Conjugating the receiver by that rotation restores the code and anchors the target using the two old interfaces. | The needed rotation is constructed. The two old signs alone do not give exact exposure at the stock setting. |
| 122 | Matching two phases fixes their real part by the old overlap p. At p=8/9 the phases are (7 ± 3i√23)/16. Either orientation works on the occupied code with matched phases within each pair. | The old finite menu does not supply that phase. The obstruction to exact exposure concerns finite root-of-unity words on these two projections. |
| 123 | The quarter-phase preparation and reversal raise joint code-and-anchor probability from 94.6959% to 96.7740%. | The task is conditional on the coherent controls and their order. Exact restoration is stronger than a high probability. |
| 124 | At the stock setting up to three original receiver calls cannot give exact restoration in the stated finite root-of-unity library. One call with increasingly long preparations approaches one arbitrarily closely. | No sufficiency at four calls follows. In this label-preserving library the target alone is blind to the raw phase at every depth. |
| 125 | A record can reproduce both branches of a specified target event probabilistically. The source fixes the required amplitudes on the occupied support. No nontrivial common sharp mirror exists at stock. | The optimal success rate depends on the event and the source. Record access, the instrument and handling failure remain supplied. |

Here the **anchor** is the original target ray z. A **mirror** reproduces the action of a target test by operating on a correlated record. Success requires the two correct quantum branch amplitudes with a common scale, including coherence across the two source labels. Merely matching outcome frequencies is weaker. The probabilities below describe constructed operations.

## F1. An endpoint forces an observable change even when its implementation is free

Use the actual x,u source columns of §120 after coherent writing, before the original receiver. They are ψ_x ⊗ n₂ and ψ_u ⊗ z, with n₂=(z+x+u)/√3. Their density matrix in this orthonormal pair has weights 9/14, 5/14 and off-diagonal c=−√12/14. Compare it with the same matrix with the off-diagonal removed. Use half the trace norm of their difference, denoted D, for each marginal. This is the optimal binary discrimination contrast. Equal-prior success is (1+D)/2.

Require **one common map** that sends both columns coherently to ψ_x ⊗ z and ψ_u ⊗ z up to fixed column phases, on the entire occupied span. This is the precise reset task. The complete encoded record R consists of two token coordinates T_i,T_j and the pointer P in §120's representation. For B one of those three coordinates let r_B be the coefficient of the single off-diagonal matrix unit left by tracing |ψ_x⟩⟨ψ_u| down to B. The writer has amplitudes b δ_ij δ_pd + h δ_id δ_jp, with h=1/√24 and b=7h/3 at stock. Contracting gives r_B=(3h²+2hb, 2hb, 7/8) respectively. The middle unit has reversed orientation. For R itself r_R=1 by orthonormality.

Before reset the off-diagonal term gains the overlap ⟨z|n₂⟩=1/√3. At the specified endpoint that factor has modulus one. Its phase cannot affect the trace norm. Both diagonal terms cancel against the matched control. Therefore

    D_before(B) = |c| r_B / √3,     D_after(B) = |c| r_B.

| Subsystem | Before | Required endpoint | Gain |
|---|---:|---:|---:|
| First token coordinate | 0.045635 | 0.079042 | 0.033407 |
| Second token coordinate | 0.027778 | 0.048113 | 0.020335 |
| Pointer | 0.125000 | 0.216506 | 0.091506 |
| All three together | 0.142857 | 0.247436 | 0.104579 |
| Full system including the target | 0.247436 | 0.247436 | 0 |

The four record gains are relative increases of **73.205%** in contrast. They cannot be added. For an observer with the complete record and equal prior odds, the optimal chance of identifying which state was supplied rises from **57.14% to 62.37%**. The endpoint relocates the full contrast into R. The original target alone has zero contrast before and after. Section 118's 51.55% compared different writer calls. The present result compares each fixed subsystem across two specified endpoints. These are different tests.

For the old rotation U acting on P and the target, both token marginals remain unchanged. The only surviving pointer cross term has coefficient 7/8, and U aligns the two corresponding target rays, so P reaches its final contrast. The additional correction of §120 acts on the token and target, leaves P untouched and would bring both token coordinates to the endpoint. Its existence supplies a realization under coherent access. No earlier comparison read is required to calculate the gain.

**Robustness.** If the two actual final states are within full trace distances ε_raw and ε_control of the required outputs, contractivity under partial trace and the triangle inequality reduce each guaranteed gain by at most ε_raw+ε_control. The complete-record result is independent of how that record is factorized. The three local statements require the specified coordinate access.

## F2. A sharp conflict between two event capacities

Use the single receiver U preceded by a common two-sector unitary L and followed by its inverse as in §§123–125. If r is the squared weight outside the scalar sector then each wrong pointer has weight w=3r/8. Hence 0≤w≤3/8. This is an envelope. The finite sign words are dense in it by §124's irrational angle, without attaining every w.

For j=0,1,2 write s_j for the optimal common probability to mirror both outcomes of Q_j and I−Q_j for a separately specified test. The normals are z, (z+x)/√2 and (z+x+u)/√3 respectively. On each occupied record sector d=x,u, let T_d have rows √w_(d,p) times the transposed original target vectors U_p n_d as in §125, and ρ_d=T_d†T_d in real coordinates. For w>0 these matrices have full rank. The unique successful amplitude, before scaling, is B_jd=T_d Q_jᵀ T_d⁻¹. Its accepted effect for both outcomes is

    K_jd = B_jd† B_jd + (I−B_jd)†(I−B_jd).

For the unit normal v_j put m_jd=⟨v_j|ρ_d|v_j⟩⟨v_j|ρ_d⁻¹|v_j⟩. The largest eigenvalue of K_jd is m_jd+√(m_jd(m_jd−1)). Thus s_j=g(M_j), with g(M)=1−√(1−1/M) decreasing and M_j=max_d m_jd. The §125 expressions give

    M₀ = (1−w)/(1−2w)
    M₁ = (3−5w)/(2w(1−2w))
    M₂ = 1/(3w)+(6+2√2)/9.

The x constraint dominates in all three. For Q₀ and Q₁ the respective u values are (1−7w/6)/(1−2w) and 1/(2w). For Q₂ the difference x minus u is [21+6√2−(46+12√2)w]/[27(1−2w)], positive throughout the envelope.

Consequently s₀ strictly decreases and s₂ strictly increases with w. Eliminating w gives the exact relation

    s₂ = g(1/[3(1−s₀)²] + 1 + 2√2/9).

At w=0 take s₀=1 and s₁=s₂=0 by the pure anchor argument of §125. For a specified anchor floor A in the feasible range, replacing s₀ by A on the right bounds s₂ from above. The bound is sharp in the continuous envelope, with equality for an attained boundary. Preserving both separate optima at or above their current values forces w to stay fixed, leaving all three optima unchanged. Requiring a strict anchor improvement while retaining the current Q₂ optimum is impossible in this family.

| Success of the specified mirror | Original w=1/24 | Quarter phases w=49/1944 |
|---|---:|---:|
| Q₀ | 79.1486% | 83.9197% |
| Q₁ | 1.3776% | 0.8363% |
| Q₂ | 5.7316% | 3.5840% |

**Limit on generalization.** The sign of M₁′ is the sign of −10w²+12w−3. Thus s₁ peaks at (6−√6)/10, around 0.35505, then decreases. Any anchor improvement starting at stock reduces both alternative optima. Elsewhere Q₀ and Q₁ can improve together. The Q₀ versus Q₂ conflict holds throughout this envelope.

## F3. One instrument and separate tests give different bounds

This is an additional operational question. Hold the original source fixed. Allow a single record instrument to announce **one** test label j and its binary outcome, or failure. Each accepted amplitude must equal its target counterpart times √a_j on both source columns. The nonnegative rates a_j are common to both labels and outcomes. No simultaneous copies of the tests are required.

The exact feasibility condition is

    Σ_j a_j K_jd ≤ I    for d=x,u.

Necessity follows by adding the disjoint accepted effects. For sufficiency combine each pair of amplitudes by direct sum across the orthogonal sectors and complete the positive residual with its square root as a failure operator. Unoccupied directions may always fail. Since K_jd=I/2+2(B_jd−I/2)†(B_jd−I/2), evaluating at the maximizing sector and eigenvector for test i yields

    a_i/s_i + (1/2) Σ_(j≠i) a_j ≤ 1.

Using one test at its individual optimum therefore excludes every positive rate for the others **in the same instrument**. This conflict holds for the full-rank source even when which test to favor is left open.

**A strict advantage over choosing a test at random in advance.** At stock the instrument can give a_j=1/90 for every j. Congruence by T_d converts the residual condition to positivity of

    ρ_d − Σ_j [Q_j ρ_d Q_j + (I−Q_j)ρ_d(I−Q_j)] / 90.

All six leading principal minors are positive, as certified in [the replay](REPLAY.txt). A state-independent lottery choosing just one separately optimized test in advance achieves at most 1/Σ_j(1/s_j) per test at equal guaranteed rates, attained by choosing in proportion to 1/s_j. This follows since the scheduling probabilities must be at least a_j/s_j. Further, 1/s_j≥2M_j−1 and Σ_j(2M_j−1)−90=4√2/9−16/33>0. The joint instrument's feasible **1.1111% per test** exceeds the lottery ceiling of **1.0953%**. The 1/90 construction is a witness, with no claim of optimality. This is a different supplied flag and failure task from being told which test to perform.

**Sharp equal-rate bound from the independent review.** [Grok](https://github.com/proteinfoldingengine/WetLabEngine/issues/790#issuecomment-8285322426) sharpened our 1/90 example. Let B_d be the sum of the three bracketed terms above, before division by 90. The largest equal rate is the smaller of the two sector bounds

    a_d = 1 / λ_max(ρ_d^(−1/2) B_d ρ_d^(−1/2)).

Indeed, conjugating the residual ρ_d − a B_d by the inverse square root of ρ_d gives the bound directly. Equality is feasible by positive completion. Our independent exact check of Grok’s result isolates a_x between 0.011940675905 and 0.011940675906, and a_u between 0.039172425785 and 0.039172425786. All three leading minors are positive at each lower endpoint and the determinant is negative at each upper endpoint. The residual decreases with a since B_d is positive. The x sector therefore limits the instrument to **1.1941% per test** at equal rates. The instrument announces which test succeeded. It does not let the caller request a specific test at that rate for every attempt.

## F4. A control against unconditional redistribution

Keep the test choice separate as in F2, but now allow different preparations with a retained classical flag. For n repetitions of an A sign followed by a Π sign, write the stock two-sector coordinates as (√(8/9) f, √(1/9) g), initially f=g=1. Replace f by −f and then add −2(8f+g)/9 to both. The resulting w_n=g²/24. This gives w₁=529/1944 and w₄=2666689/1033121304. Choose n=1 with probability 1/4 and n=4 otherwise. Keep the choice and use the matching mirror for the resulting branch. The average of the separately optimized rates for Q₀,Q₁,Q₂ is (80.8988%, 2.0333%, 6.8045%). Each exceeds its stock counterpart. The verifier certifies the strict comparisons by rational bounds on the radicals.

This control changes the scoring rule and supplies knowledge of the chosen preparation. Each branch is judged against its own target. It gives no common improvement at one fixed w and no universal claim about mixing with a fixed target. It shows why the scope of a forced trade-off must include how access is granted and scored.

## What this means for CRR

Static coexistence is tested by keeping the source, relationships and available tests fixed and applying identity. Global information and the separate accessibility values are preserved. A strict reset or improvement would exclude that case by specifying a different endpoint. Inconsistent simultaneous demands rule out every candidate that must meet them together. They supply no ordering, interaction or rule to relax one demand. Even F3's best individual efficiencies are properties of available choices before any instrument runs. **The existing requirements constrain what a successful change must accomplish. They do not compel its initiation.**

## Evidence, attribution and scope

- [Frozen source](https://github.com/proteinfoldingengine/WetLabEngine/blob/50eade4a9992fa650421be03e226363e7ab2fade/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/README.md) and [archived verifier](https://github.com/proteinfoldingengine/WetLabEngine/blob/50eade4a9992fa650421be03e226363e7ab2fade/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/verify.js), revision 50eade4a9992fa650421be03e226363e7ab2fade. Node 24.24.0 replay of blob 732edc7b9f176b11feed5425648f40f99c727ec2 gave 7,937,646 cumulative checks, maximum reported near-check residual 2.8422×10⁻¹⁴. These include earlier sections. Numerical tests supplement the proofs. This is not a historical runtime replay.
- [New exact checks](verify.py) and [output](REPLAY.txt) use Python 3.12.16 and SymPy 1.14.0. After review we added the §119 permutation check, direct verification of the three stages of the correction and exact bounds on the equal rates. The original [reviewed code](https://github.com/proteinfoldingengine/WetLabEngine/blob/cfae75955e1189b64f5a4e2938f61c6d23b35b90/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R29/redistribution/verify.py) and [reviewed output](https://github.com/proteinfoldingengine/WetLabEngine/blob/cfae75955e1189b64f5a4e2938f61c6d23b35b90/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R29/redistribution/REPLAY.txt) remain available. The §124 displayed phase word gives 0.9999999992443891420263 from the §123 analytic amplitudes. The archived floating evaluation differs by about 6×10⁻¹⁵. Both give 99.9999999244% after rounding, with nonzero error.
- The archived §122 cites [Høyer on arbitrary phases](https://arxiv.org/abs/quant-ph/0006031). [Watrous, chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) supplies the standard instrument framework and [chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) the distinguishability framework. The specific source reductions and comparisons are project calculations. They are within standard quantum information theory.
- Falsifiers include a coherent completion meeting F1's exact column restrictions with a different gain, two fixed brackets improving both s₀ and s₂, or an accepted common-amplitude instrument violating F3's positive residual test. No automatic coherent custody, physical trigger, reader or physical sequence has been derived. The later [parallel continuation](https://github.com/proteinfoldingengine/WetLabEngine/blob/8126cdad69e33e44451d5c2e4cb3ee80cd47d972/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/retained_relational_consequentiality/CONTINUATION.md) is outside this supplement's review.
