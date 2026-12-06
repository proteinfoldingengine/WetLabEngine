# A uniquely admissible shift still gives presentation-dependent terminal holdings

The archived guard worker can have exactly one admissible shift and still produce different **unlabeled terminal holdings** from two presentations of the same physical input. We exchanged two pairs of exterior rows in both the starting and target tables. The source and receiver stayed in place. Shift 4 was the only admissible shift in both presentations, and both full executions passed the original verifiers. The source lost role 1 before the receiver's first read in one run and after it in the other. The same late clearance wrote role 6 at leaf 51 versus 52.

At return, count unordered pairs of leaves that hold the same role. Among 2,145 pairs, the counts are **303 and 311**. This uses only the terminal snapshot and survives arbitrary renaming of leaves and roles. It gives a counterexample to treating this archived worker as a presentation-independent operation on the unordered holding tables. The underlying tree still has the same shape. The extra input responsible for the difference is the ordered row presentation used in building the route. If the circular order is taken as a physical axiom, the two inputs differ by that axiom. The counterexample concerns a law on the unordered information alone.

[Executable and complete fixtures](guard_order.py) · [Numerical output and record digests](guard_order.json) · [Preceding source-loss experiment](SOURCE_LOSS.md)

## Two presentations of one preparation

Use the 89-site starting table from the preceding experiment and the first target of the switching pair below. Exchange exterior row positions 0 and 6, then 13 and 15, in both tables. Move the associated leaf triples with their parent. The replay verifies equality of all initial holdings under this correspondence and equality of the prescribed terminal **parent** holdings. Both physical source row 11 (site 45) and receiver row 12 (site 49) are fixed pointwise, including their children. The same native call, numerical role priority and shift are used. The 11-row circular window of rank three is unique at shift 4 in both presentations. All 22 shifts are checked against the full record verifier in each presentation.

| Observable | First presentation | Exchanged exterior rows |
|---|---:|---:|
| First completed source loss of role 1 | Edit 3 | Edit 276 |
| Frame before the receiver's first native clearance | 9 | 6 |
| Frame before the receiver clears 5 with sole spare 6 | 297 | 295 |
| Leaf receiving 6 | 51 | 52 |
| Leaf pairs with equal roles at return | 303 | 311 |
| Leaf pairs with equal roles at both entry and return | 68 | 71 |

The two executions use different earlier receiver commands. Only the specified late clearance has the same lost role and sole spare. In particular, the result does not attribute all other terminal differences to the earlier single source loss. Reindexing changes which physical rows the window selects and how the planner assembles its route. Both signs of the order comparison and the two leaf addresses are read from complete stock executions.

For the terminal invariant, let m(x) be the number of leaves carrying role x at return. The sum over roles of m(x)(m(x)−1)/2 counts leaf pairs with equal roles. The sorted multiplicities are (2,4,5,8,9,12,13,13) and (2,3,4,9,11,12,12,13). The script also counts the 2,145 pairs directly. No leaf matching or role permutation can reconcile the counts. An exact isomorphism check considers all 40,320 role permutations, rejecting those with incompatible frequencies before comparing the parent and child multisets. The statistic is an analyst's test of the returned state. No native operation reading that global count is claimed.

## What target membership alone determines on a fixed circle

For each starting position i let f(i) be the minimum number of roles that intersect every target row in its circular window. The stock verifier requires f(i) = 3 in these cases. It also checks the rest of the record. In two prepared targets the rank test alone leaves one candidate each, and those two complete calls pass. The initial 89 sites in this comparison agree *in the same presentation*. The receiver and source target rows are unchanged. The only target edits move role 6 from exterior row 15 to exterior row 4. Role 6 already belongs to the same receiver target in both cases.

| | Role 6 at target row 15 | Role 6 moved to target row 4 |
|---|---:|---:|
| Sole shift surviving the rank test and full verification | 4 | 5 |
| Source loses 1 | Edit 3 | Edit 258 |
| Frame before the receiver first clears a leaf | 9 | 0 |
| Frame before the final 5→6 clearance | 297 | 269 |
| Recipient of role 6 | Leaf 51 | Leaf 52 |

The early execution first moves the source leaf's original 1 to its parent and then moves both original units of 1 to the root. The receiver subsequently gains 0, consumes it and permanently loses it by frame 23. In the late arm role 0 never enters the receiver. At both preliminary receiver losses, putting source role 1 back lowers the cover rank from five to four; all other rows in the matched comparison agree. Six sites differ at return, including the prepared target difference. All 148 individual original owners agree then. This is an existence result with selected target rows. The archived producer still expects a shift argument. Mathematical uniqueness lets an analyst recover it from the supplied circle.

