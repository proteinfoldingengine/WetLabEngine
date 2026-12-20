# Study 104 · What the original chart tests establish

20 December 2026 · Historical Research Archive · Evidence supplement to [PR 368](https://github.com/proteinfoldingengine/WetLabEngine/pull/368). The [archived study](https://github.com/proteinfoldingengine/WetLabEngine/tree/66a31a3384fd28ba18847aa2260341d010dacd8d/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_chart_model_tests_2026-12) is unchanged. [Grok's existing review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7895784945) verified the fixed-pattern comparison in §1.3. The checks below are new coordinator work for separate review. The wider study remains partial.

The observed difference between the two models survives the corrections below. A coherent average over all leaf relabelings can hide the fixed pattern from one or two charts. Keeping leaf labels allows a single chart to distinguish the histories. Both constructions supply their quantum representation. Neither establishes a physical interaction or a native rule for erasing labels.

## The mixed-class test

In the original [formula check](https://github.com/proteinfoldingengine/WetLabEngine/blob/66a31a3384fd28ba18847aa2260341d010dacd8d/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_chart_model_tests_2026-12/04_labeled_lift/l4_proof_check.py#L84-L90), the counter advances after histogram equality and before the class-profile check. Of 27 pairs, eight also had matching profiles. **19** had different profiles. Three of those 19 had equal reduced states, as verified by direct integer partial traces. This corrects the description of the sample in §1.4 of the fourth report. All three original counterexamples survive.

For the seeded run, l4_replay.py replaces a time limit with the archived sample size of 76,369 worlds. It recovers 319,902 formula matches, including 83,744 with off-diagonal terms, and 138,312 exclusions outside the pair-mixed condition. The output matches the original JSON byte for byte. Sorting columns preserves both the permutation average and its class counts. An additional integer check covers every unordered three-row binary input with three or four columns, giving 1,830 applicable tests and 870 exclusions across 450 inputs. The replay compares readable count records, without reconstructing the machine speed or inferring process history from the padded log.

## The multichart search

multichart.py and erasure.cpp independently enumerate the finite erasure tables using the original shape, vectors and source numbering. Each type starts with two copies. A withdrawal removes at most one coordinate per copy. Even after erasing three charts, originally distinct types remain separated because their minimum Hamming distance is eight. The program can therefore compare the two copies within each type, omit identical untouched families and count mixed pairs exactly. It tests the supplied pair-mixed criterion, including the diagonal histograms and complementary records. It checks every stored example in the fixed and triple tables and compares every cumulative variety count with the log.

| Test | Results |
| --- | --- |
| Same pattern at one source | 121 failures out of 7,381 |
| Same pattern at two sources | 60 failures across 60 translation classes |
| Same pattern at three sources | All 17,566,780 single and pair tests passed |
| First 40 classes with 512 ordered patterns each | 62 of 20,480 configurations had a failure. The 1,008 failures among 7,372,800 tests were all noncommuting failures. |
| Erasing three charts | Each of three representative placements reproduced its archived counts over 287,980 triples. |

The short diagnostic covered just the last four classes in the sweep and stored 46 failing configurations. All 46 matched. The remaining 16 came from sources (0, 1, 38), as seen in the cumulative log. The new multichart.json includes the 16 additional diagnostic rows. This is an independent recount of the finite tables. It excludes elapsed time, the Fourier diagnostic, other placements for the varied patterns and unrestricted withdrawals.

## The labeled comparison

The original [labeled study](https://github.com/proteinfoldingengine/WetLabEngine/blob/66a31a3384fd28ba18847aa2260341d010dacd8d/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_chart_model_tests_2026-12/04_labeled_lift/RESULT.md) stopped each variant after 25 seconds. The five archived prefixes contain 2,197 rows. The unchanged program reproduced all 2,197 rows as parsed JSON and now completed the other 9,703 cases. All five modes failed the diagonal condition across 87,833,900 single and pair tests, counting translation multiplicities. The additional 71,617,843 tests are new calculations. The historical runs have no archived output for those suffixes.

## One correction to the original argument

Section 2 of that report asserts that different translations change at least four charts and therefore every one- and two-chart reduced state is diagonal. In the model's zero-based indexing, start with sources {0,1,2} and the same PR169 withdrawal pattern at each. For history A, the identity and the shift (1,0) edit {0,1,2} and {1,2,3}. Both apply the same local withdrawal at 1 and 2. They differ only at 0 and 3. When these two charts are retained and all others traced out, the equal-amplitude state at momentum (0,0) has an off-diagonal entry of 1/121. This invalidates the diagonality argument.

The fixed-pattern conclusion survives. The translated states in one history are distinct because any nonidentity shift has order 11 and cannot stabilize a three-element set. For an observed set S, the probability of seeing any edit is the fraction of shifts taking at least one source into S. Both histories assign the same probability to an unchanged observation. No matrix element couples an unchanged observation to an edited one, since two global states agreeing on the complement of S have the same number of edited charts in S. Within the edited subspace the two histories have disjoint incidence-basis supports, since the fixed A and B withdrawals at each chart differ. Their difference therefore has one positive and one negative block of equal trace magnitude. The trace distance is the probability of observing an edit, even if either block has internal coherence. Opposite histories differ on the entire union of their translated source sets, at least three charts, so their cross term vanishes when only one or two charts are retained.

This recovers the archived fixed-pattern histogram for all 2,380 translation classes. Sixty classes have 484 ordered off-diagonal compatible pairs per class. The other 2,320 have none. The 20 classes with two additional momenta bring the number of distinct momentum entries to 2,420. The 450 duplicate restart rows add no cases.

## A test for the five variants

In the pinned code each withdrawal vector uses the first labeled copy of each type. The eight directed vectors form four reversal pairs. For any observed chart c, exactly three shifts take one of the three sources to c. The resulting labels are the translations to c of the three chosen withdrawal sets. Each weighs 1/121. The other 118 shifts leave the observed row unchanged. Equality of the A and B incidence distributions would require each vector and its reverse to occur equally often. With three sources this is impossible.

For ordered triples of these eight vectors, 168 have single-chart total variation distance 1/121 and 344 have 3/121. Among the five archived modes, [0,3,7] gives 1/121 since 0 and 7 cancel. The other four give 3/121. A two-chart observer can ignore one chart and use the single-chart test. This suffices to show failure of the diagonal erasure condition without computing any off-diagonal element. The count concerns the supplied labeled lift with equal-magnitude amplitudes and the specified eight first-copy vectors. It does not settle arbitrary withdrawals, other lifts, the historical random searches or the wider draft.

## Reproduce

Use the original checkout at 66a31a3384fd28ba18847aa2260341d010dacd8d. Stage the pinned PR169 inputs with the original fetch_pr169_inputs.sh from kl_chart_model_tests_2026-12. From its 04_labeled_lift folder, with the two supplemental scripts copied there, run the following.

```sh
python -B check_diagonality.py
python -B verify_variants.py
python -B verify_variants.py --replay new-runs
```

The first two commands run the exact checks. The third launches the unchanged labeled_lift.py on all 2,380 indices per mode with no time cutoff, checks every historical prefix against the archived parsed JSON, and reports fresh hashes for the complete outputs and their suffixes. The program writes one JSONL file per mode into a new directory. To verify these output files again, run `python -B verify_variants.py --runs new-runs`. The original module prints a deliberate immediate cap message when the checks load its definitions. The full replay commands use infinite time limits. The environment here used CPython 3.12.16, NumPy 2.3.5 and SymPy 1.14.0. The fresh full numerical runs use the original floating-point thresholds. The incidence-count and support proofs are independent of those thresholds.

Run the other two checks from this supplement with K pointing to the pinned kl_chart_model_tests_2026-12 directory. Use g++ with C++17 and Python with assertions enabled. The optional --direct argument to l4_replay.py disables the permutation cache.

```sh
export PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1
python -B l4_replay.py "$K/04_labeled_lift"
python -B multichart.py "$K/03_multichart_search"
```

Outputs are in l4_replay.txt, multichart.json, diagonality.json and replay.json. The full five-mode output hashes identify new calculations. No suffix is treated as a recovered historical file. Platform-dependent last digits may affect full-run byte hashes.
