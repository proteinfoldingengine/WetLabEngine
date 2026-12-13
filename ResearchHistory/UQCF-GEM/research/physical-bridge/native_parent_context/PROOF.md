# Retained parent context: exact conditional constructions and their admission boundary

## 1. Status, definitions, and source scope

This argument accompanies the prospectively frozen bounded replay. The first scope commit is `4db95e866eec15ccafc972b66650edca16e878ab`; pre-execution assembly correction `498137240ec2ee525bacf4093a9ff6c5e370e4f3` normalizes source-copy aliases without changing the mathematical scope. Original scientific sources remain pinned to `0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8`.

The central source is [v16.39 construct.py](source/v16.39-theorem-validation/construct.py), Git blob `284b8cc9305c14f3ff6f3693c67a2c61ea00e93e`. Its `local_path` at lines 21–48 constructs a path between supplied child-support configurations. Its `build` at 50–85 constructs and replays those local paths into a full support state. The independent original [check.py](source/v16.39-theorem-validation/check.py), blob `d4acda0e79a35b6c42ef0984ad362ba5e3bfb684`, specifies native state and path legality. The original [campaign.py](source/v16.39-theorem-validation/campaign.py), blob `a75bfcf8c2e68c021ff0388f5401be9eb39018e8`, supplies selected endpoints from inherited component records and consumes the returned paths.

The tables below were derived from these sources before execution. They are mathematical predictions; execution, independent reconstruction, and rejection-control outcomes are recorded in their own result files. This text does not assert any as-yet-unrecorded result or external acceptance.

For a finite rooted tree, write S_v for the indexed views containing vertex v. Native support legality means that the root belongs to every view, every vertex has nonempty support, and S_child is contained in S_parent. A primitive move changes one nonroot view–vertex incidence while preserving those conditions. The local cover number at a parent is the minimum number of view labels hitting every child support.

On the three-leaf star `p=(-1,0,0,0)` with three views, omit the common root support 7 and encode each child support by a bit mask. The singleton masks 1, 2 and 4 denote views 0, 1 and 2. A tuple `(s1,s2,s3)` lists the supports of children 1, 2 and 3. Full-view masks are obtained by the original transpose `views` at line 5; their low bit is the common root.

The parent parameter r is the target cover coordinate of the enclosing construction. It is not defined as the pre-value of each primitive event along its route. Under the endpoint contract, r is also determined by the target state's profile; the argument below does not claim that r is an independently necessary memory field if the complete target is retained.

## 2. Three original contexts have the same complete loss receipt

### 2.1 Two continuations with the same r and missing label

Set `k=3`, `r=2`, and initial singleton supports `f=(1,2,2)`. Consider two supplied normalized goals:

- `g3=(2,2,1)`, whose label 1 belongs at child 3;
- `g2=(2,1,2)`, whose label 1 belongs at child 2.

Both endpoints have cover two. Shrinking changes neither endpoint, since their supports are singleton. Their used-label sets already agree, so the palette-alignment loop does nothing. In both cases, the first mismatching position is child 1. Original `recolor` replaces its label 1 by label 2 through an addition followed by a deletion.

The resulting paths are therefore:

| Step | Goal g3 | Goal g2 |
| --- | --- | --- |
| Initial | (1,2,2) | (1,2,2) |
| Add view 1 at child 1 | (3,2,2) | (3,2,2) |
| Remove view 0 at child 1 | (2,2,2) | (2,2,2) |
| Next gain selected from retained goal | (2,2,3) | (2,3,2) |
| Complete recoloring | (2,2,1) | (2,1,2) |

At `(2,2,2)`, `used={2}` has size r−1 and the unique missing goal label is 1 in both contexts. The original missing-label branch at 44–47 chooses the first position whose goal equals that missing label. That position is child 3 for g3 and child 2 for g2. Thus r, current membership, and missing label agree, while the retained goal position changes the next incidence.

Transposing to full indexed views gives:

| Step | Goal g3 | Goal g2 |
| --- | --- | --- |
| Initial | [3,13,1] | [3,13,1] |
| After first gain | [3,15,1] | [3,15,1] |
| After shared loss | [1,15,1] | [1,15,1] |
| Next gain | [9,15,1] | [5,15,1] |
| Endpoint | [9,7,1] | [5,11,1] |

