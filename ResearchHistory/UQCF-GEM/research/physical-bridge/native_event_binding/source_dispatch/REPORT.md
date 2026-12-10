# An inherited parent-loss dispatcher uses the live descendant relation

Date: 2026-12-10. Scope: original v16.53 fixed-root lifting and the original v16.54 M9 caller.

**Finding:** The archive contains an existing operation that decodes a parent transition, reads the present descendant holdings, and invokes a different committed descendant operation when the removed label is in use. On a verified fixture the replacement is unique, so no palette-order tie selects it. An otherwise identical parent loss stays quiet when that label is absent below, and moving the label to another descendant retargets the response.

This is stronger than the earlier packet's reuse of a prebound operand. It is an actual conditional event-to-clearance dispatcher in an existing structural interface. It is not a derivation of the parent event's occurrence, the initial ancestry, or a correspondence to the quantum carrier/record.

## 0. Prior-result credit and the incremental contribution

This mechanism is recovered from the earlier research, not first discovered here. The user's **Genesis_Pin_M9_Retained_Child_Audit**, dated December 8, 2026 (Arizona), already documented the original clearance and its use of retained native incidences. Its four-case source-excerpt replay reported 169 clearances, including 79 consumptions of incidences written by an earlier clearance. Its 92-case panel reported 1,418 local support/loss-matched clearance-versus-quiet comparisons and 379 comparisons with the same active label set but different owning leaf. It found no pair with different nested holdings among its complete indexed parent-state/loss-matched comparisons.

The user's **Genesis_Pin_Parent_Projection** audit, also December 8, proved the original normalizer's parent-projection factorization and reported 3,928 matched pairs with different full edit words and the same parent-projected word. That result already distinguishes a live descendant-sensitive clearance from native selection of the parent event. The present result does not overturn it.

The focused contribution here is: complete unchanged modules and their actual Git binding checks; a direct, complete-parent-transition-matched positive/quiet/retargeting control; a unique-spare fixture removing the order tie; and the acquired-parent-spare retention/erasure control below. The earlier large panels were read and credited, not rerun or claimed as new evidence. Their unchanged README texts and digests are retained under `prior_reports/`.

## 1. The original rule and its timing

The relevant original function is `producer.py::lift_root_path` in v16.53. It obtains the current parent supports from the current native state, compares them with the next parent transition, and requires that exactly one membership changed. The resulting child, label x and addition/removal polarity are computed from that difference.

For a removal it reads the labels currently used in the proper descendants. If x is in use, it obtains an unused label y from the same parent support and invokes original `clear_role`. It then performs the parent removal and appends that state. For a removal of a label not in use below, it performs only the parent removal.

The descendant recipient set is

\[
D_x=\{v:\ v\text{ is a proper descendant of the edited child and }x\in C_v\}.
\]

No recipient list is passed into this interface. It is computed from the supplied ancestry and current holdings. The unused-parent candidates are

\[
P_{\rm before}\setminus\bigcup_{v\text{ proper}}C_v.
\]

The original source chooses their first member in its palette order. The positive fixture below has exactly one candidate; no tie-breaking assumption is needed for its response.

`clear_role` adds y to the x-holding descendants in ancestor-before-descendant order, then removes x in the reverse order. Every elementary change is appended. The parent loses x only afterward in the lifted nested history.

That ordering is material. The caller consumes a given parent transition; the larger M9 caller first constructs a complete parent path. The descendant clearance precedes the corresponding parent mutation in the nested lift. This does not establish a response triggered after an already-committed nested parent deletion. It also does not posit a physical clock or deny that the abstract parent path already records an accepted event.

## 2. Actual caller provenance

The dispatcher is not merely an unused helper.

1. In v16.53, `_normalize` selects `normalize_four` when the existing root has four children and target below four. `normalize_four` reads current supports, forms a target with the original palette construction, generates a parent path (expand/contract for targets 1 or 2, or original cover reconfiguration for target 3), and calls `lift_root_path`. Thus there is an original state-sensitive caller. Its tree, target profile, normalization invocation and palette order remain premises.
2. The historical `mechanism_record("clearance_root_full")` directly exercises the same inherited lift.
3. In v16.54 M9, `produce → native → guards` constructs the parent path. `native` reads each parent difference, obtains the actual active labels from current nested masks, calls the inherited `clear_role` on a removal requiring clearance, and adopts every resulting mask. The M9 family tag and guard-case parameters are still supplied at the outer campaign layer.

The full M9 production path was executed unchanged. The direct smaller lift below isolates the preexisting event-decoding interface without adding an M1/M9 family selector.

