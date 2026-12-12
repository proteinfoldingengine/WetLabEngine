# Bounded native exchange comparison

The original v16.43 and v16.53 routines execute the same completed exchanges on all 24 packed four-leaf starts, although they serialize each exchange differently. At every tested strict-loss boundary, each routine's entire remaining path is reconstructed by restarting that same routine from the adopted state alone. The original fixed quiet receiver still changes in all six transported presentations.

This is a positive source-level identification of an inherited exchange and a precise limit on its interpretation: the observed continuation does not establish selection by the loss record. It is not a new physical interaction law. `native_bridge_status=NOT_DERIVED`; `complete_native_example_qualified=false`.

## Exact result

| Independently reconstructed object | Result |
|---|---:|
| Complete packed starting universe | 24 |
| Normalization paths per original routine | 24 |
| State occurrences per routine, including initial states | 208 |
| Primitive edits per routine | 184 |
| Matching completed four-write exchanges | 46 |
| Matching full strict-loss receipts | 46 |
| Continuing shared receipts | 23 |
| Continuing receipts with different next primitive | 23 |
| Terminal shared receipts | 23 |
| Complete suffix reconstructions across both routines | 92 |
| Identical complete prior paths at a shared receipt | 0 |
| Fixed transported quiet presentations | 6 |
| Presentations where designated quiet receiver changes | 6 |
| Complete active/quiet control receipts | 12 |

These are counts of path occurrences, not a census of all nonpacked states or all legal graph edges. Exact paths, full receipts and the complete finite universe are compared; totals alone are not the verification criterion. All scientific output is in `results/PACKET.json`, `results/VERIFICATION.json` and `results/CONTROLS.json`. The controls file records actual rejected mutations and the restored baseline.

## One concrete shared receipt

From start `[5,3,17,9]`, both routines reach the strict loss `[7,5,17,9] -> [3,5,17,9]`, deleting vertex 2 from view 0 and increasing cover from 3 to 4. v16.43 next adds vertex 4 to view 3; v16.53 next adds vertex 3 to view 2. Both complete the same next exchange and reach internally constructed target `[3,5,9,17]`. Their full prior paths differ.

The named original v16.53 `cross` comprises two original `replace_role` calls; every intermediate write is adopted. The code does not make a two-gain simultaneous event or a physically atomic batch. For this packed family, restarting from the adopted state recreates the same suffix separately in each routine without the atomic receipt or earlier history. See CONSTRUCTION.md for the induction and limitations.

## Unchanged quiet control

Parents are `[-1,0,0,0,1,1]`. Active `[1,23,47]` and quiet `[5,23,43]` both reach `[1,23,43]` after the respective original atomic losses of vertex 2; the designated receiver initially holds 23. The complete receipts distinguish active and quiet triggers. In the original v16.53 quiet continuation, that receiver first changes at step 4 in every transported view presentation. The test preserves both the original vertex topology and the transported palette order.

## Provenance, independence and scope

The seven original source files are byte-identical to archive commit `0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8`; see SOURCE_MANIFEST.json. Scope, known exploratory findings, positive construction, schema and source inventory were committed before this packet's first scientific execution at `7a388f289061d52cad07387a333d549d65161fd9`.

The primary invokes unchanged enclosing normalization APIs. Source inspection establishes historical public-campaign membership, but this bounded packet does not rerun either complete public producer. Preparation, API entry, receipt extraction, coordinate adapters and restarts are supplied audit operations. The independent checker imports neither those original scientific modules nor the primary; it reconstructs using explicit sets, permutation transpositions, independent cover enumeration and analytic role-transfer equations. It inspected the receipt specification and v16.53 role equations; it is a separate implementation, not the external Gemini reviewer.

Already-known results from Part 2 are documented in PRIOR_KNOWLEDGE.md. Their disclosure prevents this verification from being represented as a new exploratory discovery. PR #288's earlier three-leaf results and review remain unchanged. This draft PR #289 is stacked on its additive takeover head.

## Reproduce and review

From this directory, with Python 3.12 and no external scientific dependencies:

```bash
python primary.py --output-dir /tmp/native-exchange-results
python independent_verify.py --results /tmp/native-exchange-results
python rejecting_controls.py --results /tmp/native-exchange-results
```

GitHub Actions verifies every frozen source and scope object, freshly reproduces all three deterministic result files byte for byte, then sends the exact bounded argument, source closure, results, code and same-run evidence to Gemini. The reviewed commit, actual raw verdict, requested/returned model, workflow run, artifact archive and publication receipts are recorded through [PR #289](https://github.com/proteinfoldingengine/WetLabEngine/pull/289). At this scientific submission, external review is pending; local agreement alone does not confer acceptance.

No complete inherited foundational stack was run. The PR remains draft and unmerged; no stage is CLOSED/CERTIFIED. `full_stack_validation=false` and `automatic_physical_promotion=false`. A successful bounded review does not establish empirical truth or physical identification.
