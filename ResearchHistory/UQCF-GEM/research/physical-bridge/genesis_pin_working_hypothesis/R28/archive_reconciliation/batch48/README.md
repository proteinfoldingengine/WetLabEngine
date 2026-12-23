# When can a record be used?

[Independent review](GROK_REVIEW.md) · [Decisions by source](review-status.json) · [Discussion](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7978925188)

**Historical recovery 48.** A label can be useless on its own and decisive when paired with a system. A second issue is whether the latest label contains everything the next operation needs. These questions lead to two different tests.

[Independent challenge](challenge.md) · [Six source identities](sources.json) · [Screening](status.json)

## One device or a different device for each pair?

[2159 · Compatible instruments](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/instrument_access_boundary/RESULT.md) already gives the fair-bit example. If the bit tells us whether a phase was reversed, the reader can undo the reversal. An independent bit has the same distribution but cannot recover the lost sign. The operation seen by a reader ignoring the bit is identical.

The [fixed-label comparison](pairs.md) goes further. Three sectors and four label probabilities, all below one third, allow each pair separately to retain a perfect distinction. No single device can do that for all three. Even the worst-pair performance of the best common device has a strict upper bound below one. Four equally probable labels remove this obstruction. [Exact checks](pairs.json).

## Can the latest outcome replace the state?

[2797 · Repeated use](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/quantum_record_access_review/RESULT.md) shows how the same supplied operation uses a retained state without receiving its previous outcome. The [three-call argument](conditional.md) finds an exact discrepancy. In dimension three, with the true first two outcomes held fixed in distribution, the closest rule using only the second ray to predict the third misses the joint distribution by 1/16 in total variation. In dimension two the last ray suffices. From dimension three onward even a longer fixed window cannot be exact at all depths. A classical simulation storing the updated state remains possible. [Controls](conditional.json).

[3078 · Conditional records](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/selective_record_consumer/RESULT.md) corrects the extension of a product-channel result to individual selected branches. The [correction in the earlier construction](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/constructions/record_access/CONSTRUCTION.md) contains the same finding. Its row 1703 is a cross-reference only. After averaging the outcomes, a supplied record connection gives contrast sin(1.2) in the engineered example. Disabling that control removes the contrast.

## What did the apparatus supply?

[1523 · Recording activation](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/activation_record_test/README.md) tests a flag for the sector of the pointer against a flag for the subspace fixed by the operation. The second flag can cause a false hit on the very next call. The [exact calculation and diagnostic replays](activation48.md) recover its probability and distinguish these two flags.

[2161 · Intact records](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/intact_record_reactivation/SCOPE.md) and [2661 · One-bit readout](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/one_bit_coherent_access/SCOPE.md) recover the plans behind working references 154 and 175. The [chronology](scope.md) separates advance predictions, later supplements and executed controls. A single bit of output can require a joint quantum measurement on two distant records.

## What this means for the hypothesis

A label's frequency cannot by itself tell us whether the label is usable. Agreement on one pair at a time need not imply that the same operation works throughout. A process can also retain information that no fixed number of its latest visible outcomes captures exactly. The models assume the repeated operation, allowed access and order. The origin of the first contact remains open.

## Evidence and reproduction

The coordinator replayed five archived programs twice. Four outputs matched byte for byte. The remaining comparison differed by less than 4 × 10⁻¹⁷ in floating values. [Activation replay](replay.json) · [Four scope replays](scope48.json) · [Additional diagnostics](consumers48.json). The general bounds are deductions during recovery, separate from the original claims.

Run from this folder using the [frozen physical-bridge directory](https://github.com/proteinfoldingengine/WetLabEngine/tree/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge) as BRIDGE. The coordinator used Python 3.12.16, NumPy 2.3.5 and SymPy 1.14.0.

```bash
export OPENBLAS_NUM_THREADS=1
python -B check_stock48.py "$BRIDGE" --strict-bytes
python -B check_scope48.py "$BRIDGE"
python -EBs consumers48.py "$BRIDGE"
python -B activation48.py
python -B pairs.py
python -B conditional.py
```
