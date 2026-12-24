# Recovery Batch 71 · Before V997

## What did the observer leave out?

V923’s five observation categories needed three source symbols to recover the seven assigned labels on 840 archived rows. Adding a flag for reaching 64 steps let the best original binary source grouping recover all labels. Even 25 recorded fields excluding mode, source labels and the original category left ten ambiguous groups, all at zero steps. The source information needed depends on what the observer retains. These tests concern recorded summaries and assigned labels, not physical geometry.

**Public chronology.** In the [May 22, 2026 explanation](https://x.com/aaronspradlin/status/2057881990821756979) and [results post](https://x.com/aaronspradlin/status/2057891286947070118), Aaron Spradlin described the source ambiguity and the three-symbol result. On May 23 he [described the initial registry and roots](https://x.com/aaronspradlin/status/2058242284249104394) before [the five-history demonstration](https://x.com/aaronspradlin/status/2058291743167316149). Grok located these posts. They establish that the argument was public by May 22. They do not date the first discovery or establish separate public release dates for V995 and V996.

**Before the Genesis Pin.** V923 records the earlier V919–V922 investigations into whether an endpoint and its path identify the source. The replay starts with the archived V923 score table carrying V921 data. It does not regenerate the original trajectories. V995 then asked what an origin check must assume. V996 deliberately brought three paths to (0, 0). All three passed the endpoint comparison, while only the one with the specified registry and root passed the origin check. This compares declared values without verifying the full path. V997 expanded the demonstration to five histories.

**The original result and the new control.** The original categories include a source clue examined below. The authors grouped four source families into symbols. With the original observation categories fixed, the best binary grouping joins active with rejected or broken sources, and passive with structured sources. A three-symbol solution separates active from rejected or broken. Batch 71 changes what the observer keeps and repeats the classification.

| Available information | Minimum mistakes on 840 rows |
|---|---:|
| Original five categories | 312 |
| Categories and best binary source grouping | 70 |
| Categories and original three source symbols | 0 |
| Categories and 64-step flag alone | 124 |
| Categories, flag and same binary grouping | 0 |
| Expanded 26 fields without mode or source labels | 20 |

For each distinct input we count all rows outside its most frequent label. The 64-step flag separates cases that the original summary merged. All integer thresholds from 47 through 64 work for the same binary grouping. The flag tracks the stopping condition. The lookup learned from four seeds classified every row of the fifth across five rotations. We chose the flag after inspecting the table. This is an internal consistency check, with possible information about stopping rules embedded in the flag. It supplies an additional distinction and does not reduce the total input to one bit.

**Where ambiguity survives.** We compared exact CSV strings for 25 setup and measurement fields plus the original category. Ten groups of six rows each agree on every selected field. Each contains four active and two passive labels at zero steps. Removing the seed leaves the same counts. For example, at seed 15011, size 18 and prealigned low energy, an active repair setting and passive hold give the same recorded values without a single update. The original category plus the named mode resolves every label in this table. Mode tells us which procedure was assigned.

**A source clue inside the original categories.** The archive separates a structured failure from other outcomes outside the basin. In the public table, ten rows carry that structured failure category. To avoid using it, we rebuilt four categories from start and end basin flags, accepted steps and fractional energy reduction, treating all outside endpoints alike. Errors rose from 312 to 322 without a source symbol and from 124 to 134 with only the step flag added. The original binary source grouping plus the flag still gave zero errors. Dropping the original category entirely from the expanded comparison left the same ten mixed groups across 25 fields.

**Review correction.** The merged category hides the distinction only at the level of that category. Grok found that the ten structured failures have 63–64 energy increases and the other 168 outside endpoints have 0–42. Splitting at 63 restores the original categories. A coordinator check found that even after removing this count, all 178 outside rows have distinct 24-field records. A lookup could memorize them. The rebuilt category and step flag alone group all 178 together. Substituting accepted steps for total steps leaves 16 mistakes even with the best binary grouping.

**What this changes.** Matching a summary does not establish that entire trajectories, physical states or geometries coincide. The difference can reflect the procedure used to label a start, even when nothing moved. V996 illustrates the issue with intentionally converging paths. Neither experiment independently derives a physical origin.

[V923 report](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/Einstein%203/v923_full_stack_source_role_closure_proof/FULL_REPORT_AND_PROOF.md) · [Original code](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/Einstein%203/v923_full_stack_source_role_closure_proof/v923_full_stack_source_role_closure_proof.py) · [840 rows](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/Einstein%203/v923_full_stack_source_role_closure_proof/outputs/v923_best_binary_endpoint_scores.csv) · [Partitions](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/Einstein%203/v923_full_stack_source_role_closure_proof/outputs/v923_all_source_role_partitions.csv) · [V995](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/Einstein%204/v995_pre_report_closure_synthesis_packet/V995_PRE_REPORT_CLOSURE_SYNTHESIS.md) · [V996 code](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/Einstein%204/v996_genesis_pin_visual_proof.py) · [V996 results](https://github.com/proteinfoldingengine/WetLabEngine/blob/be1ab2865e82cd16857f0a189c75f201cde45577/Tmp/TOE/Einstein%204/v996_genesis_pin_results.csv)

[Manifest](sources.json) · [New check](check71.py) · [Output](output.txt)

Use the manifest’s eighth file as scores.csv. Run `python check71.py scores.csv` and the archived V923 proof with `--input scores.csv --out rerun71`. The output tuples count groups, mixed groups, rows in mixed groups and errors. The V996 replay calls make_results(build_histories()).

[Follow-up](follow71.py) · [Results](follow71.txt) · [Category control](control71.py) · [Output](control71.txt) · [Independent review](GROK_REVIEW.md)
