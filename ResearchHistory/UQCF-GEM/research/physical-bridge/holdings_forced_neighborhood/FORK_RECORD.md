# A retained label controls which clone can run at the same inferred geometry

This is an exploratory extension of the [published 13-site fork](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7257576806) and [stock replay](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7257772190). The fixture is constructed, the clone commands are supplied, and the producer has shared access to all rows. This unnumbered experiment has not undergone independent scientific review.

## Matched prior, fixed probe

Start both histories from the same 13 rows. The supplied preparation commands (8,10) and (8,11) both first add label 2 to Y. Both force precisely the same named tree, in which X has parent B. On their second primitive edit they leave different auxiliary labels at Y. Every other row, both complete membership footprints of X's own labels, the unique named tree, and cover four agree. The endpoints differ by one substitution at Y (two incidence bits).

| Y after preparation | Same supplied probe (9,11) | Compatible trees during probe |
|---|---|---|
| {2,8,9,11} | Producer refuses. There is one demand and no slot. | 1 |
| {2,8,9,10} | Producer writes {5,8,9,10} at Y. The final parent of X is A. | 1 → 0 → 1 |

The record has a specific causal role. The probe requires a row holding 9 without 11. Y is the only possible such row. The donor demand is identical in the two cases. Erasing the auxiliary tag in either preparation recovers the same observed state after the first primitive. The reflected comparison exchanges A and B.

## Exact domain of the result

Keep the other 12 rows fixed and let Y hold {8,9} plus any subset of {2,5,10,11}. This gives 16 assignments, including controls beyond the four reachable preparation endpoints. Two enumerators agree on the complete named tree sets at every assignment. All 16 have cover four.

| Y holds, among {2,5} | Compatible trees | Possible parents of X |
|---|---:|---|
| Neither | 2 | A and B |
| 2 alone | 1 | B |
| 5 alone | 1 | A |
| Both | 0 | None |

The table follows from containment and the child bound. A, B, C and D must occupy R's four child positions. If Y holds both markers it fits under none of those nodes. With at most one marker, Y can contain at most one other proper site's holdings and consequently cannot have children. The original six fixed children below A and B then leave one position under each for X and Y. Labels 10 and 11 change none of these constraints.

For each of the four commands (u,v) with u in {8,9} and v in {10,11}, one fixed donor produces one fixed demand. Y is the sole eligible slot exactly when v is absent there. Each command passes at eight of the 16 assignments and the producer refuses at the other eight. This even includes assignments with zero compatible trees because M4 reads holdings without a tree argument. The empty command sequence passes throughout. The archived campaign verifier checks all successful traces. It does not certify M4 refusals. On a fresh refused probe it reports “unjustified sufficient-condition refusal.” In a two-command call that has already written on its first command, it also reports “refusal changed state.” The script checks these diagnostics, the actual path, and the slot criterion separately.

## Which continuations are possible?

The first successful command on the published prior reaches one of four states carrying one geometric marker and one auxiliary label. From any such state, two of the four commands are refused. Repeating the successful preparation produces no edit. The remaining command keeps the auxiliary label and replaces 2 with 5 or 5 with 2. Thus the four states exhaust the completed nonempty command histories in this restricted family when successive calls are allowed. The auxiliary label is conserved after the first command. If one additionally requires at least one compatible tree at every primitive frame, each of the four reached states has only unchanged admissible continuations in this family.

For the parent reversal in the table, the producer first adds 5 to Y and then removes 2. Its intermediate holds both, which gives zero compatible trees. Reversing those two edits would instead pass through {8,9,10}, with two compatible trees. This alternative keeps cover four and restores ambiguity temporarily. The full stock verifier rejects the altered path because its addition-before-deletion rule is part of the trace contract. The same test passes in all four directed reversals. A shift in decoded parent at the endpoints does not establish a continuously realized edge change. The [earlier edge-continuity argument](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7257937598) considered a fixed actual tree and individual parent changes. Here the obstruction is already visible at an actual intermediate holdings state with no compatible tree at all.

## Connection to the archived automatically generated second relocation

[PR #181](https://github.com/proteinfoldingengine/WetLabEngine/pull/181) recomputes an eligible relocation from mutable group widths inside an invoked M5 balancing loop. M4 instead iterates over the supplied operations. On the fork the stored tag determines the response after a probe is issued. These dispatchers supply no map from the M5 record to issuance of that M4 probe. In particular, adjoining a disjoint record while leaving the fork reflection free cannot select an arm equivariantly. Apply the reflection on the fork and the identity on the disjoint record. This fixes the combined prior and still exchanges the arms. A linkage that breaks this symmetry would have to participate in the inherited rule.

## Reproduction

Use CPython with SymPy, with assertions enabled, from this directory. The script imports the unchanged producer, verifier and both tree enumerators through the parent experiment. It checks all 16 assignments against all four commands, the 16 empty-sequence controls, every two-command history from the published prior, and all four altered-order rejections.

```sh
python -B fork_record.py | cmp - fork_record_expected.json
```

This is a follow-up chosen after exploratory command screening. Histories using the remaining ordered label pairs, edits to other rows, and other inherited mechanism families are outside the four-command closure argument.
