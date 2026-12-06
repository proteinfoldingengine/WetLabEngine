# An executed source loss precedes a receiver write from a common starting state

Two calls of the archived M6→M9 worker start with identical holdings at every one of 89 sites and the same destination table for all 22 parent rows. Their only input difference is the guard shift, 9 or 10. Both execute the same source loss. With shift 9 the loss occurs before the first receiver read. With shift 10 it occurs later. The same subsequent receiver command writes role 7 at leaf 51 or 52. All other 87 sites agree immediately before that read and at return. The same 148 original units have identical individual owners at both comparisons. The original full-record and nested verifiers accept both complete calls.

A second result concerns the histories even when no leaf or role is named. Count unordered pairs of leaves that have equal roles at entry and equal roles again at return. Of the 2,145 pairs, **81** satisfy both conditions with shift 9 and **82** with shift 10. A single permutation of leaf identities cannot identify the two histories. The returned states alone are related by swapping two siblings.

The source loss is forced eventually by the starting and target rows. Its timing is selected by a supplied shift. The archived parent planner computes the complete route before the nested worker starts. These facts distinguish a verified chronology from a mechanism that receives a live source event and decides its own ordering.

[Executable replay](source_loss.py) · [Full numerical results](source_loss.json) · [Earlier prepared-source comparison](RESULT.md)

## What the stock worker actually does

Both inputs have 22 parent rows, three leaves per row, eight roles and eleven guard slots. The starting and target tables, slot hierarchy, label priority and verifier are fixed. This is a prepared extension of the registered 20-row, ten-guard family. The tested field shifts the window of target rows that the stock M6 planner assigns to guard slots. Shifts 9 and 10 share ten of their eleven target rows. One window includes {0,3,5}, the other {0,1,3,5}. Sorting puts the differing target first in each window. The first processed source starts at {0,1,3,5} in both calls. The receiver starts at {1,2,3,4,5}, with roles 1, 2, 3 on its three leaves. Its first assigned target is {1,4,5} in both.

Frames below count individual nested edits after the common entry frame 0. A read frame denotes the state immediately before the first leaf edit of that read. Frames from different runs are aligned by the operation being compared.

| Event | Shift 9 | Shift 10 |
|---|---|---|
| Source site 45 loses role 1 | Leaf 47 first gains 5 and loses 1. The parent loses 1 at frame 3. Both its own original 1 and the leaf's original 1 reach the outer root. | The same parent first loses 1 at frame 169, after the first two receiver reads. |
| Receiver site 49 clears 2, then 3 | The parent acquires 0 at frame 8. Reads at frames 9 and 12 write 0 at leaf 51 and 4 at leaf 52. | Reads at frames 0 and 3 write 4 at leaf 51 and 5 at leaf 52. |
| Receiver clears the temporary 0 | Leaf 51 receives 5. By frame 23, 0 has disappeared permanently from the receiving parent and all three leaves. | Role 0 never occurs on this branch. |
| Receiver clears 5, with 7 its sole spare | At frame 204 the worker finds 5 on leaf 51 and writes 7 there. | At frame 186 the worker finds 5 on leaf 52 and writes 7 there. |
| Returned roles on leaves 50, 51, 52 | (1,7,4) | (1,4,7) |

The raw receiver commands agree. The no-mark arm emits −2, −3, +7, −5. The early-cut arm inserts +0 before the first loss and −0 after the second. The two calls make 274 and 256 primitive edits respectively. Both have already executed the source loss before their last receiver read. The distinction at that read is which sibling holds 5.

## What the completed source loss changes

Compare the preliminary parent tables at the receiver's two successive losses. In each comparison, the tables differ only in whether exterior site 45 holds role 1. Removing it changes the minimum number of roles needed to hit every row from four to five. In the arm retaining 1, {1,2,4,6} is a four-cover at both frames. After its removal the lexicographically first minimum cover is {0,1,2,3,5}. Exhaustive subset enumeration verifies both minima. These are the only two above-bound preliminary frames. The unchanged clipping code therefore gives the receiver, which holds 1, a temporary 0. It does so ahead of the impending receiver loss. The earlier source loss itself has already finished in the emitted nested history.