The source trace does not establish that the current M1 gain is secretly such a loss event. No polarity reversal or new cross-model correspondence is introduced.

## 3. Exact original M9 execution

The test uses the original generator call:

`guard_case(h=2, q=3, r=6, shift=1, reverse=1, family="M9")`.

The unchanged producer and original independent verifier return PASS:

| Item | Result |
| --- | ---: |
| Parent vertices | 37 |
| Parent additions | 18 |
| Parent removals | 18 |
| Nested vertices | 69 |
| Invocations of descendant clearance | 16 |
| Clearance steps with a unique unused parent label | 8 |
| Parent removals needing no descendant clearance | 2 |

The first clearance occurs at child node 10. Immediately before it:

- Parent node 10 holds {2,3,4}.
- Descendant leaf 11 holds {3}.
- Descendant leaf 12 holds {4}.
- The accepted parent transition removes 4.

The unused label set is exactly {2}. The original committed nested sequence is:

| Step | Parent 10 | Leaf 11 | Leaf 12 |
| --- | --- | --- | --- |
| Before clearance | {2,3,4} | {3} | {4} |
| Add replacement below | {2,3,4} | {3} | {2,4} |
| Remove old role below | {2,3,4} | {3} | {2} |
| Apply parent loss | {2,3} | {3} | {2} |

This is the actual original clearance record `{child:10,x:4,y:2,start:1,end:3}`, followed by the parent change. In every original parent step the test verifies that the final nested edit is exactly that parent edit, and that all preceding edits occur only in that parent's descendant domain. The full original case and certificate are retained in `full_original_run.json`.

Attempting to perform the parent loss first, with leaf 12 still holding 4, is rejected by the unchanged nested verifier with exactly `native nesting`.

## 4. Same-event and live-relation controls

The smaller direct fixture uses the original four-child interface:

- Tree: `(((),()),(),(),())`.
- Targets: root cover 2, internal two-leaf cover 2.
- Fixed root palette: {0,1,2,3,4}.
- Edited parent node 1: {2,3,4}.
- Its two leaves, nodes 2 and 3: {3} and {4}.
- The other root children hold {2}, {3}, {2}.
- The accepted parent transition is {2,3,4} → {2,3}.

The unchanged `lift_root_path` and `clear_role` are used throughout.

| Intervention | Original response |
| --- | --- |
| Parent loses 4; leaf 3 holds 4 | Leaf 3 gains 2, loses 4; parent then loses 4 |
| Same complete parent transition; swap the two leaves' holdings | Leaf 2 now gains 2 and loses 4; parent then loses 4 |
| Same complete parent transition; leaves already hold {3} and {2} | Only the parent changes; descendants stay quiet |
| Same initial descendant state; parent loses unused label 2 | Only the parent changes; descendants stay quiet |
| No next parent transition | No state change |
| Candidate parent loss first with active descendant 4 | Original verifier rejects nesting |

Every accepted trajectory passes the original `verify_nested`. No scientific function was patched, and no parent-path or receiver mutation was intercepted.

The same-parent-event retargeting control is decisive for the limited claim: the original consumer actually reads where x is currently used. It does not merely play an address selected by the diagnostic. Its ancestor relation is supplied, and this is not an emergence-of-ancestry result.

The response is invariant over all 120 supplied palette orders and all 120 simultaneous label renamings after mapping labels back. The unique replacement condition is what removes the order choice here. A general multiple-spare state remains subject to the original order convention.

For this interface, a valid quiet preparation relative to the requested parent loss has no x in any proper descendant. The original branch then performs no descendant edits. This structural quiet condition is not the coherent or definite-labelled qutrit quiet family.

### An earlier original gain supplies the retained spare used later

Start both arms with the same edited parent {3,4} and the same receiver leaves {3} and {4}. The earlier accepted parent gain adds either a=1 or a=2 through the original lift. That first operation changes only the parent; both receiver leaves remain unchanged.

Now give the original lift the same later loss event, removal of 4. Its current-state reader finds the unique unused parent role a. The same leaf holding 4 is changed to {a}. Thus the first event creates a retained difference in an existing native support, and the later original consumer uses it:

| Earlier gain | Receiver after that gain | Receiver after the later loss of 4 |
| --- | --- | --- |
| Parent gains 1 | {4} | {1} |
| Parent gains 2 | {4} | {2} |

To check that the old call frame or complete earlier path is unnecessary, the test ends the first original call, keeps only its resulting native state, and makes a fresh original call for the fixed loss. The concatenated state sequence is identical to the original single-call sequence through both parent events. The new call receives the present supports and the legal next roots representing removal of 4; it does not receive the first call's history or frame.

