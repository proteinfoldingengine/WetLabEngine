# Batch 90 · How much room does a second record need?

Coordinator draft awaiting independent challenge. Can existing relationships require a fresh consequence? A static configuration still satisfies every condition on its existing distances. Even a supplied isometry can embed it unchanged with a constant record. The sharper question is when a record is possible. A three-level example gives a sharp threshold of four primary output dimensions.

## Recovered constraints

[Receiver algebra probe, row 2815](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/receiver_algebra_probe/PROBE.md) explains why a hypothetical nondisturbing read does not establish its occurrence. [Ray reference, row 3047](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/review_schedule_355_362_20261213/thread/7675971897.md) shows why keeping connected pure inputs intact leaves no varying auxiliary ray. These are scoped historical readings. Here the primary need only preserve **specified pair distances**. It may disturb the individual states.

## General capacity with unrestricted primary dimension

Supply a common finite-dimensional isometry into a primary system and a second record. No input-dependent side information. For each tested difference D of normalized states write P+ and P− for its positive and negative spectral subspaces. For any chosen target difference H the largest possible trace distance on the second record, with all tested distances preserved on the primary, is

    max Tr(MH) over 0 ≤ M ≤ I satisfying P+ M P− = 0 for every D.

The minimum is always zero. This formula drops both same-space and idempotence requirements from Batch 89.

**Upper bound.** Split D into its positive and negative parts. Trace distance equality requires their reduced positive operators on the primary to have orthogonal supports. Indeed the maximizing binary effect must be one on the first support and zero on the second to attain the whole positive trace. Thus any effect acting only on the second record has zero matrix elements between their joint output subspaces. Pull back an optimal binary effect for H to obtain M.

**Attainment.** Send x to the sum of √M x in primary block one with record one and √(I−M) x in primary block zero with record zero. This is an isometry. In each block the two sign spaces remain orthogonal by the constraints, so every tested distance is preserved. The record is diagonal with probability difference Tr(MH). Only rank M + rank(I−M) primary dimensions are needed for this construction. Compactness gives a maximizer. No measurement or allocation of extra space has been derived from the input.

## A sharp threshold without assuming repeatability

Take the three coordinate rays 0, 1, 2 and test each of the three basis pairs. Also test the normalized orthogonal rays u ∝ (1,1,1) and v ∝ (1,−2,1). These four tested distances are one. We do not demand preservation of all pairs drawn from the five rays.

**At most three primary dimensions.** The three basis outputs need mutually orthogonal nonempty supports. Thus each occupies exactly one dimension and the joint images have form |j′⟩|eⱼ⟩. Orthogonal primary supports for u and v imply that tracing |Vu⟩⟨Vv| over the primary gives zero. Therefore

    |e₀⟩⟨e₀| + |e₂⟩⟨e₂| = 2 |e₁⟩⟨e₁|.

Positivity forces all three auxiliary rays to coincide. The second record is constant for every input, including superpositions. Phases can be absorbed into the primary. The argument also covers channels with discarded systems by including those systems in the auxiliary space.

**Four suffice.** Write the primary basis as a,b,c,d. Map the inputs as follows.

    0 → |a,0⟩
    1 → (|b,0⟩ + |c,1⟩)/√2
    2 → |d,1⟩

Basis supports remain disjoint. For u and v the two within-block inner products are proportional to 1−2/2 and −2/2+1. Cross-block terms vanish. The record distinguishes 0 from 2 perfectly. It also preserves distance 1/2 for the overlapping mixtures half on 1 and half on opposite endpoints. The primary retains this distance too. The pure input 1 becomes mixed.

The feasible effects are diagonal with m₀ + m₂ = 2m₁. Only the zero and identity projections qualify, but (0,1/2,1) is a feasible effect. Thus restricting the search to projectors would miss this four-dimensional realization. The primary can equally embed the original system into four dimensions and leave a blank record. Capacity does not imply initiation.

Run `python3 check.py` for exact rational checks of the witness, the two trivial projections and a failing middle weight. The impossibility argument is analytical. No claim of empirical occurrence or historical priority.

[Generalization to d levels](family.md) · [Family replay](family.py)