The archived implementation also fixes the direction of its data dependencies. The parent routine builds a preliminary path, replaces high-rank frames and returns the entire parent route. Only then does M9 initialize the nested table and replay that route. At a given receiving branch, the initial leaves and the ordered local parent edits determine every descendant write. An addition only changes the parent. For a loss of an active role, the worker takes the first unused parent role and writes it on the leaf holding the lost role. By induction, edits on other branches cannot change this local calculation once the parent route is fixed. A separate projection in the replay checks every actual receiver read and its address using only those local inputs. It is a diagnostic and supplies no inputs to either stock execution. Thus a prior executed cut and a rank-sensitive route are both present. The actual completed nested cut does not feed a receipt back to the parent planner. [Parent planner and nested executor](../../../../../demos/v16.54-parent-support-connectivity/mechanisms.py#L296)

## A difference between histories that survives renaming

For each leaf, record its entry role and return role. Let n(a,b) count leaves with entry a and return b. The number of unordered leaf pairs agreeing at both ends is the sum of n(a,b)(n(a,b)−1)/2 over all role pairs. Renaming leaves leaves this count unchanged. Roles may even be renamed independently at the two ends, as only equality *within each snapshot* is tested. The replay computes 81 and 82 both from the two matrices and by directly examining all 2,145 pairs. This rules out any single leaf matching that preserves the two equality patterns together.

At return alone the two affected leaves contain 7 and 4 in opposite positions. Swapping them identifies the terminal trees and their holdings. The two-snapshot count uses continuity of the leaves between entry and return. Whether an inherited consumer can access that history distinction after the last write remains open. The terminal trees themselves have the same unlabeled shape.

## Which part of the ordering is forced?

Site 45 begins with role 1 and its final target {4,6,7} omits it. Every legal route reaching that target must lose 1 at this source at least once. The accepted paths show that the input holdings, target holdings and stock verification requirements permit both orderings relative to the first receiver read. Exhausting all 22 shift values with everything else fixed gives five accepted records. The other 17 fail the original full verifier because their target guard is not established.

| Accepted shift | First source loss frame | First receiver read frame | Returned roles on leaves 50–52 |
|---:|---:|---:|---|
| 4 | 205 | 218 | (1,7,4) |
| 5 | 249 | 220 | (1,4,7) |
| 9 | 3 | 9 | (1,7,4) |
| 10 | 169 | 0 | (1,4,7) |
| 17 | 160 | 174 | (4,7,1) |

This is a finite obstruction to inferring a unique ordering from those conditions. An inherited selector would need an additional property that distinguishes admissible routes. The census neither proposes such a property nor proves one impossible in another mechanism.

## Common-start control in the 20-row family

An independently specified 81-site pair keeps the shift fixed at 6 and changes one incidence at exterior target row 15. The initial holdings and all 131 originals agree. Site 41 loses role 2 at frame 3 versus 199. In the early arm a real source leaf gives up its original 2. Receiver 45 gains a temporary 0 at frame 8 and permanently loses it at frame 23. The final common 6→7 clearance finds leaf 47 versus 48. At the two corresponding preliminary peaks, the source incidence alone changes minimum rank four to five. Both records pass both verifiers. Seven sites differ at return because the targets differ. The 22-row comparison above removes that endpoint difference. The two examples were selected by search and establish existence.

## Registration and reproduction

The [source-loss criteria](SOURCE_LOSS_PLAN.md) preceded the searches. The [common-target window construction](COMMON_TARGET_PLAN.md) preceded the two-shift test. The [two-snapshot test](LEAF_HISTORY_PLAN.md) was registered after the terminal sibling swap was known and before computing the count. Additional controls include all shifts, explicit owner transport, first primitive edits, and frame-by-frame permanence of marker erasure on the receiving branch.

From the repository root with Python 3 and Git history containing the historical v16.53 clearance commit:

```sh
d=ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver
out=$(mktemp)
python -B "$d/source_loss.py" > "$out" && cmp "$out" "$d/source_loss.json"
```
