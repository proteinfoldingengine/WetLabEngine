# Deletion-corridor inverse: exact source candidates from the boundary

## Claim

Fix one rooted carrier and fixed label indices.  Let the start and end holdings be nested and prefix-closed, have the same full union, and satisfy `end(v) subseteq start(v)` at every site.  At a selected ternary vertex, suppose the local minimum cover rank is one at the start and two at the end.  Only legal pure support-leaf deletions are permitted between them.

Let `S` be the set of labels present at all three immediate children in the start table.  Across **all** legal deletion-only paths from the fixed start to the fixed end, the set of incidences whose deletion can be the rank-one-to-rank-two transition is exactly

```text
{(x,C) : x is in S and x is absent at child C in the end table}.
```

Consequently the rank-raising source incidence is uniquely identifiable from the complete boundary data iff `S` contains exactly one label and that label covers exactly two children in the end table.

This is source identifiability for a specified deletion corridor.  It is not a proof that a stock first-anchor call is invoked, that the first anchor selects the identified incidence, or that a receiver has access to the start table.

## Necessity

A deletion-only path cannot create a label which covers all three children.  While any label remains universal, the local cover rank is one.  The rank first becomes two exactly when the last universal label loses its first child incidence.

If deletion of `(x,C)` is that transition, then `x` was universal at the start, hence `x` is in `S`, and `x` is absent at `C` in the end because incidences cannot be reintroduced.  Thus every possible transition incidence belongs to the displayed set.

## Sufficiency

Take any displayed candidate `(x,C)`.  The end rank is two, so no initially universal label remains universal at the end.  For every other `y` in `S`, choose a child where `y` is absent at the end.  Delete the start-minus-end incidences of `y` below that child bottom-up, and then delete `y` at the child.  This destroys every other initial universal label while leaving `x` universal.

Next delete all start-minus-end incidences of `x` strictly below `C`, bottom-up, and then delete `x` at `C`.  Immediately before that last deletion, `x` is the sole remaining universal label, so the rank is one.  Immediately after it, no universal label remains.  Every intermediate holding table contains the end table, so its rows stay nonempty, its union stays the fixed end union, and its local cover rank is at most the end rank two.  The deletion therefore raises the rank to exactly two.  Finish all remaining start-minus-end deletions bottom-up.

Every edit is an inherited support-leaf deletion: descendants that must lose a label are cleared before their parent incidence, and no incidence belonging to the end table is removed.  Hence every displayed candidate is realized by a legal deletion-only path.

## Exact uniqueness criterion

Since the end rank is two, each label in `S` is absent at at least one final child.  Each such absence contributes one candidate pair.  The candidate set is therefore a singleton exactly when `S` has one member and that member is absent at one child—equivalently, it covers exactly two final children.

## Rejecting controls

1. **A unique final anchor need not identify the source.**  Start all three child rows at `{a,b}` and end at `({a},{a},{b})`.  The final table has the sole overlap `a` on the first two children, but the candidate set is `{(a,C),(b,U),(b,V)}`.  Different legal orders make each of those incidences the rank-raising deletion.
2. **A uniquely identifiable source need not be selected by the first anchor.**  Start at `({a,b},{a},{a,b})` and end at `({a,b},{a},{b})`.  The source candidate is uniquely `(a,C)`, but the end table also overlaps on `b` at `U,C`; the unmodified v16.52 scan may select `b` first under a corresponding presentation.
3. **The start boundary is load-bearing.**  An end table alone does not determine `S`.  Treating its unique overlap as the event label repeats the failed late-read inference exposed by the same-preparation controls in PR #210.

The accompanying controls script verifies the two finite counterexamples and the original six-site boundary without using a production dispatcher.  It is a proof check, not a prospective numerical campaign or evidence of physical frequency.

## Native connection and remaining premise

The legality used above is the inherited v16.26 nonempty-row, fixed-union, ancestry-preserving support-leaf deletion rule.  The theorem removes an **immediacy** premise: an identified source incidence can survive intervening edits when the corridor is independently certified as deletion-only and both boundaries are available on the same indexed object.

It does not remove the current first unsupported correspondence.  The inspected v16.26 factorizer takes a target endpoint and does not invoke the v16.52 first anchor; the v16.52 worker does not receive the v16.26 receipt.  A native handoff must still establish the deletion-only corridor and make the relevant boundary record available to an existing consumer on the same provenance-bound object.  Invocation, receiver ownership/access, and actual-event correspondence remain open.  Native bridge status: `NOT_DERIVED`.

The exploratory counts previously posted in PR #111 are disclosed but are not used as proof evidence here.  This result rests on the general argument and the explicit rejecting controls above.