The local cover sequence is `2,1,1,1,2` in both paths. The shared loss is locally neutral: it removes child 1 from view 0 while view 1 already covers all three children. It is followed by a real original continuation even though the primitive cover does not rise. Conversely, the final loss raises the cover from one to two and completes these particular goals.

Neither observation defines a universal physical trigger rule. They show that primitive cover changes alone do not determine whether an enclosing construction continues or has reached its goal.

### 2.2 A stopping context with the identical loss

There is also an original context with `r=1`, initial supports `(3,2,2)`, and target `(2,2,2)`. The common singleton transversal is label 2. The original `shrink` at 23–31 removes label 1 from the first support and reaches `(2,2,2)`. The shrunken initial state equals the goal; there is no palette alignment or later recoloring, and the target tail is empty.

Its full path is simply:

`[3,15,1] -> [1,15,1]`.

This is exactly the loss shared by the two continuing contexts. The three contexts therefore have the same before and after membership states, parent, source view and removed vertex, but respectively continue at child 3, continue at child 2, or stop.

### 2.3 Complete primitive receipt and scope of identity

The expected v16.26 receipt for that loss has:

| Field | Value |
| --- | --- |
| version / genesis | `16.26` / `v16.26-common-genesis` |
| parents | `[-1,0,0,0]` |
| before views | `[[0,1],[0,1,2,3],[0]]` |
| after views | `[[0],[0,1,2,3],[0]]` |
| source index / leaf / parent | `0 / 1 / 0` |
| tau before / after | `1 / 1` |
| h before / after | `1 / 1` |
| delta h / trigger | `0 / false` |

Original v16.26 `atomic` is applied by the audit to these actual source-path transitions to extract and verify their receipts. It is not a callback in v16.39 and its output is not fed into a new continuation rule.

Every receipt field agrees across the three contexts; equality is not limited to source index, leaf or scalar profile. The complete native operation frames do **not** agree: they retain different goals, parameters, phases or precomputed routes. The example therefore exhibits information omitted by the primitive receipt. It does not exhibit nondeterminism of an identical complete program state.

The two r=2 contexts already prove that r alone does not determine the next receiver coordinate. The stopping context shows that a primitive old tau of one can occur inside an enclosing target-one operation or inside an enclosing target-two operation. This is a counterexample to generally identifying a receipt's old tau with the retained parent target. It does not prove that r must be retained independently of the goal or that a full earlier history is necessary.

### 2.4 Simultaneous view-label permutations

Apply any permutation pi to the three view labels, replacing bit `1<<j` by `1<<pi(j)` in all supports and permuting the full-view arrays consistently. The singleton endpoints still use exactly the same two labels within each continuing pair. Shrink cannot change them, palette alignment is still absent, and the missing label is unique. The selected child position remains the appropriate position in the transported goal.

For the stopping context, the common singleton transversal remains unique. The source index in the shared receipt transports to pi(0), while the removed child remains 1. Thus all six view-label presentations preserve the triple's receipt equality and its distinct next-coordinate/stop outcomes.

This establishes view-label covariance for these fixtures. It does not assert that permuting the ordered child positions leaves the entire chosen chronology unchanged: the original algorithm explicitly selects the first mismatching or first goal position.

## 3. Why entering the missing-label branch can follow a neutral loss

The behavior above follows a general source invariant rather than a numerical coincidence.

After shrink and palette alignment, `current` and `goal` are singleton assignments on the same palette of r labels. Suppose all r labels are currently used, the chosen incorrect position has old label u, u occurs nowhere else, and its requested new label v is already used elsewhere. There are r−1 distinct labels forced by the other singleton positions, including v.

Before recoloring, the cover is r. The gain changes the selected support from `{u}` to `{u,v}`. The other r−1 labels already hit every position, including the new doubleton through v, and each is forced by another singleton. The cover is exactly r−1. Deleting u then leaves the singleton `{v}`; the same r−1 labels remain necessary and sufficient. Therefore the loss has

`tau_before = tau_after = r−1`,

while the active operation still has parent target r. Its next loop iteration finds one missing goal label and enters lines 44–47. No minimum cover is destroyed by that deletion, so the v16.26 local trigger is false.

