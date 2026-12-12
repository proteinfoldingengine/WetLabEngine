# P1 certificate continuity: composition is not a live record handoff

**Status:** GPT-only source inspection and exact executable audit. Native bridge NOT_DERIVED. No Gemini, external review, physical experiment or original full producer/verifier execution. This is a follow-up to [PR #300](https://github.com/proteinfoldingengine/WetLabEngine/pull/300) and the earlier inherited-event/record reconciliation. It is not a defect claim against the foundational operator identities.

## 1. Original dataflow

All original source identities are pinned at archive 0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8, under ResearchHistory/UQCF-GEM/foundational-closure-verification:

- [lineage.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/foundational-closure-verification/lineage.py), blob e95e3e978779164dd91f09b80e3389247e6320c2. The original Carrier/Pruning, aggregate and then methods were actually executed from byte-verified copies.
- enumerate_cases.py, blob 6f2d77d0ceb706acb19cc9adbac0ac6ccded7e65. Original rooted_shapes, legal_masks and chains were actually executed.
- [produce_certificates.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/foundational-closure-verification/produce_certificates.py), blob a056d636900db6ab8f9a7775dd75e7dd190e6fe8. Inspected, not imported or executed. Its pruning_data independently constructs values = tuple(F(i+1,i+2) for i in range(n)), computes r.aggregate(values), and emits fiber_input and fiber_output.
- [verify_certificates.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/foundational-closure-verification/verify_certificates.py), blob d6d928982a65c1f72b4b9d3fc7e93c30653fed5f. Inspected, not executed in this audit. Lines 182–186 validate each probe's exact fiber sum, matrix action and conserved grade, then retain only P,I,S,h,K in maps[ab]. The subsequent chain checks at lines 251–257 compare composed operators and telescoping source projectors. Stage construction/verification has no consumption of a previously produced fiber_output as the next fiber_input.

This is legitimate mathematical certificate design. The probe assignments are intentionally independent, rather than an asserted physical history. Neither producer nor verifier establishes that a specific extensive grade persists as a live occurrence-owned record across these arrows. The same Genesis carrier identifier is a domain identity; it is not an event-specific payload continuity witness.

## 2. Exact source-level implication

Write p_n for the original per-arrow probe with entries (i+1)/(i+2), i=0,...,n-1. Its total T_n strictly increases with n because each entry is positive.

For two successive admitted pruning arrows X -> Y -> Z with |X|>|Y|, the first probe's output is P_XY p_|X| and has total T_|X|, while the independently assigned next input p_|Y| has total T_|Y|. The two totals differ. Thus the actual certificate probe vectors cannot be one continuously handed-off grade at any join after a strict first arrow. This remains true when the second arrow is an identity.

The correct continuously propagated output is instead P_YZ(P_XY p_|X|). The inherited composition theorem gives equality to P_XZ p_|X|, preserving the original total. Both statements hold simultaneously; they do not contradict P1 or the certificate's operator assertions.

Minimal explicit witness using the original aggregate and then methods:

    X = {root, (0), (0,0)}, Y = {root, (0)}, Z = {root}
    fine probe:                 (1/2, 2/3, 3/4)
    first output:               (1/2, 17/12)
    next independent probe:     (1/2, 2/3)
    next independent output:    (7/6)
    continuously passed output: (23/12)
    direct composition output:  (23/12)

The two independently valid arrow computations give different concrete final grades from a single continuous history. This shows why an operator certificate cannot substitute for evidence of a record handoff.

## 3. Executed finite audit

The exact audit uses the original enumeration of rooted shapes through five vertices plus the four literal historical fine carriers in verify_certificates.HISTORICAL. It executes the original Carrier, Pruning.aggregate, Pruning.then, rooted_shapes, legal_masks and chains on every carrier in that universe. It independently reconstructs the literal probe assignment in pruning_data, checks the actual continuous handoff, and compares the fresh next probe. All arithmetic uses Fraction. The full original producer, certificate artifacts and verifier are not replayed here.

| Result, original presentations | Count |
|---|---:|
| Instances | 21 |
| Carrier records | 197 |
| Pruning records | 1,028 |
| Chains of one to three arrows | 5,049 |
| Successive-arrow occurrences | 8,676 |
| Continuous exact operator-composition checks passed | 8,676 |
| Identity-first probe matches | 2,253 |
| Strict-first probe discontinuities | 6,423 |
| Of these, both arrows strict | 4,585 |
| Fresh-probe final output differs from direct original-source output | 6,423 |
| Distinct adjacent-arrow triples | 3,824 |
| Distinct strict-first triples | 2,796 |

The original archive's transformed presentation rule (address renaming and reversed storage order) gives exactly the same aggregate counts across all 21 corresponding relabeled instances. These are counts of chain occurrences, not unique physical events. The script checks composition and probe continuity independently; no historical scientific review or campaign count is promoted.

The verified [executed audit.py](audit.py) has local and published Git blob 40e5e3d001a58a349978d3a5a674da2466c18865. [Results summary](results_summary.json) transcribes exact counts and witness from executed stdout; full stdout local Git blob is 38ddecea30e28971675e4f62469d44c4db47c400. The script regenerates the full per-instance output.

Reproduce by obtaining the original pinned lineage.py and enumerate_cases.py beside audit.py in a temporary directory, then run python audit.py. The executable checks both original blobs before use.

## 4. Scope and next physical-law target

This does NOT demonstrate physical memory loss, prove all possible consumers are absent, or invalidate the foundational closure proof. The original certificate was not designed to certify an occurring record chain. It is an exact operator test, with independent probes.

The immediate native obligation is a **single event-owned payload on one continuing provenance object**: show where an actual earlier retained grade is stored, how the unchanged next operation consumes that exact payload rather than constructing a new independent input, and which available receiver observation or response actually changes because of it. A new wrapper forwarding the vector would demonstrate a possible implementation but would not constitute an inherited solution.

This is a more precise target than recomputing P1 or fitting another response. The fixed six-vertex active/quiet and coherent quantum quiet contracts remain separate and unresolved. No physical coupling, occurrence-to-pruning typing, access association or law has been derived.

native_bridge_status=NOT_DERIVED; complete_native_example_qualified=false. Draft, unmerged. No Gemini.
