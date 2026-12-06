# What one site's originals reveal before the first ternary read

In a nine-site example, two uninterrupted calls from the same physical preparation agree on every holding and on who owns each of 21 original units. From that state, the unchanged worker cuts opposite roles at the same leaf and delivers different two-original packets to the root. Both calls then make the same first ternary choice. Two crossed controls identify the supplied palette as sufficient to determine the packet in this example.

A separate theorem explains exactly when a single site's custody *can* identify the direction of an active replacement. The complete v16.52 campaign supplies 2,536 replacements before a later first ternary read. The root of the affected subtree distinguishes the donor in 2,048 of them. The other 488 allow both directions at identical holdings and identical original ownership under the legal helper paths specified below. Independent review of this follow-up is pending.

## Two actual forward executions

Use the nine sites and holdings in the [frozen embedding](EMBEDDING_PLAN.md). R has children S and P. S has leaves A, B, C. P has U, V, W. R, S, and P each hold all four roles. The initial leaf rows are A={0,3}, B={1}, C={2}, U=V={0,1}, W={3}. Put one original at each occupied role/site and transport all local originals to the parent on a loss. A gain creates an empty holding. The same physical tree, target ranks (1,3,2), and originals are used in all four runs. Only the specified orders change. Physical role numbers and site names in the table remain fixed.

| Order under S | Palette | Shared state reached before first read | Positive packet sent from S to R | First ternary read |
|---|---|---|---|---|
| B,C,A | 0,3,2,1 | After edit 8, then A loses 1 | Role 1, originals born at B and S | After edit 10, U,V share 0 |
| B,C,A | 3,0,1,2 | Never | Role 2, originals born at C and S | After edit 8, U,V share 0 |
| C,B,A | 0,3,2,1 | Never | Role 1, originals born at B and S | After edit 8, U,V share 0 |
| C,B,A | 3,0,1,2 | After edit 8, then A loses 2 | Role 2, originals born at C and S | After edit 10, U,V share 0 |

At the shared state, A holds both 1 and 2, with zero originals of either. B holds 0 and C holds 3. S already owns both candidate packets. U and V hold role 1 and lack role 2, so the two roles are distinguishable outside S. The full table and all 21 individual owners are listed in [forward.json](forward.json). The last gain at A differs between the two histories. The next loss at A is empty in both. Each nine-site path reaches its independently reconstructed canonical endpoint in its own presentation and passes the stock verifier.

The source of direction is visible in the [unchanged producer](../../../../demos/v16.52-recursive-ternary-composition/producer.py). The full-rank disjoint transport under S chooses ordered operands. At lines 63–68, `replace_role` uses its previously bound donor for the loss. At R, lines 105–111 compute S's ordered `labels` before the recursive call. Line 121 then trims `labels[w[c]:]`. S has width three and four roles on entry, so that trim removes the fourth palette role. Each crossed control bypasses the joint midpoint and delivers the packet predicted by its palette. The positive transfer occurs in the original worker. Its choice of role is fixed before the leaf loss. Storing the previous gain in an observer would identify direction at the shared state, but the deciding instruction takes no such input. [Four complete runs](forward.py)

## An exact criterion using custody at one site

Fix a finite rooted tree, nested holdings, one original per initially occupied role/site, and upward-only transport on losses with empty gains. Fix a marked subtree and the unordered pair in a nonempty, active `replace_role` call. Observe the instant after the last gain and before the first loss. Denote the subtree root by s. The two roles have the same nonempty footprint there. These premises specify an inverse question at a known stage of a replacement. They do not select a subtree or initiate a call.

**Criterion.** If either role owns any original at s, it is the donor. If neither does, there are two legal replacement histories from the very same initialized start with the exact same global table and individual owners at that midpoint and opposite next losses. For the ambiguity assertion the ordered inverse helper is allowed as a continuation. The implications apply to the stated helper paths with the usual coverage and rank bounds. Reaching a particular terminal target under the complete normalizer is an additional constraint.

**Proof.** The gaining role was absent from the entire subtree at entry and each copy adds zero. For the donor, any original still inside the subtree must have been born inside it. Nesting then implies the donor was initially present at s. Its original born at s survives there until the first loss at s. Such a loss requires all proper descendants to have relinquished the role. At that point all its originals have left the subtree, and upward-only transport and empty gains prevent their return. Thus positive mass anywhere in the subtree is equivalent to survival of the donor's root-born original at s. This distinguishes the donor even when the site about to be cut holds zero units.

If both root entries are empty, both roles have zero mass everywhere inside the subtree. Finish the actual replacement. From its output call the same helper on the same marked subtree with the two operands exchanged. It copies in forward traversal and erases in reverse traversal, so this path exactly retraces the previous membership frames. At the midpoint the complete owner map still agrees: neither traversal moved any original of any role. The two occurrences lead to opposite next losses. Rank and coverage follow because every reversed frame already occurred in the forward path. This uses the actual prefix and its positive initialization. An artificial initial drain is unnecessary. The nine-site experiment separately demonstrates the ambiguity in two complete forward calls with supplied presentations.

## Complete archive check

The [registered audit](PLAN.md) and [root-site prediction](ROOT_PLAN.md) precede the campaign replay. The [two-run plan](FORWARD_PLAN.md) followed the observed within-call census, and the [nine-site prediction](EMBEDDING_PLAN.md) followed exploration on the isolated three-leaf source. The crossed controls are supplementary. These are counts of enumerated operations.

| Position of replacement | Total midpoints | Pending first loss carries an original | First loss empty, root identifies donor | Both roles empty in the whole subtree |
|---|---:|---:|---:|---:|
| Before a first ternary rank-two read that actually occurs | 2,536 | 1,800 | 248 | 488 |
| After the first such read | 37,168 | 24,002 | 6,007 | 7,159 |
| No such read in the call | 9,265 | 5,257 | 1,280 | 2,728 |

All 7,236 certified physical paths and 263,927 primitive edits were replayed. All 48,969 full-copy midpoints satisfied the root criterion. All 10,375 empty-footprint inverse paths exactly retraced the forward membership frames. Grouping *within* each indexed invocation by the complete table, every original owner, the marked subtree and unordered roles yielded zero classes with opposite next role at these midpoints. This last finite result and the two-presentation witness have different quantifiers. [Audit code](check.py) · [Counts and example addresses](counts.json) · [Prior midpoint audit](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7388282076)

## Consequence for the Genesis Pin

At positive midpoints a single existing custody distinction mathematically identifies the direction a replacement already has. At the empty witness, a rule receiving the complete holdings and owner map at that instant would have identical inputs for the two different observed outputs. An inherited rule that reproduces both must receive some further distinction. The previous physical gain supplies one bit of orientation in these two histories, yet the stock worker has bound the operands earlier. The next discriminating experiment is to trace an operation that *writes* such a distinction as the event occurs, holds it at the source or receiver, and uses it to choose a cut under one fixed presentation. The tree, initialization, P1 transport law, target and outer call remain premises here.

## Reproduce

From the repository root with Python 3, using the committed v16.52 certificate:

```sh
d=ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/midpoint_original_custody
src=ResearchHistory/UQCF-GEM/demos/v16.52-recursive-ternary-composition
out=$(mktemp -d)
python -B "$d/check.py" "$src" > "$out/counts.json" && cmp "$out/counts.json" "$d/counts.json" &&
python -B "$d/forward.py" "$src" > "$out/forward.json" && cmp "$out/forward.json" "$d/forward.json"
```