A subsequent missing-label recoloring can either exchange which label is missing or restore all r labels, depending on whether its old label remains elsewhere. Each recoloring fixes a position. Completion is controlled by `current == goal`, not by the trigger or by cover equality alone.

This proof concerns a locally neutral primitive inside an active construction. Calling it a universally quiet physical event would erase the retained parent context. The original fixed six-vertex quiet contract remains a separate obligation.

## 4. Another original phase consumes a two-to-three loss

The missing-label loop is not the only continuation source. Consider `k=3`, `r=2`, initial `(1,1,2)` and goal `(4,4,2)`. The used palettes differ by old label 1 and new label 4. Original lines 37–39 retain that old/new pair and recolor every occurrence of the old label.

The hand-derived path is:

`(1,1,2) -> (5,1,2) -> (4,1,2) -> (4,5,2) -> (4,4,2)`.

Its full views and covers are:

| State | Full views | Root cover |
| --- | --- | ---: |
| Initial | [7,9,1] | 2 |
| First gain | [7,9,3] | 2 |
| First loss | [5,9,3] | 3 |
| Following gain | [5,9,7] | 2 |
| Endpoint | [1,9,7] | 2 |

At the first loss, old label 1 remains forced by another singleton, label 2 remains forced, and the newly singleton label 4 is now also forced. Thus the primitive loss raises the cover from two to three. The original for-loop then reaches the next old-label position and adds label 4 there. In full-view terms, losing child 1 from view 0 is followed by gaining child 2 in view 2: the receiving indexed view is different from the loss source.

This is a real original conditional continuation with retained operands. It belongs to palette alignment, not the missing-goal branch. Recording its phase prevents the audit from inventing a single universal receipt-trigger mechanism for all continuation examples.

## 5. Original production, adoption, and caller provenance have two layers

### Local construction

`local_path` retains `current`, `goal`, r, the active loop, and its operands. `recolor` at 33–36 modifies `current`, appends each primitive state, and leaves the modified `current` for subsequent loop decisions. The local continuation is therefore actual original state adoption and consumption within the constructor, not merely a descriptive outcome field.

### Full-state replay

Original `build` first calls `local_path` at line 74 and obtains the **entire local route**. Only afterward does its loop at 75–82 compare consecutive local supports, determine the changed incidence, and toggle it into full support state M. Additions are lifted in ancestor-first order and removals in descendant-first order. Each full-state step is appended, M is checked against the normalized target at 83, and the stored path is transposed into full views at 85.

Consequently, at a full-state M checkpoint the later route has already been computed. The next M write consumes the retained route; it is not selected by a newly returned v16.26 receipt or by a callback from the M loss. At the earlier local construction layer, the same mathematical primitive is followed by the original current/goal loop. Both are substantive original consumers, but their causal order must not be conflated.

### Existing original caller

`campaign.produce` reads q and component representative indices from inherited base records, calls `construct.build` on those endpoint states at 38–40, translates every returned state to a native state index, and stores the resulting certificate. The original campaign verifier calls the separate path checker and checks its exact expected pair identity set.

For the two-leaf star `p=(-1,0,0)`, k=2 and q=(2,0,0), the exact fiber contains only `[3,5]` and `[5,3]`. Nonempty child supports must be disjoint to require two labels, so they must be opposite singletons. Either single-incidence addition creates a one-view cover, and either deletion empties a child support. The two states are therefore separate exact-fiber components, and the original component representatives supply this pair to the campaign.

The constructor's predicted path is:

`[3,5] -> [3,7] -> [1,7] -> [5,7] -> [5,3]`.

This gives a small original caller-to-constructor-to-certificate-consumer chain. Its reduced bound-three replay is separate from the four-vertex diagnostic universe. It does not establish that the original campaign selected every diagnostic endpoint. In particular, supplied same-fiber endpoint probes can be legitimate constructor inputs even when the campaign's component-pair enumeration would not choose them.

The original caller obtains its goals from supplied enumeration/component records. Neither the theorem nor a successful replay derives a physical endpoint request from the accepted occurrence in the fixed research contract.

## 6. The exact frozen diagnostic universe

