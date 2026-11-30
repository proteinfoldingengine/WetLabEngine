# A receiver’s retained label determines whether it gets the next write

A prepared change at a source leaf can determine which of two labels a different leaf keeps. The unmodified recursive worker subsequently reads that holding when it chooses where to write. The receiver’s local history distinguishes the two preparations after its second change, even when the order of sibling visits and the ambient label enumeration vary. Both preparations end with the same complete membership table. All statements about an ordered sequence refer to the algorithm’s successive membership edits.

## Setup and inherited assumptions

We use the v16.53 normalizer and its verifier with a prepared, ordered presentation of a finite rooted tree. The two outer rank-two ternary ancestors of [#200](https://github.com/proteinfoldingengine/WetLabEngine/pull/200) share just one label with their respective anchoring leaves, first `b`, then `a`. They promote those labels on descent and pass the local enumeration `(a,b,c)` to the region R. R’s children are the receiving subtree H with holdings `{a,b}`, the source leaf S with either `b` or `a`, and a leaf with `c`. Each matched pair changes only S’s initial singleton. The prepared outer holdings, recursive worker, its invocation and the tree are inputs. [#201](https://github.com/proteinfoldingengine/WetLabEngine/pull/201) tackles continuation after return with a new rule on a different preparation.

## Why the next tip receives a write

R has child widths 2, 1, 1 and cover rank two. Its canonical allocation uses a two-label cycle. H occupies the entire cycle in every position, so H’s target roles in local palette order are always `(a,b)`. Exactly one pair of children overlaps. Its sole common label becomes H’s first role, giving `(b,a)` for S=b and `(a,b)` for S=a. H’s width is smaller than R’s three-label palette, so the worker reaches H’s transport call under every visit order.

For S=b, the call must exchange the roles. The only spare is c. The stock helper replaces a→c, then b→a, then c→b. Each replacement requires its destination to be absent from H and collects the current sites holding its old label. It adds the new label at all collected sites before removing the old one in reverse order. For S=a the roles already match the target and this call makes zero edits. These conclusions depend on unique overlaps and widths. They hold for any simultaneous permutation of the sibling orders and the ambient label enumeration in this construction. [Stock implementation](../../../demos/v16.53-four-child-boundary/producer.py#L108-L184)

In the small H, two tips each carry a distinct singleton. Call the initial a-holder U and the b-holder V **at transport entry**. The worker clears a at U and H, then adds a at H and V, removes b at V and H, and finally relabels c to b on H and U. The next tip after clearance is the one currently holding b. Among 670 matched presentations, the complete 12-edit block occurred in every active path and was empty in every comparison path. The clearance tip was X in 335 active paths and Y in 335. Each complete pair reached the same verified endpoint, with peak rank deviation at most one. The panel covers all 432 sibling presentations at one palette and all 120 palette orders at two tip orientations, with two duplicates removed. [Replay](replay.py) · [Counts and representative primitive path](expected.json)

## Can a receiver read the difference locally?

Give H a wide child W with two disjoint singleton tips and a narrow leaf N. Both H and W hold a and b. H now has cover rank one, so the native expansion first fills N to `{a,b}`. Trimming the width-one leaf keeps the first role inherited from S. Thus N’s third observed holding is **b when S=b and a when S=a**, independently of the ordering. Holding observations here start with N’s initial state and advance only when N changes.

| Initial N | S=b, first five holdings at N | S=a, first three holdings at N |
| --- | --- | --- |
| b | b → {a,b} → b → {a,b} → a | b → {a,b} → a |
| a | a → {a,b} → b → {a,b} → a | a → {a,b} → a |

The earliest distinguishing holding is the third in each matched pair. Within a known preparation one can compare the first and third singleton for equality without naming either label. If the initial label is unknown, that equality by itself does not identify S across the two rows. The initially-a variant also shows that N can **acquire and retain** b before the subsequent replacement uses it. Recording these changes for analysis requires local history. The worker only needs the current holding for the subsequent write.

At the start of H’s transport in the active arm, a occupies H, W and one W tip. The b footprint includes H, W, the other tip and N. Consequently W is the first proper descendant to receive c, N necessarily receives a in the middle replacement, and W is the first proper descendant to receive b in the last replacement. All 20 edits occur in the outer path. N’s third holding and its next two active changes matched in **983 paired presentations for each initial singleton**. Each panel covers all 864 sibling orders at one fixed palette plus all 120 palettes at a fixed sibling order, less one duplicate. The S=b and S=a arms reached the same terminal table in every pair. The two starting-label panels reuse presentations. The initially-a variant extends the prospective initially-b test. [Wide replay](live.json) · [Earliest local observations](early_record.json)

Across whole paths for initially-b N, the sets of named words at N were disjoint across the tested arms (five possible words in each). W had 36 possible named words in each arm, also disjoint. Histories of cardinalities alone can coincide across presentations at either site. Holding identity across changes matters. [Full-word assay and collision examples](local_words.json)

## Causal controls and limits

- **Swap the two tips.** At the boundary before b→a, exchange only the two tips’ b and c holdings while holding traversal, target, roles and head fixed. The next tip write switches addresses. The complete eight-edit suffix agrees in physical coordinates with the unmodified run of opposite tip orientation. A sham intervention recovers the original suffix. Refilling vacant a blocks the next stock replacement before any writes in all 12 independent order and encoding checks. [Intervention](live.py) · [Vacancy control](expected.json)
- **Change N alone.** At that same boundary in the wide helper, change only N from b to c. The stock worker now leaves N untouched during b→a and rewrites it during the final c→b. With the sham it rewrites N during b→a and leaves it untouched during c→b. Both starting states have the same verified ranks. These interventions verify the native suffix from a diagnostic splice. All paired source runs above are unmodified full paths. [Intervention and verifier](early_record.py)
- **Control the exterior.** A separately prepared stop case gives the entire H subtree the same physical history up to and including its first four transport edits. It then performs zero further H transport edits, compared with eight in the active case. The two cases have different exterior-derived target roles. Local clearance alone cannot be used as a general rule for invoking the next replacement. [Stop witness](expected.json)
- **Remove the worker’s routing rule.** On the three-site state graph following clearance, fix the derived endpoint assignment and require exact tip cover rank two, nonempty holdings and containment. The unique shortest path takes six edits and V is the first tip written. The six necessary edits form an ordered chain: H gains a; V gains a and drops b; U gains b and drops c; H drops c. A legal eight-edit detour writes U first. If one unit of rank excursion is allowed there are 20 shortest paths and either tip can be first. The worker takes eight edits and agrees with the unique exact shortest path on all four tip edits. Thus arbitrary admissible evolution does not uniquely force the worker’s choice. [Independent exhaustive state graph](admissibility.py) · [Paths and counterexamples](admissibility.json)

## Historical provenance and replication

The v16.52 scientific certificate contains 7,236 cases. Of these, 1,860 successful cases pass a structural screen for a ternary rank-two site with an internal width-two child. The published script regenerated the entire stored path exactly in all 1,860. In 29 of them it found a two-role reversal with one spare and checked every intermediate replacement against current holdings, plus the full stock path verifier. For example, zero-based case 266 contains a 14-edit block in a 20-edit path. This establishes historical execution of the mechanism. The paired preparations, local predictor and interventions above are new experiments. [Historical evidence and certificate hash](historical.json) · [Archive screen](historical.py)

Run these commands from this directory in a checkout containing the stock demos and the v16.52 certificate. Use regular Python 3 with assertions enabled. Each command should exit successfully without a difference.

```sh
set -eu
for pair in replay:expected admissibility:admissibility live:live historical:historical local_words:local_words early_record:early_record
do
    output=$(mktemp)
    python3 -B "${pair%:*}.py" > "$output"
    cmp "$output" "${pair#*:}.json"
    rm "$output"
done
```

The predictions are recorded in [the original plan](PLAN.md), [admissibility plan](ADMISSIBILITY_PLAN.md), [live-holding plan](LIVE_HOLDING_PLAN.md), [whole-word plan](LOCAL_WORD_PLAN.md) and [early-record plan](EARLY_RECORD_PLAN.md). The positive conclusion is conditional on entering the inherited recursion with these holdings. It determines which site is written inside the running process. The open question is whether the changed receiver’s holdings can enable a further operation after that process returns. Common terminal holdings erase the source distinction in these preparations.
