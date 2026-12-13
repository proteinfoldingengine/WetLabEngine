# Does an existing rule restore parent support before a child write?

The eight-site tree and two mirror fixtures are those of [PR #234](https://github.com/proteinfoldingengine/WetLabEngine/pull/234). The [contract](CONTRACT.md) was frozen at `36de956a3f17cebbca6e50396b92039c0e70b2bc` before this replay. Both original producers and the recursive-path verifier are pinned to `63bdb1e6c38b13385213e3003b1415374914afb4`.

## The live M1 delivery

The stock M1 caller took the fixed pair (write 0 where 1 was held) and visited the rows in their supplied order. We imposed each experimental edit once on the actual in-progress path at a return from a successful primitive write. The packet then continued on its original object and loop cursor. A sham intervention gave exactly the untouched path. This hook is an external diagnostic intervention. It earns no self-initiation credit.

All 420 ancestor-first numberings for each of two mirrors were tested. In all 1,164 eligible windows, after the parent lost 0, the queued child received 0 and the parent still lacked it when the packet returned. In a separate mask control, clearing label 1 from the pending child's live row still allowed delivery in every window. The original loop uses the entry snapshot to choose rows and the current table to perform each addition. No call to the v16.52 normalizer was observed on these packet executions. The ordinary packet's function body has no tree, inspection of parent support, or dispatcher for such a call.

An exploratory comparison added after the initial sweep found 720 windows in which removing 0 returned the **entire table** to its original packet input. Continuing that running packet and starting an ordinary packet from those identical holdings gave different endpoints in all 720. The initial marker snapshot was also identical by content. The running packet had passed the parent in its traversal. The pair of runs therefore cannot be described by a continuation that reads only the table and the label pair.

## A conditional positive result from an existing caller

We converted the matched physical holdings to the ranked, depth-first representation of the archived v16.52 normalizer and supplied its tree, measured target profile, priority and entry call. Its two arms had identical target profiles and child holdings and differed only in whether the parent held 0. Both possible states of unrelated site 5 in the window were included. The root's target coordinate was 1 throughout. Under that condition the original `root_expansion` code visits all labels and adds each one missing from an immediate child of the root.

Across **2,304 paired presentations** (two mirrors × two site-5 conditions × 24 sibling orders × 24 label priorities), both arms passed the original full-path verifier, 4,608 checked normalizer paths. In every missing-parent arm, root expansion restored 0 at the parent before the marked child actually gained 0. The ordered edits of the two arms became identical on omitting exactly the one extra parent addition; immediately after that addition, the full tables and remaining paths coincided at the aligned positions. No parent or child address was passed to the normalizer. The target profile does request expansion at the root, and the repair is a consequence of this general expansion rule.

For example, in the original physical fixture, with default sibling and label order and rank profile (1,1,3), the restoration was the first edit. The marked child 4 received 0 at edit 7; with the parent already supported the same child gain was edit 6. The intact normalizer runs yielded zero instances of a later parent loss followed by restoration and then a new gain at the marked child. All comparisons and counts are within the stated finite domain; mirror and ordering presentations are not independent samples.

## What this establishes

There is already an operation that can restore the missing support and legally reach the child in its own execution. The original M1 packet did not launch it, and starting a separate normalizer did not inherit M1's pending write. This test supplies the initial removal. It does not derive dispatch, a receiver-side record of origin, or a physical event. For a further positive on this route, an inherited operation must actually receive and use the live distinction during the pending delivery, with no new call, representation adapter or supplied choice of when to hand over.

## Reproduce

With the two demo directories checked out at the pinned revision, run:

```sh
python3 -B replay.py /path/to/v16.54-parent-support-connectivity /path/to/v16.52-recursive-ternary-composition > replay.json
cmp replay.json result.json
```