**Two primitive edits are minimal for switching distinct unique rank windows.** This holds for any rank threshold k on a circle of at least three windows of equal length. Adjacent windows replace one row. A minimum cover of one window can cover the other by adding at most one role, and conversely. Thus adjacent ranks differ by at most one. If exactly one window has rank k, deleting that position leaves a connected path. Its ranks must all lie strictly above k or all strictly below k.

For a single incidence gain in one target row, every window rank stays fixed or falls by one. Suppose the old sole k-window is a and the new sole k-window is b ≠ a. The old rank at b must be k+1 and the new rank at a must be k−1. By connectedness, at every third position the old rank is at least k+1 and the new rank is at most k−1, contradicting the unit bound. Reverse the argument for a deletion. The 4-to-5 example attains two edits. This lower bound concerns unique solutions of the rank condition. Further verifier conditions can exclude additional shifts in other examples.

A control holds shift 8 uniquely admissible in both arms. A single gain of role 1 in exterior target row 15 delays the source loss from edit 3 to edit 210 and moves the same late write from leaf 51 to 52. Thus a single edit can switch a recipient while preserving the unique rank window. On the *previous* 89-site target, all 140 one-incidence neighbors satisfying the row floor still have at least two rank-three windows. That neighbor census tests rank only. The arranged examples were found by search. The original threshold-uniqueness prediction and subsequent lower-bound test were registered separately.

## What can be forced without any circular window

A separate 81-site construction identifies both guards from unordered row memberships. Let P = {0,1,2,3,4} and Q = {3,4,5,6,7}. For the starting table, use every triple of P once, one exterior P row and nine exterior P-without-0 rows. For the target table, use every triple of Q once and ten exterior Q rows. Enumerating all 184,756 ten-row subsets of **each** table gives exactly one rank-three guard in each.

Here is the reason. The ten triples of any five-role set P have hitting number three. If a ten-row selection omits triple t, the two roles of P outside t hit every other P-triple. They also hit every exterior row holding at least four roles of P. Thus every other selection has a two-cover. The same proof applies to Q. It depends on membership alone.

Under the two-phase guard rule, the complement of the old guard has to establish the target guard while all old-guard rows are held fixed. The source at the unique exterior P row carries 0. Every new guard target omits 0, so that source must lose 0 in the first phase, whatever assignment or scan of the target triples is used. The receiver at the unique P-triple disjoint from Q starts with three roles absent from its eventual target Q. It must make an active clearance, and remains untouched throughout the first phase. This event ordering also holds in the nested execution because no clip can intervene. In the stock run the source loses 0 at edit 4 and the first receiver leaf edit is 111. This proves an order between two events conditional on guard-preserving phasing, without selecting a first site within the phase.

**Why the remote signal disappears in this construction.** Two five-role subsets of eight share at least two roles. If they share three, those three hit every triple of either family. If they share two, take both and one more from each set. The resulting four roles hit all starting and target triples and all wide rows. During a gain-before-loss replacement the current row contains its initial or assigned target row; the same property holds in a union join. This gives a single fixed cover of size at most four for the entire preliminary route, including any reorder. With q = 4 the clipping gate stays closed. Once the local parent word is fixed, the archived receiver has no other cross-row input.

Finally, the elementary nested constraints themselves admit the opposite order even on these same labeled endpoints. One comparison path completes destination row 19, then receiver row 0, then the other destination rows and remaining old rows. It uses exactly the same parent edits in each row and the same gain-before-loss clearance rule. The ordinary nested verifier accepts all 197 primitive edits, and the full labeled initial **and returned** tables equal the stock run. Its first receiver leaf edit is 21 and the source loss is 33. This is a constructed legal path outside the stock guard-phase order. It demonstrates which extra assumption forced the chronology.

## Reproduce

From the repository root, use Python 3 and Git history containing the pinned historical v16.53 clearance commit.

```sh
d=ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver
out=$(mktemp)
python -B "$d/guard_order.py" > "$out" && cmp "$out" "$d/guard_order.json"
```

[Original guard-order registration](GUARD_ORDER_PLAN.md) · [Two-edit registration](GUARD_WINDOW_PLAN.md) · [Terminal invariant registration after the presentation effect was observed](GUARD_PRESENTATION_PLAN.md) · [Archived guard construction](../../../../../demos/v16.54-parent-support-connectivity/mechanisms.py#L210) · [Archived nested execution](../../../../../demos/v16.54-parent-support-connectivity/mechanisms.py#L296)
