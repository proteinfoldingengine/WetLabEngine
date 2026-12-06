# Same fine holdings, different original grade, identical native clearance

Two complete v16.54 M9 calls begin with the same named holdings and one original unit at every occupied incidence. At a later cut, **all 19 sites again have identical holdings**. In one call the original unit of label 0 born at leaf 14 is still there. In the other call it has already reached the root, and leaf 14 has regained label 0. In both calls the unchanged worker adds 3 at leaf 14, removes 0 there and removes 0 at parent 13. The exact P1 mass moved from the leaf is respectively one and zero. All 13 fine frames from the decision to return agree. This answers the [scope review](https://github.com/proteinfoldingengine/WetLabEngine/pull/224#issuecomment-7353730266) with a case where custody still differs at the moment the worker acts.

A second result locates priority dependence even with the entire physical parent path fixed. Two encodings of the original reference start with the same full fine state and generate the same 36 physical parent edits. At leaf 14 they select different spare labels. One parent edge later, one execution writes at that leaf and the other proceeds directly to the parent deletion. The prescribed parent path alone therefore cannot recover the fine trajectory of this worker across presentations.

## Where the original goes

Both calls use identical target rows, label order, floors, tree and initial state. They differ in the supplied guard shift, 3 versus 4. The target is a rearrangement of the six registered target rows. M9 computes its parent path and applies the same inherited clearance throughout. Both complete records pass the stock verifier. The P1 measurement is a separate replay of those exact edits. Each initial occupied incidence has one unit; a new holding starts with zero. On every loss the code tracks individual originals and checks their combined mass at every remaining address against the pinned `Pruning.aggregate`.

| Observation for label 0 | Shift 3 | Shift 4 |
|---|---|---|
| Early custody of the original at leaf 14 | It stays at 14 | At parent boundary 4 the clearance sends it to 13, then the parent loss sends it to the root |
| Regain at leaf 14 | No regain needed | At boundary 33 the leaf receives 0 with zero originals |
| Common cut at parent 13 | Boundary 26 | Boundary 40 |
| Leaf holding just before clearance | {0} | {0} |
| Actual edits | +3 and −0 at leaf 14, then −0 at parent 13 | Identical |
| Original mass moving from leaf 14 to 13 | 1 | 0 |
| Original mass then moving from 13 to the root | 2 | 0 |

At parent boundaries 22 and 36 respectively, the full states already agree and begin an identical 17-frame fine suffix. The next tested leaf, 15, also releases one versus zero originals while receiving the same label 4. Boundary numbers locate edits for replay. The clearance chooses the recipient from the current proper-descendant membership; its input has no P1-grade argument. A hypothetical custody-sensitive rule has a live distinction available in the modelled original owners. The implemented read gives the same answer in the two arms. [Full witness and exact transport](full_witness.json) · [M9 dataflow](https://github.com/proteinfoldingengine/WetLabEngine/blob/ce729cab9169f860399f7f5745d1c37f44af50eb/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/mechanisms.py#L296-L323) · [Typed P1 map](https://github.com/proteinfoldingengine/WetLabEngine/blob/ce729cab9169f860399f7f5745d1c37f44af50eb/ResearchHistory/UQCF-GEM/foundational-closure-verification/lineage.py)

**A criterion for positive tip grade.** At a completed parent boundary a tip's original for label x is still there exactly when the tip held x initially and its parent has retained x at every parent boundary since entry. A tip loses x only during clearance for its parent's deletion of x. Gains bring no originals down. At the first parent loss of x, an original still on the tip is moved first to the parent and then to the root on that edge. The criterion is exact on M9's two-level geometry with these original-unit rules. It distinguishes membership at one boundary from uninterrupted retention. For the earlier leaf-17/18 witness, neither tip held 3 initially. Both of the demonstrated tip losses of 3 carry zero original units; both subsequent parent losses carry the original born at 16. [One-incidence scan](custody.json)

This also explains a limitation of monotone guard replacement. If a row is replaced once by adding missing target roles and deleting surplus roles, an original tip role survives that segment exactly when the target row retains it. Starting from identical tips, two such replacements ending at the same row preserve the same tip originals. A common later parent word preserves that equality. This argument applies to the monotone segment and common continuation. Clipping or an intervening loss and regain requires checking the actual word.

## Exactly when the earlier opposite-tip result occurs

Write ≺ for physical labels' order of presentation. Among the 72 encodings with equal initial leaves between the original reference and its one-incidence variant, the opposite-tip response to the matched cut of 3 occurs exactly when

$$\{0,1\}\prec 2\prec\{3,4\}.$$

Either order inside each brace is allowed. Here is the reason. At parent 16 the original guard worker temporarily assigns the lexicographically last of the three pairs {2,3}, {2,4}, {3,4}. These are the last two of the three labels in ≺. The stock path adds missing roles before deleting surplus roles. The 240 complete paths used in this comparison all equal the preliminary guard paths; clipping changes none of them.

If 2 belongs to that target pair, the variant adds it back before trimming the row. Its descendants are unchanged by that addition. The states then agree there. If the target is {3,4}, label 2 precedes both 3 and 4. Equality of the initial leaves also requires that 2 is outside the first two labels of the palette. Together these facts put 0,1 first and 2 third. Write u,v for 3,4 in their presentation order. The reference deletes the first two labels and 2, assigning replacements 2,u,v successively. Its tips finish (v,u). The variant deletes just the first two labels and finishes (u,v). The subsequent common cut of 3 distinguishes the tips in all four such encodings. All three encodings preserving the precise starting fine states of the original displayed two arms were tested; only the reference order gives the displayed contrast in that subset. [All orders](order.json)

**Holding the parent schedule fixed.** Use the reference preparation with orders (0,2,3,1,4) and (0,2,3,4,1), listed first to last. At parent 13, the row {1,2,3,4} has child holdings {3} at 14 and {2} at 15 when the parent loses 3. The candidates for replacement are {1,4}. One encoding places 1 at 14, the other places 4 there. The very next common parent cut deletes 1. Its recipient is leaf 14 in the first run; the second run has no descendant holding 1 to clear. All 36 parent edges agree after translating their labels back. Thus a fixed schedule and identical physical entry can still give different fine actions through the spare-role selection alone. Locally, exchanging 1 and 4 fixes the cut and the tip holdings. Other parents can distinguish those labels in this particular case.

**A symmetry obstruction even with global holdings.** On a seven-site four-child fixture, let one child have two tips holding 0 and 1, respectively. The focal child, the outer root and its other three children hold the full palette {0,1,2,3}. Supply one parent cut removing 0 at the focal child. Exchanging 2 and 3 fixes the entire input holdings and the prescribed parent word, site by site. The only possible single spare roles for the inherited clearance are 2 and 3. Any deterministic selector covariant under label renaming would have to choose an element fixed by the exchange. Neither is fixed. The unchanged lift selected each in 12 of the 24 orders; every path passed the independent checker with zero rank excursion. This excludes a universally defined equivariant single-spare selector on this domain from these data alone. The result leaves open inputs with additional physical distinctions, stochastic laws and other operation classes. [Full-state exchange control](symmetry.json)

## Search scope and what remains

- The original one-incidence panel gave 19 verified alternatives. There were 116 actual tip losses on aligned common suffix edges at equal complete fine holdings and zero unequal tip grades.
- With the previous common target held fixed, the encoding and shift screen verified 720 of 1,440 calls. It found no qualifying grade difference in 184 exact-start encoding pairs or 720 exact-start shift pairs on their common parent suffixes. [Search counts](search.json)
- An exploratory extension tried all 360 distinct permutations of the reference target rows. Each pair shared its target. Of 2,160 attempted calls, 1,080 passed the verifier. Two of 1,080 verified within-target shift pairs gave live grade differences at equal complete holdings. Their targets exchange the first two rows; these are closely related witnesses. The four qualifying losses were independently recalculated with the typed P1 map. [Complete search and witnesses](targets.json)
- A separate supplied-loop control on the original v16.53 lift matched the primitive path index as well. From one full state, the two alternatives return to that same state after eight edits. The ensuing identical three edits release one versus zero originals at the queried tip. All 288 presentation pairs pass. [Equal-length control](controlled.json)

M9 implements a fine-membership consumer and can physically route an edit to a history-dependent address. These comparisons exclude identifying that read with P1 custody. The two-spare example identifies when additional input is mathematically necessary to choose a single physical role. A constructive next test requires an inherited, physically available distinction that resolves that exchange before the clearance, or a native operand whose action changes at the supplied equal-holdings, unequal-grade witness. The invocation, guard and target are inputs in the complete-call examples. No repeated change of geometric scale is derived.

## Reproduction

The [initial registration](PLAN.md) precedes the ordering and one-incidence custody screens, and the [follow-up](CUSTODY_FOLLOWUP.md) precedes the fixed-target shift search. The permuted-target search, fixed-word localization and globally symmetric spare control are follow-ups. In a checkout containing the committed sibling audit and the historical Git object required by M9, run the commands below from the repository root. All source and data dependencies are in the repository.

```sh
d=ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/clearance_order_and_custody
for name in order custody controlled search targets full_witness symmetry
do
    python -B "$d/$name.py" "$PWD" > "/tmp/uqcf-clearance-$name.json" || exit 1
    cmp "$d/$name.json" "/tmp/uqcf-clearance-$name.json" || exit 1
done
```
