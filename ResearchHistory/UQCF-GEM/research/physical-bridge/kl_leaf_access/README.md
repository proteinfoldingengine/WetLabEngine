# Can chart operations conceal leaf identity?

Research check, 15 December 2026. Unreviewed. Physical bridge **NOT_DERIVED**.

The executable rules examined here permit a leaf distinction to reach a receiver's own count history. The calculation depends on a fixed address convention. Whether a physical participant has that reference, runs the writer or retains a change remains open. The example concerns globally retained labels in an input atlas. The writer is many-to-one and this test establishes no reversible physical dynamics.

## A control with identical unlabeled data

Use the [PR 169 writer](https://github.com/proteinfoldingengine/WetLabEngine/blob/d634420482b634c6d23304ae63be7a190561e5a0/ResearchHistory/UQCF-GEM/research/physical-bridge/geometry_recovery_paths/receiver_event_order/equal_population_receiver_writes/replay.py#L43-L74) and [normalization](https://github.com/proteinfoldingengine/WetLabEngine/blob/e61d5b0e827f7b412824ad46021e2ad6cc6f7875/ResearchHistory/UQCF-GEM/demos/v16.43-star-fiber-classification/producer.py#L5-L32). Translate the repeated B withdrawal to charts 14, 15, 16 in the [Run 4 construction](https://github.com/proteinfoldingengine/WetLabEngine/blob/66a31a3384fd28ba18847aa2260341d010dacd8d/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_chart_model_tests_2026-12/04_labeled_lift/RESULT.md). On chart 14 remove 4, 191, 251, 438. In the control replace 4 with 488. Both sequences pass the archived atomic operation on the cover without a trigger. Only chart 14 differs in the 121-chart input. Leaves 4 and 488 originally have identical holders. A global swap maps one edited input to the other, preserving every unlabeled intersection. This extra control belongs to the same E1 orbit and is outside the specified list of B translations.

Hold the cover order fixed at 14, 10, 29, 33, 48, 63, 67, 82, 97, 101, 116. [Replay output](results.txt) for chart 33, initially identical in both inputs:

| Withdrawal | Counts at local edits 100 → 101 | Ever gains | Local edits |
|---|---|---|---|
| 4 | 100 → 99 | No | 199 |
| 488 | 100 → 101 | Yes, reacquires 4 | 201 |

The full terminal cover agrees. The intermediate sign requires no leaf name in the readout. A receiver restricted to the final cover misses this distinction. The writer treats address 4 specially because chart 33 occupies slot four. Relabeling the reference together with the data would preserve the prediction. The fixed-reference trace cannot be a function solely of the unlabeled input. This is an eleven-chart computation, outside the single/pair erasure test.

## All repeated-vector source triples

[Witness](witness.py) checks even simultaneous withdrawals at every cover chart for each arm. The union stays full and each chart retains at least 24 private leaves. Contraction keeps the earliest holder. Only 14, 33, 63 hold 4 here and only B at 14 can withdraw it. Therefore 33 keeps 4 precisely when B edits 14. The first eleven anchor moves take at most ten leaves from any holder before its last possible anchor move, so the singleton fallback never runs. Slot four gains iff it lacks 4. All subsequent tail additions go to slot one.

Every three-source class has exactly three of 121 translations containing chart 14. For uniform translations, no gain at 33 occurs with probability 0 in A and 3/121 in B. All 242 histories for the triple {0,1,2} were executed. The generalization follows from the cover bounds and [all-class enumeration](classes.txt). In the labeled quantum lift the single-chart event “4 absent at 14” already has these probabilities by orthogonality outside that chart. Equality of the two numerical gaps does not implement a quantum measurement with the writer.

## Correction to [Run 4, line 75](https://github.com/proteinfoldingengine/WetLabEngine/blob/66a31a3384fd28ba18847aa2260341d010dacd8d/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_chart_model_tests_2026-12/04_labeled_lift/RESULT.md#L75)

Within one arm, {0,1,2} and {1,2,3} agree outside {0,3}. Coherence can survive tracing out the complement. Exactly 60 classes have such pairs. The count of failed Knill–Laflamme conditions stands.

For a tested single or pair S and source triple T, opposite arms differ on the union of their translated triples, at least three charts. Hence the reduced cross operator vanishes. Within an arm, equality outside S implies equal numbers of interior sources. No coherence connects the untouched record to the touched block. The common untouched weight is 1 − |S−T|/121. The two touched blocks occupy disjoint labeled basis sets since every touched row identifies its arm. Thus half the trace norm of the difference is exactly |S−T|/121 regardless of within-arm phases. Singles have numerator 3. Pairs have 6 minus the multiplicity of their directed separation in the ordered differences of T. [Exact tally](classes.py) gives 17,566,780 failures across 2,380 classes, counting each set once.

## Why the supplied E1 construction differs

For the repeated vector only, [Run 3](https://github.com/proteinfoldingengine/WetLabEngine/blob/66a31a3384fd28ba18847aa2260341d010dacd8d/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_chart_model_tests_2026-12/03_multichart_search/RESULT.md) uses equal coherent amplitudes over distinct leaf permutations. The following argument uses that assumption. The 484 original holder patterns occur twice and differ by at least eight positions. In each arm every original type is edited at most once across all potential sources. Even after edits and deleting S, distinct original types remain distinct. At least one source lies outside S and the arms edit disjoint types there, so complement histograms differ and the reduced cross term vanishes.

Inside S the histogram agrees because each tested source changes four columns with equal counts of membership in the other tested chart in both arms. For a fixed complement arrangement, only twin types split by an edit inside S permit two different local assignments within a common complement type. Each such pair gives the equal superposition of its two orders. Other positions are fixed. Averaging these conditional density matrices over complement arrangements uniformly permutes the local positions by permutation symmetry. The result depends only on the multiset of split local pairs and the remaining individual local patterns. Both agree by the same membership counts and histogram equality. This establishes the repeated-vector case without assuming a general mixed-class criterion. No extension to other vectors or physical generation of E1 is claimed.

## Reproduction

Run from this directory with Python 3 and assertions enabled. The seven archived Python inputs are identified by [Git blob hashes](pins.json). See [input provenance](https://github.com/proteinfoldingengine/WetLabEngine/blob/66a31a3384fd28ba18847aa2260341d010dacd8d/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_chart_model_tests_2026-12/INPUTS.md) and the writer's dependency checks.

```sh
python witness.py | diff - results.txt
python classes.py ../kl_chart_model_tests_2026-12/04_labeled_lift/labeled_pr169.jsonl | diff - classes.txt
```

[Comparison](compare.txt) used python compare.py ARCHIVED_JSONL FRESH_JSONL. The original has 450 repeated identical rows. All unique lines matched. Verified 51 package checksums and seven PR 169 input hashes. Replayed PR 169, Run 1 checks, Run 2 lifts and controls, Run 3 classical momentum check and Run 4. The combinatorial argument above replaces a rerun of the long Run 3 sweep for this question. Auxiliary variants were not exhaustively replayed.

Next test the participant's allowed operations with the numeric anchor convention removed. A positive physical derivation needs a rule specifying accessible records and their retention. Translation symmetry alone leaves the labeled counterexample intact.
