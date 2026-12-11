# Static two-arm witness: an informative parent receipt does not actuate a receiver

Status: exact source reasoning, not a new execution or scientific campaign. The accepted occurrence is retained. This is not a substitute for the fixed quantum quiet family or the prior structural six-state clearance contract, and it is not a native positive claim.

## Original source fact

For any accepted call `atomic(raw,before,index,leaf)` in the unchanged v16.26 engine, the body sets `ys` to the validated before views, forms `z` by removing `leaf` from `ys[index]`, then performs:

```python
zs=list(ys)
zs[index]=z
zs=tuple(zs)
```

No subsequent statement changes `zs`. Consequently, for every legal input and every view j different from index,

    receipt['after'][j] = receipt['before'][j].

This is an exact invariant of the original operation, independent of the computed parent, trigger, covering number, presentation, or chosen tree. A finite numerical permutation panel would only sample this source invariant.

The receipt's parent and trigger are nevertheless informative state-derived fields. The following two-arm witness shows the distinction explicitly.

## Fixed native parent state and accepted event

Parent array: `(-1,0,1,1)`. Vertex 0 is the root, vertex 1 its child, and vertices 2 and 3 are children of 1.

Accepted event in both arms: remove leaf 3 from view 0, namely `index=0, leaf=3`. Views 1 and 2 are the matched receiving views and are identical in both arms.

| View | Active before | Quiet diagnostic before | Active after | Quiet diagnostic after |
| --- | --- | --- | --- | --- |
| 0, event source | {0,1,2,3} | {0,1,3} | {0,1,2} | {0,1} |
| 1 | {0,1,2} | {0,1,2} | {0,1,2} | {0,1,2} |
| 2 | {0,1,3} | {0,1,3} | {0,1,3} | {0,1,3} |

Every view is ancestor-closed; the designated source contains the nonroot leaf; that leaf has no descendant in its view. The union of views is {0,1,2,3} both before and after because view 2 retains vertex 3. Thus both actual losses meet the original operation's legality requirements.

## Exact receipt differences

The relevant parent is 1 in both arms. Its children in the common union are {2,3}.

- **Active arm:** before the loss, view 0 alone covers both children, and it is the unique one-view cover. After the loss, no single view covers both; two views are needed. The old unique minimum cover is destroyed, so `trigger=True`, `tau_before=1`, `tau_after=2`, `h_before=1`, `h_after=2`.
- **Quiet diagnostic arm:** before the loss, two views are needed. The old minimum covers are {view0,view1} and {view1,view2}. After the loss, {view1,view2} still covers both children. Thus `trigger=False`, `tau_before=2`, `tau_after=2`, `h_before=2`, `h_after=2`.

The native receipt therefore distinguishes the two parent-cover consequences while both receiving views remain unchanged. A true trigger is not, in this function, an instruction that writes to another view.

## Existing receipt adoption

For either arm, call `factor` with its endpoint equal to the corresponding single-loss after-state above. There is exactly one remaining removal: leaf 3 from view 0. Therefore the first `atomic` receipt is appended and its `after` is adopted as `cur`. The endpoint is then reached and the loop exits. No tie-break or additional event is needed for this argument.

The loop does not inspect the receipt's `parent` or `trigger` to invoke another consumer. Its adoption of `after` is real and should be credited; its stopping at the supplied endpoint is not receiver activation.

## Scope and recommendation

This witness is sufficient to refute the bounded claim that the original atomic parent/trigger receipt already causes a second receiver write. It does not prove that a later producer cannot consume that receipt, or that all available Genesis dynamics are receiver-blind. No such consumer was found in the inspected route.

Transporting the parent array, views and accepted event under a root-preserving vertex relabeling or view permutation leaves this single-loss argument intact. The general `factor` routine's multi-removal `max(rem)` selection is not claimed to be order-independent. A 72-case execution panel is unnecessary to establish the present source invariant and would not advance its native-binding status.