An original unused-label loss can erase a before that later event. It returns the system exactly to the common compact initial state, with the receiver still unchanged. The subsequent requested loss of 4 is then rejected as `root deletion below minimum`. This rejection is a structural precondition failure, not physical idleness or an accepted quiet event. The separate valid quiet controls above establish actual quiet behavior.

Both event occurrences remain supplied by the parent-transition inputs. This is a focused demonstration that an original event can leave a native-state distinction consumed by another original interaction without a separate history register. It does not show that the system chooses either event or supplies the physical ancestry.

## 5. What preservation requires, and what it does not

The basic necessary-change statement does not depend on minimizing a path. If a descendant support C is constrained to lie inside its parent P, and an accepted legal parent transition removes x while x is in C, then the final descendant cannot remain C:

\[
C\subseteq P,\quad x\in C,\quad x\notin P'
\quad\Longrightarrow\quad C'\ne C
\quad\text{whenever }C'\subseteq P'.
\]

For a primitive lifted history preserving nesting at every step, the descendant must lose x before the parent loses x. Nonempty leaves must acquire a replacement before losing their last label. These are constraint-derived prerequisites of completing the accepted parent loss.

They do not force the parent loss to occur. A model that declines that event escapes the conditional premise.

They also do not uniquely determine every possible final descendant arrangement. The direct fixture has a legal longer route:

1. Leaf 2 gains 2, then loses 3.
2. Leaf 3 gains 3, then loses 4.
3. Parent 1 loses 4.

The original verifier accepts this five-edit path. Its endpoint swaps the two leaves' final assignments compared with the original three-edit clearance. Therefore uniqueness from nesting alone is expressly false.

The existing `clear_role` fixes unaffected roles and replaces the affected role with the unused y. Under that inherited contract and the unique-spare condition, the response is determined. The separate root audit examines minimal edit counts; no physical minimum-action principle is silently added here.

### Why the original clearance preserves the inner relation

The clearance has an elementary structural reason. During addition, the new y incidence is a subset of the existing x incidence at every child family, so adding y cannot create a smaller cover than x already provided. Once additions finish, x and y have identical descendant incidence. During removal, the remaining x incidence is a subset of y's incidence. Thus the child covering numbers remain unchanged. Ancestor-first addition and descendant-first removal preserve support nesting; additions before removals preserve nonempty supports.

This is a conditional explanation of the existing repair operation, not a new selector. The caller still needs an admitted parent transition, a compact descendant state, an available unused label, and the inherited ancestry.

## 6. Sources and exact execution binding

Current M9 sources are unchanged files from commit `0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8`:

| File | Git blob |
| --- | --- |
| model.py | a4a6407990c36084ab3b6e8e7da9022a4f9d63a8 |
| mechanisms.py | ab3541cba29d5e1ebd4fe6c56128daf020c1a81f |
| universe.py | 517ab8e20bc364c106e9a9b3ffaac23dc3a3b258 |
| verifier.py | e19999dfd46cd134d8191a59da7b8bf2cdb74b43 |

Their directory is `ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/`. The unchanged `inherited_binding.py` is also included and hashed in `inventory.json`.

The inherited source commit is `f6d4d792aa6ec1d7c058eeb21fa3a4de267dacb8`:

| File | Git blob |
| --- | --- |
| producer.py | 0501a1b32c0a660646ff95ecbb8a37a8f2e04b80 |
| feasibility.py | 9e995e21c9a477034a2fd4be615e28a2551b0bf9 |

Their directory is `ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/`.

The original loader and verifier both execute `git show` against the inherited commit. To preserve those checks unchanged, `source_setup.py` materializes the exact original signed commit object, its five ancestor tree objects and the two required file blobs in a temporary sparse Git object fixture. Every reconstructed object matches its original Git SHA, and the actual original Git reads return the original bytes. No subprocess adapter, cached-function override or scientific-function replacement is used. This is not a whole-repository checkout or a new claim to validate the signature cryptographically.

Run `python check_dispatch.py`. Results and full original certificate are deterministic. The sparse repository is temporary; the exact source data and object identities are retained in this folder.

## Disposition

**A native conditional parent-event-to-descendant-operation rule is present in this inherited interface and passes the stated controls.** It computes the changed role, reads the live descendant relation, finds a replacement on the verified unique-spare fixture, and commits the required clearance.

The result does not supply the occurrence of the parent event or the initial tree, does not convert the M1 gain into this event class, and does not derive a quantum physical interaction. It establishes a concrete existing mechanism for the narrower and relevant principle: completing an admitted support loss while preserving inherited inclusion requires a descendant change, and an original state-sensitive caller performs that change.
