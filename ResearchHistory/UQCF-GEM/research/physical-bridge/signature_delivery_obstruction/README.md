# Genesis Pin: full inherited cover-signature collision and minimal receiver comparison

**Status: bounded GPT-only mathematical audit; native delivery and physical interaction law NOT_DERIVED.** No Gemini called. This report is stacked on [PR #294](https://github.com/proteinfoldingengine/WetLabEngine/pull/294) and retains the authentic six-vertex active/quiet controls. It examines the proposed *conditional* PR292 minimum-deficit all-tied precommit action, **not** an inherited interaction or action occurring after an already committed event.

## Source, semantics and exact scope

Original scientific snapshot: `0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8`.

- Original v16.26 `engine.atomic`, blob `c10ac57f988a439144e21898bd2b33ece0838a9b`: accepted source loss, source role, leaf, root-cover transition, full after-state.
- Original v16.34 `producer.signatures`, blob `2de7a5016f93ca8b664921e1a7f44486396e18a5`: for every parent `v`, computes `M_v` (all minimum-cover view subsets), `E_v` (essential view/child memberships) and `P_v` (per-view participation counts). Its original caller computes and serializes these structural descriptors; it does not perform a receiver-gain write.
- This [finite replay](signature_test.py) independently reproduces those formulas, rather than importing the original source modules. It tests the same complete fixed tree `(-1,0,0,0,1,1)`, 20 ancestor-closed view masks, ordered three-view covered arrays, and all **2,721 original-semantics admitted root-child losses whose root cover rises 1→2**, giving **5,442 receiver-event observations** (the two nonsource candidate receivers for each event).
- The targeted action is exactly PR292's **new proposed** all-tied minimum-deficit compensation, which would be applied **before** a pending deletion, not a genuine native post-loss response. Claims here must not be transferred to every possible physical response law.

## Negative result: even all original M/E/P signatures are not sufficient

Consider two authentic admitted losses at the identical source and child:

```text
First:  [3,15,51] --delete child1 in view1--> [3,13,51]
Second: [3,15,55] --delete child1 in view1--> [3,13,55]
```

In both cases the nominated receiver view0 holds mask `3` (root and child1). The complete original **M/E/P signature for every parent** of the resulting state is *identical*, as are source index, deleted child and nominated receiver's own holdings. The two other-nonsource view2 states differ by an extra membership in root child2.

For the proposed minimum-deficit policy, view0 is selected in the first event and must gain root children2 and3. In the second, view2 is a closer-to-complete candidate and view0 must remain unchanged. Thus the unchanged full structural signature **does not preserve the response-relevant information** even though it is a nontrivial, original computed global invariant.

Complete finite collision census with the nominated receiver's own holdings and source identity always retained:

| Additional available information | Distinct input groups | Conflicting groups | Receiver-event instances in conflicts |
|---|---:|---:|---:|
| None | 96 | 36 | 1,530 |
| Full root M/E/P | 756 | 36 | 294 |
| **All parents' full M/E/P** | 2,592 | **54** | **222** |
| Full M/E/P plus actual lost child | 2,730 | **54** | **222** |
| Comparison bit below | 132 | **0** | 0 |

Adding source identity, lost child, local holdings and the *complete* inherited signature is not enough for this particular response policy. This is an **information-loss obstruction for these projections**, not an archive-wide impossibility or a theorem that a different physically justified action must use the minimum-deficit rule. It is stronger than simply noting the previous trigger-only collision.

## Positive conditional compression

Given an already established active root cover-raising event, the original source role `s`, receiver `j ≠ s`, and receiver's local holdings `Z_j`, define the deficit `D_j=K\setminus Z_j`, with `K` the root-child set. In this three-view model there is one other nonsource view `k`. The new conditional eligibility bit is

\[
b_j=\mathbf 1\{ |D_j|\le |D_k| \}.
\]

The receiver's *proposed* local action is `D_j` when `b_j=1`, otherwise no gain. For the all-tied minimum-deficit policy, this statement is exact. Every one of the 5,442 receiver-event cases gives the correct proposed local action, and no equal-input group conflicts when `b_j` is supplied. The bit is covariant under consistent view relabeling and requires **no numerical tie-break**; when both deficits tie, both receivers are eligible. The root cover trigger itself is a separate condition and has not been replaced by this bit.

**This comparison is still audit wiring, not native delivery.** The current archived receiver-side input does not contain a justified operation that generates `b_j` from the other nonsource view, delivers it, and uses it to adopt a gain. Supplying the truth value externally would be another unauthorized hidden dispatcher. No physical first interaction, information carrier, synchronization, or clock is derived.

## Exact operation boundary and next test

The source-inspected original v16.34 `signatures` calculates global minimum covers but only returns structural descriptors to its producing routine; none of its source operations in this tested path invokes PR292's gain selection or writes to the receiver. Original v16.26 `factor` is deletion-only. Earlier original M9 `clear_role` prewrites proper descendants rather than sibling root children. Original v16.23 `push/glue` can combine *already selected* compatible local grades, but does not supply the target receiver or obtain this comparison by an inherited live call; do not confuse a conditional gluing operation with event-triggered delivery.

**Next source-native target:** identify a real operation that (1) produces the relative-deficit distinction on the accepted event or retained native context, (2) transfers an operationally meaningful record to the intended receiver without an externally supplied endpoint, (3) consumes it on the original continuing object, and (4) remains silent on the exact quiet case. A valid alternative need not obey the diagnostic minimum-deficit policy, but must predeclare a distinct response/quiet contract and test it against matched histories.

The finite code, exact result and original source blob identities are preserved. No Gemini or external independent review is claimed, no numbered physical stage certified, and no manuscript/branch merge is requested. **Genesis Pin: `native_bridge_status=NOT_DERIVED`; `complete_native_example_qualified=false`.**