The r=2 diagnostic endpoints are all length-three singleton tuples in `{1,2,4}` using exactly two labels. There are

`choose(3,2) * (2^3-2) = 18`

such endpoints and 324 ordered pairs. The identity pairs are included. The six view-label presentations of the r=1 stopping context are additional cases; the twelve continuing twin presentations and the alignment example are already members of the 324-pair universe.

The independent verifier must reconstruct these identity sets, rather than accept the record count as coverage evidence. It must reconstruct the expected source schedule independently, verify every native full-state move, and check every complete extracted loss receipt. Same-receipt comparisons must point to the actual case and edit, with the actual next move or true absence of a next move.

The old-tau substitution is a counterfactual metadata control, not a repaired native event. For example, giving the complete r=2 twin path target profile `(1,0,0,0)` because its shared loss has old tau one causes the original checker to reject its endpoints/zero-cost normalization. The route endpoints actually have profile `(2,0,0,0)`. This does not assert that receipt old tau is always wrong: in other phases and contexts it agrees with the parent target.

## 7. The fixed six-vertex active/quiet contract is unchanged and excludes this constructor

The approved controls remain

`p=(-1,0,0,0,1,1)`, k=3,

`A=[1,23,47] -- lose node2 from view2 --> Z=[1,23,43]`,

`Q=[5,23,43] -- lose node2 from view0 --> Z=[1,23,43]`.

Their affected root cover changes are one-to-two and two-to-two respectively. Z has full profile `(2,2,0,0,0,0)`. All six view-label permutations are retained. None of the star stopping or identity-path diagnostics replaces this quiet family.

For Z and its actual profile, active vertices are 0 and 1. Neither is saturated because both have coordinate 2 while k=3. The active skeleton contains edge 0→1, and its subtree contains no saturated vertex. Thus `classify` finds the saturation condition false. Also, vertex 1 has support `{1,2}`, a proper subset of the view palette. An endpoint beginning at Z therefore fails the endpoint-full alternative regardless of the other endpoint. Original `build` rejects at line 52 before normalization or state writes.

This applies to the frozen Z→Z admission control and all its view-label permutations. It is a failure of the selected sufficient constructor's domain, not an impossibility theorem about other native routes. The original campaign has a distinct graph-search branch outside that sufficient condition; this proof does not silently replace the requested constructor with it.

A one-state alleged zero-cost normalization at Z under the active pre-loss profile `(1,2,0,0,0,0)` also fails the original checker: Z does not have that target profile at its required endpoint. This preserves the authentic occurrence and prevents substituting the earlier profile as if it already described the adopted state.

There is no quantum operation in this replay. The coherent record–carrier quiet family, its domain and its projector are neither modified nor tested by these star constructions.

## 8. What the result can establish

The source establishes an original conditional chain in which retained parent context changes what follows an accepted mathematical primitive. The disclosed triple shows that the entire primitive receipt and current membership state can be insufficient to determine the next action or stopping. The alignment example separately shows an original pending loop continuing after a cover-increasing loss into a different view. The original enclosing algorithms really adopt and consume their own states or routes.

This advances the account of retained context. It does not derive an occurrence-associated physical target, make a local receipt the caller of a constructor that never reads it, or satisfy the fixed six-vertex/quantum quiet contract. The endpoint choice and the actual invocation boundary remain supplied by the mathematical task or original enumeration context.

An original enclosing process may qualify without a serialized receipt argument. What is still required for the approved complete example is source evidence that its retained request is the one associated with the actual occurrence, on the declared domain, with the required quiet behavior. No new dispatcher, receipt replacement, receiver-writing rule or endpoint selector is introduced by this bounded replay.

## 9. Concurrent donor-grade discussion remains a separate source lead

Part 2 [comment 7634811429](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7634811429) was read before the scope freeze. It distinguishes agreement of candidate donors on the required ancestor-chain restriction from mere separate compatibility with a receiver. Its proposed push/glue composition and reported enumeration counts belong to a concurrent exploratory audit. They do not enlarge this replay or acquire independent verification from the parent-context results.

The earlier one-gain and complement-helper source proofs are retained as a separate appendix. Their donor roles, full-union assumptions, and distinction between pathwise quiet and endpoint equality remain necessary qualifications.
