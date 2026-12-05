# A remote membership determines a later leaf write after the intervening mark is gone

Two complete, unchanged M6→M9 calls differ initially at exactly **one incidence among 81 sites**. Row 0, nested site 1, holds role 7 in one preparation. All 60 starting leaves and the complete receiving branch at site 41 agree. In the absence arm, M6 gives that receiver a temporary holding of role 0. The original M9 clearance reads it during two successive losses. After the marker is permanently erased, the receiver retains a different assignment of roles 4 and 5 to two leaves. **Later in the same invocation the common loss of role 5 makes the inherited worker give role 6 to leaf 43 versus leaf 44.** It finds the recipient by reading which leaf currently holds 5.

The two arms pass the unmodified archived per-record and nested verifiers for their own prepared inputs. They share the 20-row, ten-guard, eight-role dimensions of the largest registered case. The initial rows are prepared. The target permutes roles 1 and 3 in the ordinary guard constructor and uses shift 2. Both arms receive exactly the same target, priority, ordering and invocation. These target choices matter. With the exact registered target, clipping cannot change any untouched receiver's sequence of descendant clearances in this shape. The proof is below. Independent review of this follow-up is pending.

## The two runs

| Receiver event | Exterior row holds {2,5,6} | Exterior row holds {2,5,6,7} |
|---|---|---|
| Opening two proposed receiver losses | Cover rank five twice. Clipping adds 0 before the first emitted loss. | Cover rank four. No clipping layer. |
| Clear 2 at leaf 43 | Choose 0 from spares {0,4,5}. | Choose 4 from {4,5}. |
| Clear 3 at leaf 44 | Choose 4 from {4,5}. | Choose 5 from {5}. |
| After the extra 0 disappears | Clear 0 at leaf 43 into the sole spare 5. Leaves 42–44 hold (1,5,4). | Leaves hold (1,4,5). Role 0 never entered the receiving parent. |
| Later common clearance of 5 with sole spare 6 | Leaf 43 gains 6 and loses 5. | Leaf 44 gains 6 and loses 5. |
| Returned receiver leaves | (1,6,4) | (1,4,6) |

The receiver's unmodified *proposed* parent word is −2, −3, +6, −5 in both arms. Its emitted word in the clipped arm is +0, −2, −3, −0, +6, −5. The other arm emits the original word. The receiver never reacquires 0 after the −0. Immediately before the last clearance (nested frames 277 and 262) the **entire** tables agree except for the placement of 4 and 5 at leaves 43 and 44. The pending role, parent, spare and all other holdings agree. The unchanged clearance searches the live descendants for role 5, which appears at just one leaf. Only those same two sites differ at return. The runs perform 299 and 284 primitive nested edits. [Exact read operands, full-record digests and controls](relay.json) · [Executable replay](relay.py)

Each leaf's original 2 or 3 moves upon its first loss, in both arms. For a matched-custody control, place one original at every initial incidence in the narrower table and gain exterior 7 empty in the other arm. This is legal since the outer root holds 7 and no descendant of the source holds 7. All **130 individual original owners** agree before the last clearance and at return. The moving role 5 at that clearance has zero original mass on either affected leaf. If instead each arm is independently initialized with one original at every occupied incidence, the wider preparation contains an extra original at the exterior parent. Neither initialization changes the worker's path, since the worker reads holdings. Exchanging the two empty-of-originals sibling leaves identifies the terminal holdings and transported grades. A labeled receiver distinction and an actual subsequent native read have been obtained. An unlabeled terminal topology change does not follow.

## How one exterior bit changes the receiver

The starting rows, in fixed zero-based parent-row order, are

```text
256 234 247 347 035 126 346 157 014 013 12345 027 167 567 156 045 046 125 036 237
```

Each string lists the roles held in one row. The second arm adds only 7 at row 0. It is larger than 2,5,6, so the initializer assigns identical roles to the three leaves of that row in both arms. The first ten rows have cover rank three, and both complete starting tables have rank four. M6 first moves row 10 toward {1,4,5} by losing 2 and then 3. Of the 70 four-role subsets, 69 contain at least one of the other 19 triples. The sole exception is {1,3,4,5}. The replay checks all 70. With receiver {1,3,4,5} and then {1,4,5}, that exception too contains a whole row. No four-role hitting set remains, and the lexicographically first minimum cover is {0,1,2,3,5}. In the exterior-gain arm {0,1,3,7} hits every row at both frames. Both source tables and ranks are verified directly.

