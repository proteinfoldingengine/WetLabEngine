# A live source read changes a later remote write inside the star worker

The archived four-label star call from state 11165 begins by removing label 0 from leaf 3. When that cut occurs on the original schedule, leaf 4 acquires 0 and keeps it through return. In a control that moves just the source cut across the first native color read, leaf 4 acquires the same 0 and later loses and regains it. Both paths have the same start and canonical endpoint and pass the original verifier at zero rank excursion. They have already reached the **same entire physical table** when the worker chooses its next write. The distinguishing information is one leaf entry in the native color list read before that choice.

## The four-label witness

Use four physical leaves in the order shown and palette (0,1,2,3). The initial rows are ({1},{2},{0,2},{3}). The three singleton leaves force the minimum cover H={1,2,3}. The sole nonsingleton must retain 2 in the opening trim, so the original first cut is −0 at leaf 3 for any leaf and label order. The concrete paths below use one fixed presentation. In both arms the original code replaces cover label 3 with 0 at leaf 4 by adding 0 there and removing 3. That substitution is determined inside the original routine; both arms use the same H and physical labels.

| Observation | Stock call | Delayed source cut |
|---|---|---|
| First three signed edits | −0@3, +0@4, −3@4 | +0@4, −3@4, −0@3 |
| First stored colors list | (1,2,2,0), after edit 3 | (1,2,0,0), after edit 2 |
| Full table before the next write | ({1},{2},{2},{0}), state 23773 | Same table and state ID |
| Next recipient of physical label 1 | Leaf 2 | Leaf 3 |
| Leaf 4 after the shared table | Keeps 0 through return | Gains 2, loses 0, regains 0, loses 2 |
| Canonical endpoint | State 26689 | State 26689 |

The delayed arm suppresses only the first source deletion and reapplies it immediately after the native scan has read the four colors and saved its active label, before it chooses a recipient. The scan takes the first label present at each leaf in palette order. Thus it reads leaf 3 as 0 while that row still holds {0,2}; the factual scan sees only {2}. In both lists, the active label 1 occurs once. The worker then searches the remaining leaves for the first whose *stored* label occurs at least twice. In the stock list the first such leaf is 2 (color 2). In the delayed list it is 3 (color 0). When it writes, `recolor` reads the chosen leaf's actual current label. The later native recoloring of leaf 4 accounts for the different history of physical 0 there. The two paths agree on leaf 4 through state 23773.

**Causal control.** At the first scan, replace only the saved leaf-3 color by the other arm's value. Keep the physical table, all other list entries, the cover, and the subsequent worker code unchanged within each arm. In both directions this exchanges the *entire* subsequent sequence of physical states from 23773 onward. Both resulting paths also pass the original exact verifier. This isolates a value actually read by the original pivot search. The unmodified stock trace matches the historical certificate. The delayed and read-substitution traces are explicitly counterfactual and were never attributed to the historical archive.

For contrast, in the earlier opening-trim test the minimum cover was selected before the source cut and overwrote the distinction in the continuation. Here H is identical in both arms. It does not decide the pivot site. An existing later scan reads the updated source holdings, and the existing pivot search consumes that result. The scan belongs to the enclosing star worker; physical leaf 4 carries a transient local difference. The endpoint alone cannot distinguish which history occurred.

## Two independently archived continuations with a different source loss

With three labels, start at ({1},{2},{0},{0,2}) under identity presentation. Here the source is leaf 4 and leaf 3 is the singleton {0}. All three labels belong to H and either source deletion preserves exact rank three. The stock cut is −2@4; change only that deletion to −0@4 in a diagnostic copy. The later original color read is (1,2,0,0) or (1,2,0,2), respectively. Its first pivot gives physical 1 to **leaf 3 or leaf 2**, both distinct from the source. Leaf 3 actually visits singleton {1} only on the stock arm. Both complete paths pass the original verifier with the same start and exact endpoint. Under the same presentation each post-cut suffix occurs as an unchanged stored normalization from its own post-cut state. The opposite first cut from the common preparation is an intervention with that presentation. Its existence in the mathematical first-cut menu does not make both alternatives stock outputs from one ordered input.

## Scope and controls

The sweeps below count indexed preparations once. We replayed each factual path against the pinned compressed archive and applied the original independent path verifier to the stated controls. A changed remote word means that a distinct physical leaf experiences a different sequence of signed edits, not just a shift in when identical edits occur.

| Four-leaf domain and intervention | Indexed inputs | Complete controls accepted at exact rank | Accepted with a changed remote word |
|---|---:|---:|---:|
| Three labels, sole pair with both members in the singleton rows, opposite first cut | 144 | 144 | 14 |
| Four labels, presentation-independent first-cut cohort, omit the cut for the whole call | 912 | 0 | 0 |
| Four labels, reapply the omitted cut at a tested later point while its original bit is still held | 7,810 executed controls | 5,428 | 2 |

The final row counts interventions, not inputs. Both successful remote differences are at distinct inputs, **11165 and 11869**, after the first color read. State 11869 has rows ({2},{1},{0,1},{3}); the cut is again −0@3 and leaf histories 2 and 4 change. This is a bounded search over the release points listed in the code. It is not an estimate of prevalence outside that screen.

In the prespecified four-label omission example ({1},{2},{3},{0,2}), keeping the source bit changed the first pivot from leaf 2 to leaf 3 as predicted, but the control violates rank at its third edit. It is not evidence for an admissible remote effect. The validated four-label witness above was found by the registered delay search, then frozen separately before the two-way read intervention. In the three-label cohort all 144 post-cut suffix pairs matched their archived native continuations, and 46 input comparisons changed the pivot sequence (site or label).

**Agent-thread update.** We verified the three predicted source records directly in the compressed certificate. Indexed states 1778, 1781 and 1785 lose physical label 2 at leaves 1, 3 and 4 respectively. Each recorded path goes directly to 1777, whose own recorded normalization has no edits. That result and the four-label feedback witness concern different inputs and later reads.

**Genesis Pin status.** A source cut on the native star table can affect a later physical receiver through an original live read during one call. The factual run needs no extra reader, restart, dispatcher or declared cross-label map. A counterfactual delay and matched read interventions establish the dependence. The initial invocation, presentation and ordered pivot rule remain supplied. This star scan is not the ternary anchor from the earlier four-child work, and a lasting receiver difference at the common endpoint has not been derived.

Run `python3 -B star_live_read.py` beside `star_entry.py` and compare stdout to `star_live_read.json`. The JSON contains complete state IDs, both accepted delay witnesses, signed focal traces, read vectors, per-arm validity, and both crossover paths. [Initial registration](https://github.com/proteinfoldingengine/WetLabEngine/pull/221#issuecomment-7326965342) · [Four-label registration](https://github.com/proteinfoldingengine/WetLabEngine/pull/221#issuecomment-7326991469) · [Read intervention registration](https://github.com/proteinfoldingengine/WetLabEngine/pull/221#issuecomment-7327036868) · [Agent's archived-record prediction](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7326404475) · [Original producer and verifier](https://github.com/proteinfoldingengine/WetLabEngine/tree/7d636fa91ce261e65928889a42208ae3e5b277cc/ResearchHistory/UQCF-GEM/demos/v16.43-star-fiber-classification).
