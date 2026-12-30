# What does an activation flag change?

The [original activation test](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/activation_record_test/README.md) defines inactivity by the vectors fixed pointwise by a particular unitary U. A pointer label and a flag for that fixed subspace are different records. The pointer sectors commute with the coupling and the receiver legs. Dephasing them therefore leaves the probabilities of every finite resolved word unchanged. The fixed-subspace flag can destroy interference within one pointer sector.

## Exact reconstruction of the false hit

This calculation gives a closed form for the original numerical observation. Use the archived matrix convention, ordered carrier basis (z,x,u) and quiet_x input. The initial pointer weights 9/14 and 5/14 receive relative factors 4 and 1 under the weak update. Each occupied pointer block then delivers carrier z at the first read. The middle pointer sector has weight 36/41. The last sector has weight 5/41 and its rotation fixes z, so its contribution to a further hit is zero. The hit effect ignores cross terms between pointer sectors.

On the middle sector, the calibrated real rotation R has rows

    ( 1/√3,  1/√3, 1/√3)
    (−2/√6,  1/√6, 1/√6)
    (    0, −1/√2, 1/√2).

The ordinary next hit on z vanishes because K₂†K₂ = |u⟩⟨u|/3 and ⟨u|R|z⟩ = 0. For T = Tr R = 1/√3 + 1/√6 + 1/√2, the projector F onto the fixed axis in this block is

    F = [R + Rᵀ + (1−T)I]/(3−T).

Indeed R + Rᵀ is 2 on the axis and T−1 on its orthogonal plane. Then RF = F and ⟨u|F|z⟩ = 1/[√3(3−T)]. The two hit amplitudes through F and I−F cancel exactly before flagging. With orthogonal flags they add in probability, giving

    p = (36/41) · (2/3) · |⟨u|F|z⟩|²
      = 8/[41(3−T)²] ≈ 0.114171881070094.

For real flag overlap h in [0,1] only the cancelling cross terms acquire a factor h. Hence the hit probability is (1−h)p. This comparison inserts the flag once between the first and second contacts. The definition of the fixed axis depends on the chosen amplitude phase of U. Nothing in the calculation requires an activation flag to occur.

[Symbolic check](activation48.py) · [19 exact comparisons](activation48.json)

## Two further checks on the archived record consumers

**Row 3078.** The [additional calculation](consumers48.py) loads the original v15.13 and v15.14 modules from the [frozen source packet](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/selective_record_consumer/SOURCE_PACKET.json), verifying each blob. It constructs the two engineered initial states specified in the analytical note and uses the unchanged Snapshot and advance functions for A1, B1 and B2. The complete initial B marginals agree. The two A1 outcomes each have mass 1/2, and B1 is zero with certainty. After averaging both A1 outcomes the B2 zero probabilities are 0.03398046 and 0.96601954. Their difference is sin(1.2). The adverse comparison using one fixed B channel gives 1/2 on both inputs. The supplied controller already reads A1. These preparations differ from the default historical fixture.

**Row 2797.** The same check uses the archived atomic instrument helpers for dimensions 2 through 9. A basis containing the first outcome ray tests the aligned and orthogonal cases of the conditional density d(d−2+t)/(d−1)². The basis mean equals one, as expected since the formula is affine in the squared overlap t and the basis and Haar means of t are both 1/d. These finite checks do not establish the full accessible-information theorem or an occurrence mechanism.

[Additional diagnostic results](consumers48.json) · 20 comparisons on the supplied controller and 68 on the instrument.

## Reproduction

Set BRIDGE to the [physical-bridge directory of the frozen checkout](https://github.com/proteinfoldingengine/WetLabEngine/tree/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge). The coordinator used Python 3.12.16, NumPy 2.3.5 and SymPy 1.14.0.

```bash
export OPENBLAS_NUM_THREADS=1
python -B check_stock48.py "$BRIDGE" --strict-bytes
python -B activation48.py
python -EBs consumers48.py "$BRIDGE"
```

The [historical replay](check_stock48.py) verifies the [six texts](sources.json), eleven Python files including dependencies, and one archived JSON output using the [manifest](manifest.json). Each of two isolated runs of the original activation program gave all 114 reported checks and a [byte-identical result](replay.json). Omit the strict switch for a structural comparison allowing absolute floating differences up to 10⁻¹². The remaining two calculations are fresh recovery diagnostics. Rows 3078 and 2797 are analytical reports and receive no historical program count. The evidence assumes the instruments, input preparations and their scheduled uses.