The original M6 `clip → shadow → packet` therefore installs 0 at rows holding 1 in the first arm. At the receiver it is added at nested edit 3. The receiving leaf transfers its role-2 original at edit 8. Site 1 has made no edit in either emitted history before the first receiver clearance. The source distinction is present at preparation. This chronology credits the stock construction with producing and consuming a protective mark. It supplies no earlier executed source contraction that delivers that mark. The later read after erasure, in contrast, operates on the leaf holdings produced within the same nested execution. [Archived parent construction and M9 consumer](../../../../../demos/v16.54-parent-support-connectivity/mechanisms.py) · [Inherited clearance](../../../../../demos/v16.53-four-child-boundary/producer.py#L35)

The 19 exterior triples were found using a finite set-cover search. The assignment of triples to slots and the exterior gain were selected by search after freezing the construction. This is an existence witness. No optimality, frequency or uniqueness of the preparation is claimed. [Initial registration](PLAN.md) · [Persistence registration](PERSISTENCE_PLAN.md) · [20-row construction and predicted read](TWENTY_ROW_PLAN.md)

## Why the exact registered numerical target cannot do this

Fix the registered h=3, q=4, k=8, 20-row guard transformation, its ordinary priority, and a receiver with the same initial row in both calls. The argument permits arbitrary admissible exterior preparations. A clearance word counts the active loss, its selected spare and affected leaf, in local order. Its position among edits elsewhere is outside the claim.

1. **Only one kind of peak mark.** Every row has at least three roles throughout the preliminary route. Rank above five would require every three-role complement of a five-set to contain a whole row, demanding all 56 triples. At rank five there is a five-cover containing both 0 and 1. Otherwise each of the 20 triples chosen from {2,3,4,5,6,7} would have to be a row. Those triples exhaust all 20 slots and have a four-cover. Thus at every peak the numerical rule chooses 0 and 1, adding only 0 to rows holding 1. Each shadowed vertex has a four-cover (discard 1 from the selected cover). The join gains before losing, so no intervening state exceeds the larger endpoint rank. A single clipping layer suffices.
2. **During replacement the only extra incidence at any row is 0.** In each join its presence at an enriched vertex requires 1 or a genuine raw 0. At the original ten guard destinations the target is a triple in {3,4,5,6,7}. All requested gains precede all losses. If 1 was absent, no added 0 is possible. If 1 was present and 0 absent, an extra 0 can be acquired and erased before any active loss uses it. On the transition that removes 1 the final row lacks both 0 and 1, and the join removes 0 before 1. If 0 was initially present, its required loss can be delayed, but only after the target gains and no later than immediately before the loss of 1. Its other available spares at that loss are unchanged. After a real clearance of 0, extra 0 pulses before 1 is removed are inactive. All later losses see the original holdings. This preserves both the selected spares and their leaf addresses.
3. **The remaining replacement targets contain 0.** They are the full palette or {0,1,2}. At a row initially lacking 0, it is the first requested gain. Any earlier extra 0 is inactive, and the real 0 is retained through all losses. A row already holding 0 cannot obtain a second copy. The full permuted-target checkpoint has rank four. Beyond it the original reorder swaps rows by gaining the union before losing the excess. None of the swaps has rank above four, and all start from the same completed parent table. The remaining common local parent word acts on identical descendant assignments.

It follows that the registered numerical target can respond to an exterior change at parent level but cannot transmit that change into a different clearance word at an initially identical receiver. The receiver may still act at a different global frame. An independent finite calculation lets *every* eligible 0 pulse appear, disappear and repeat while any raw row remains fixed. It also permits all eligible overlays at both ends of every raw move and uses the stock joins' ordering. Across all 219 admissible starting rows and all 12 different replacement targets, every one of the 2,628 start/target pairs yields only the original clearance word and assignment at the unmarked checkpoint. The argument uses the ordinary priority on numeric roles. Applying a common relabeling to the target while keeping that priority is a changed input. [Finite check](guard_control.py) · [Counts](guard_control.json)

## Why the receiver’s original units have the same terminal owners

Consider originals initially held at an identical receiving parent or its leaves in two legal M6→M9 runs with the same target, slots and hierarchy. Fix one such original of role x. During replacement the raw receiver row moves once toward its assigned row, gaining before losing. If x belongs to that assigned row, it remains present at every raw vertex up to the permuted-target checkpoint. Each clipping layer only enlarges a peak vertex, and every join retains incidences common to its endpoints. By induction over layers, x stays continuously present. If x is absent at the assigned row, it must have disappeared by the checkpoint. The checkpoint survives every layer because its rank is at most q. From there the two parent paths coincide: swaps between permutations of the same target use a union join of rank at most q along its entire length.

Until the receiving parent loses x, M9 leaves the original at its initial site. On the first parent loss of x, any descendant holding x clears it into that parent before the parent loss moves all its x originals to the common outer root. Gains create empty holdings and the outer root retains these units. Thus the receiver-issued original's terminal owner depends only on whether the parent ever loses x. The checkpoint and common suffix determine that answer in both arms. This argument covers originals initially on the shared receiving branch. Equality of all 130 owners in the matched whole-table example above was checked separately.

## Rejected and distinguishing controls

- In the first predicted 20-row fixture the extra 0 was consumed, but the clipped 2→0→4 and direct 2→4 histories agreed again immediately after erasure. That case identified why a second active loss was needed.
- With 21 rows and ten guards the producer gave a lasting difference and both nested paths were legal. The full verifier rejected **both** records for the prescribed guard assignment and its phase boundary. The producer uses the final ten slots while the verifier expects slots ten through nineteen. That trial is excluded from the positive result. A separate exploratory 22-row, eleven-guard padded construction passes both original verifiers. The main proof and witness use twenty rows and ten guards.
- On the main starting tables, retaining the registered numerical target yields identical receiver clearances even when only the first arm clips. With the target role permutation alone (original shift 1), the mark changes the returned assignment but the subsequent 5→6 read is absent. With shift 2 alone, both arms have that read but give it the same leaf. With both prepared settings the common read occurs at opposite leaves. These are actual full-call comparisons.

## What remains unresolved

The exterior preparation, hierarchy, common target, numeric priority and outer invocation are supplied. The result closes a narrower gap: a single exterior membership can determine which leaf an inherited operation subsequently writes, through an internally generated intermediate holding, even after that holding has vanished from its parent and descendants. The next source question is whether an **executed** source loss on a common preparation can create the distinguishing input to the receiver, with the same object and consumer, without supplying the initial difference or its ordering.

## Reproduce

From the repository root with Python 3 and Git history containing the bound v16.53 commit:

```sh
d=ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver
out=$(mktemp -d)
python -B "$d/relay.py" > "$out/relay.json" && cmp "$d/relay.json" "$out/relay.json" &&
python -B "$d/guard_control.py" > "$out/guard_control.json" && cmp "$d/guard_control.json" "$out/guard_control.json"
```
