# How much can the phase increment change?

**Retrospective result.** In this model, three occupied records suffice for a strictly positive worst-case advantage whenever the change between the last two phase increments is bounded by some fixed ε below 120°. A single final slip of 120° defeats the guarantee for every finite record count. The threshold concerns the existence of an advantage. The achievable accuracy given below need not be optimal.

## Setup

Take n ≥ 3 occupied writes from quiet x, with no intervening mixer. Compare the final settled and continued alternatives with equal priors. Each earlier occupied ray is a phase-rotated B. The final ray is a phase-rotated A or B in the notation of the [three-record calculation](three.md). The common basis is unknown. Ordered joint access to the records is granted. The occupied sector has probability 2^(1−n) per initial x.

Let θⱼ be the relative phase of tag 4 versus tag 1 on write j. Only its increments on the last three writes enter. Write φ = θₙ₋₁ − θₙ₋₂ and χ = θₙ − θₙ₋₁. Assume the **circular distance** between φ and χ is at most ε in [0,π]. Their absolute values are free. Phases on tag 3 are unrestricted. Even the two alternatives can use different allowed schedules. No probability law on phases is assumed.

## A test using the last three records

Number those records 1,2,3. Put p = |sin(φ/2)|, q = |sin(χ/2)|, a = √3/2, and e = sin(ε/2). Let Pᵢⱼ⁺ and Pᵢⱼ⁻ be the symmetric and antisymmetric projectors of a pair, and P₋ the fully antisymmetric projector of all three. Their expectations are

| Test | Settled | Continued |
|---|---:|---:|
| P₁₂⁺ | 1 − p²/2 | 1 − p²/2 |
| P₂₃⁻ | a²/2 | q²/2 |
| P₋ | p²/12 | 0 |

The first two rows follow from the squared overlaps. All three continued rays lie in one plane. In the settled alternative the final ray has squared projection 1/2 outside that plane, while the first pair spans squared area p². The Gram determinant divided by 6 gives the last row, including p = 0.

For ε < 120° take r = a/(a−e). Accept settlement with effect

    F = (6r P₋ + r P₁₂⁺ + P₂₃⁻)/(6r+1).

The first two projectors are orthogonal, so the numerator lies between zero and (6r+1)I. The effect is independent of the common basis. An implementation can choose the last-pair test with probability 1/(6r+1). Otherwise resolve the two orthogonal subspaces and accept always on P₋ and with probability 1/6 on P₁₂⁺.

Settlement acceptance is constant, (r + a²/2)/(6r+1), because the first-pair terms cancel. Continuation acceptance is (r + (q²−rp²)/2)/(6r+1). The chord triangle inequality gives q ≤ p+e. The following exact square controls the worst case for all allowed phases.

    ae − [(p+e)² − rp²] = e (p−(a−e))²/(a−e) ≥ 0.

Consequently the balanced accuracy is at least

    1/2 + a(a−e)² / [4(7a−e)] > 1/2.

For example, at ε = 60° this guarantees more than 50.52% on occupied histories. At ε = 0 this test gives 59/112. The optimized [fixed-increment tests](three.md) do slightly better. There is no positive uniform margin if the permitted bound itself approaches 120° arbitrarily closely.

## Why the boundary is sharp

For ε ≥ 120° let all n−1 earlier rays equal B. Use zero increment up to the last write and a 120° final increment. The final settled and continued rays both have squared overlap 1/4 with B. They differ by a unitary fixing the earlier ray up to phase. Averaging one common unknown basis rotation over the histories therefore gives identical record states. Any proposed guarantee is at most its accuracy on this average, 1/2. Guessing attains it. The same adverse schedule works in both alternatives. Continuity of these states as the slip approaches 120° also explains the absence of a uniform margin at the open endpoint.

For n = 2, only one increment is available, so bounding a change in increment imposes no restriction. The original two-record collision still applies. More records matter here only because a constraint links successive changes. A stationary increment, a particular comparator and a mechanism that launches a write are three separate assumptions. None follows from the observed label probabilities.

[Analytic and numerical controls](check_drift.py) · [Results](drift.json) · [Single final slip and classical equality](final_slip.md)
