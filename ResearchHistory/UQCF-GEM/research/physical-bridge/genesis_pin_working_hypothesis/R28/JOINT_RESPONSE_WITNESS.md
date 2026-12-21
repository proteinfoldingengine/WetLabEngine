# A nonzero joint weight does not compel joint access

F16 / Q02-R28-JOINT-RESPONSE-WITNESS · 21 December 2026 MST · [Scope before new checks](https://github.com/proteinfoldingengine/WetLabEngine/blob/1070d8ab462c9ed305cbc1f74baa1480adb495b0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/JOINT_RESPONSE_WITNESS_SCOPE.md) · [Baseline §§5.6.12–13](https://github.com/proteinfoldingengine/WetLabEngine/blob/58297a7c2423d0b2215ff73684d638f98493c886/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md)

**Question.** Do the inherited records force a joint consequence? There are three distinct questions. Is a particular effect positive on every state with those records? Is information from both members needed to evaluate it on the broader family? Must the physical system implement such access and respond? The answers here are yes for the focus, yes for the full family in the sense specified below, and no under these static premises.

## 1. What the existing software actually supplies

At the archived commit [joint.py lines 30–31 and 65–81](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/single_occurrence_reference/joint.py#L30-L81) computes each mass as a real number and stores the raw focus pair J=3/55, L=17/1320. It constructs a conditional state upstream of those readings. Neither returned mass contains a retained output state of the paired P0 reading. [upstream.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/single_occurrence_reference/upstream.py) supplies the preparation. [receiver.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/native_closure_entry/receiver.py#L33-L77) defines the stopped legs and their weights. [calibration.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/native_closure_entry/calibration.py#L109-L122) evaluates the old carrier after supplied calibrated transport. These inspected paths do not pass the paired P0 outcome state into the third leg. This is a limited source audit of software, not a claim about every possible implementation.

Use the inherited pointer ray z and old basis z,x,u. Let Z=|z⟩⟨z|, S=span(x,u), P0 the old S projector and W the isometry adjoining pointer z to S. Let C be the old closure effect restricted to S. The input effects are

    J0 = WW† = Z ⊗ P0,       JL = WCW†,       F = W |u⟩⟨u| W† / 3,
    C = [[1/4, −1/6], [−1/6, 5/9]].

F is the probability effect of the specified coincidence G=Z⊗K2, since K2†K2=|u⟩⟨u|/3. Section 5.6.12 identifies this with the calibrated branch on E only. The following bound for G uses no E-support assumption. The effect, cut and meanings of the records are supplied. No actual occurrence is assumed.

## 2. Exact identification of positivity without exact probability

Write J=Tr(J0 ρ), L=Tr(JL ρ). For J>0 compress the very same state to M=W†ρW/J. This algebraic compression does not assume a measurement. Set M=[[1−t,r+i y],[r−i y,t]]. Then

    p_G=Jt/3,      L/J = 1/4 + 11t/36 − r/3,      r²+y² ≤ t(1−t).

Thus L≠J/4 rules out zero without setting a minimum strength. Conversely L=J/4 admits silence (conditional x), but also t=1/2,r=11/24,y=0. When J=0, both L and p_G vanish. The exact positivity test refers to what the two masses alone force on the full state domain.

At focus L/J=17/72 gives 24r=1+22t. Positivity is equivalent to

    576 y² ≤ (1−2t)(530t−1).

Consequently t lies between 1/530 and 1/2, and **1/29150 ≤ p_G ≤ 1/110**. Both endpoints are realized by conditional rays (23x+u)/√530 and d=(x+u)/√2. Use weight J on the corresponding pointer-z pair and 1−J on z⊗z. Mixtures cover the interval. These examples already lie in E. The actual reconstructed focus attains the upper endpoint. Prior §5.6.13 showed failure of exact identification across E. Here even two readings can exclude zero for the focus. The additional support H⊗span(z,d) fixes the upper endpoint as in the earlier work.

## 3. Necessity for evaluation is different from necessity of use

Use shorthand [a,b] for the product projector onto a⊗b. Let R=(1−2J)[u,z]. The two separable states

    R + J([z,d]+[x,z]),      R + J([z,z]+[x,d])

have equal complete marginals and equal global spectra. The first has the focus pair of masses and p_G=1/110. The second has both masses and p_G zero. Thus a function of even both complete marginal states and the spectrum cannot recover the answer throughout E. The correlations matter. This does not require an entangling gate. It does not say the two examples share the joint masses, or are the actual preparations.

Even granting the complete classical joint outcome distribution is insufficient to force a continuation. Since 0≤C≤I, use effects JL, J0−JL, I−J0. They give weights L,J−L,1−J for every input. For each of the first two outcomes prepare the same pointer z and old x, or instead pointer z and old u. Use the same failure preparation orthogonal to J0. Both instruments reproduce all three weights on every input and repeat the coarse P0 success with certainty on success. Yet if K2 is subsequently applied on success they give zero versus J/3. The maps ρ ↦ Tr(Eᵢρ) σᵢ are standard [measure-and-prepare instruments](https://qm.qft.org/mathematical-qm/instruments/). Even with an untouched reference the conditional reference after discarding the prepared pair depends only on Eᵢ. The two instruments need not preserve the closure reading if retested. They are alternatives proving insufficiency, not archived actions.

## 4. A stricter test on a retained outcome

Suppose instead the paired P0 success is retained, pointer z is kept, and the old output gives the same closure mass L on retest (multiplied by the original success probability). Denote its normalized weight in S by h. Without assuming repeatability, its S block has diagonal h−t,t. At focus

    18h + 22t − 24r = 17,       r²+y² ≤ t(h−t).

An exactly silent K2 continuation requires t=0, hence r=y=0 and **h=17/18**. Losing exactly 1/18 of conditional support is necessary for silence under this additional contract. That loss alone does not suffice to guarantee silence. In particular, with less loss, positivity of a subsequently evaluated K2 weight is compulsory. With repeatability h=1 the original sharp interval applies. None of these hypotheses initiates the retest or K2.

These bounds admit fixed channels on the two-dimensional compressed success block, including a precursor control. The precursor gives conditional x, the focus d. Both of the following repeatable choices preserve the closure mass on those two probes and keep the precursor silent. Identity gives the upper endpoint. For the lower use Kraus matrices

    diag(1,1/23),     √(264/265) [[0,1],[0,1/23]].

Their squared products sum to I. They fix x and send d to (23x+u)/√530 as a pure state. To allow leakage, dephase in x,u, send x to x and u to a mixture of x,z with weights 8/9,1/9. This channel also preserves both probes’ closure readings, with h=17/18 at focus, yet is silent on both. These last channels agree on the specified probes, not on arbitrary closure retests. The prepared alternatives in §3 preserve the original recorded distribution for every input instead.

## Scope and reproducibility

[Exact verifier](joint_response.py) · [Replay](JOINT_RESPONSE_REPLAY.txt). Python 3, SymPy, assertions enabled. The verifier extends the [§5.6.13 reconstruction](https://github.com/proteinfoldingengine/WetLabEngine/blob/0cc44f2ba4b08903b4b1f0d2e552cce5ff03776d/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/verify_coincidence_record_sufficiency.py). It checks full effects, the determinant, endpoint states, original precursor, focus, unread, complex and quiet inputs, equal marginals, covariance, channel completeness, repeatability and leakage controls. No empirical validation or priority is claimed.

The unchanged family can be left as it is with no instrument applied and all static relationships intact. Even nonzero probability is not certainty of a single hit. The next question is whether any independently established requirement preserves the closure reading in an actual retained output, rather than merely storing its scalar. No physical joint access, receiver, coupling, trigger or time follows here.
