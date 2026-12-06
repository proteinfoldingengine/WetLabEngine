# Canonical M5 normal forms erase the event/no-event bit even from ordered rows

Date: 2026-12-05 America/Phoenix. **Status: AUTHOR-SIDE CONDITIONAL ALGORITHMIC THEOREM**. Three original v16.54 historical-verifier cells were preregistered in [ORDERED_COLLISION_FAMILY_CONTRACT.md](ORDERED_COLLISION_FAMILY_CONTRACT.md), implemented in [ordered_collision_family_stock.py](ordered_collision_family_stock.py), and **all three passed** exact original independent verification in [GitHub Actions run 47600912921](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47600912921); independent ZIP digest/readback in [CI_READBACK_47600912921.md](CI_READBACK_47600912921.md). This scoped success does not imply every larger parameter family satisfies independent width/cover path admissibility. Independent scientific review pending; PR stays draft.

## 1. Exact code-defined objects

Let h>=2, n>=h+1. Fix an *ordered* palette of k=2n labels and the original noncyclic M5 `balance_route` and `relocate` workers. Write C_h(G) for the complete exact-h row family on a group G.

Compare two different initial full tables, with the same row count and **different history**:

- Unbalanced (event) input: C_h({0,...,n-2}) union C_h({n-1,...,2n-1}); the M5 size difference is exactly 2, so its supplied balancing rule chooses one larger-to-smaller relocation. The mover is label n−1 by the *supplied numerical-minimum rule*.
- Balanced (no-event) input: C_h({0,...,n-1}) union C_h({n,...,2n-1}), together with D full-palette rows of all 2n labels. The M5 balance loop performs no relocation.
- In both, use `form='module'`, h-uniform row width floor, one supplied `balance_route` invocation, and q=2(n-h+1). The initial retained group partition, ordered label palette, code and call are *premises*, not emergent physics.

## 2. Theorem: literal fully indexed terminal collision

**Theorem C (code-defined canonical history erasure).** If the original M5 routines complete on the declared inputs, their last **entire ordered table** is identical, despite event count one versus zero. The number of required full-palette rows in the balanced input is

    D = C(n−1,h−2),

and this value is exactly the number of spare rows the unbalanced relocation creates.

**Proof by inherited source inspection and binomial identities.**

(1) The unbalanced initial number of rows is

    r = C(n−1,h)+C(n+1,h).

The balanced core has 2C(n,h) rows. Pascal's identity gives

    r − 2C(n,h) = C(n−1,h−2) = D.

Thus the two declared initial arrays have identical number r of physical storage slots.

(2) The unbalanced M5 worker sees unique size-gap-2 pair, with source the larger group. The selected mover `u=n−1` initially belongs to C_h on n+1 labels and therefore occurs in C(n,h−1) exact h-row slots. After transfer it joins the old small module of n−1 labels, so its new star contains C(n−1,h−1) rows. The archive `relocate` rewrites the old source slots to those exact new-star rows and assigns the remaining

    C(n,h−1)−C(n−1,h−1) = C(n−1,h−2) = D

to the **full palette**. Every other old donor exact row remains a core row of the reduced donor group; every original receiver exact row remains an old receiver core row. Consequently, at the **completed relocation** boundary the full row multiset is exactly the balanced pair of complete n-label h-cores, plus D full-palette rows. All subsequent label groups are the canonical contiguous (n,n) group parts. No assumption of source-identifying physical ownership is made.

(3) The already-balanced input starts with precisely this balanced core plus D full-palette rows. The original M5 `normalize_extras` retains canonical core representatives and full-palette pads. Neither branch has any remaining width imbalance, so neither runs another relocation.

(4) Both pass through the original `balance_route` canonicalization. Under these contiguous group labels it uses the identical group renaming, replaces all D unrepresented full-palette slots by the **same first canonical exact h-edge**, and uses `Path.reorder` to reach the same lexicographically sorted desired list. Thus their *entire indexed end tables coincide*, even though their inputs and primitive execution paths differ. QED.

The normal-form collision is not just uncolored graph isomorphism; the terminal row values in every fixed numerical storage slot coincide.

## 3. Cover-bound consistency and evidence boundary

Each complete core C_h(G) on |G|=s has hitting-set number s−h+1. For two disjoint unbalanced groups s=n−1,n+1 the total is `(n−h)+(n−h+2)=2(n−h+1)=q`. For the balanced pair s=n,n it is `2(n−h+1)=q`. Extra full-palette pads cannot lower the hitting number forced by the disjoint complete cores.

That **endpoint** cover identity does not automatically prove that *every primitive edit of every parameter cell* passes the inherited guards. That is why three separate frozen original `verifier.verify_record` cases are checked in [ordered_collision_family_stock.py](ordered_collision_family_stock.py): (n,h)=(4,3), (5,3), (5,4), with row totals 11,24,16, pads 3,4,6, q4,6,4 respectively.

The **three declared cells all PASSed** unchanged original independent verification in run 47600912921. The (n,h)=(4,3),(5,3),(5,4) event/no-event full edit counts were respectively **54/75, 132/172, 128/156**, all with identical full ordered terminal rows; [archive and exact member hashes](CI_READBACK_47600912921.md). This is bounded three-cell evidence, not an all-parameter verifier claim. The already published [2026-12-05 (4,6),h=3 original-stock run](CI_READBACK_47590718602.md) confirmed full source relocation on that arm; the new matched no-event arm is a separate validation.

## 4. Implication: a real lower bound on event memory, not a physical law

Let `H` denote the full ordered final stock table and `e` be the binary fact "a larger-to-smaller relocation occurred in this call". Because these two calls have distinct e but equal H,

    no deterministic function f(H) equals e in both histories.

Even granting a reader access to every numbered storage slot does not recover the past event from this terminal normal form. If a downstream consumer needs to distinguish these two histories, it must have access to *some* additional source-dependent information not contained in H (at least one bit for this two-history discrimination). A before/after pairing, an audit log, a software call flag, or an extra retained record would do so **only if it is actually available to the native consumer**. This work does not add any of them.

The state is not an unconditionally sufficient physical description: a real system could retain degrees of freedom absent from this current model. The conclusion is restricted to the current original M5 state and code-defined endpoint.

## 5. Relation to the preceding three-edge certificate and M9 reader

The [minimal-access theorem](MINIMAL_ACCESS_RESULT.md) says that, at a *transient* write boundary, two old receiver edges and one donor-written new edge can locally identify a source under a granted three-edge view. That is not a proof of a stored historical event bit or native source-aware decision.

A separate preregistered [reorder-slot test](REORDER_ACCESS_CONTRACT.md) asks whether the actual canonicalization moves the source into the four originally receiving storage slots. Its first positive prediction was falsified (source does not appear there in the full stock run); the corrected negative control and its own run/receipt must be inspected. Its failure history is retained.

The independently reviewed M9 parent-return test establishes a different type of positive: a local leaf-membership bit can really alter an inherited clearance **given** a supplied withdrawal. There is still no inherited, same-provenance-object M5-to-M9 handoff, and the M9 forcing theorem shows the initiating withdrawal is not fixed by width/cover constraints alone.

## 6. Requested independent objections

1. Check all binomial identities, full exact-star source rewrite, spare-row count and exact ordered canonical target, including h=2 and n=h+1.
2. Check every independently verified stock cell and preserve failures where the within-path width/cover guard is not satisfied. Do not infer all-n primitive admissibility from three cells.
3. Try a stock current-only reader of the full ordered terminal state that distinguishes the **one-relocation** arm from the **zero-relocation** arm. Such a reader would contradict literal full-table equality, so identify precisely any additional state it is accessing.
4. Attempt to find a **native, receiver-accessible** original record that survives the equal ordered endpoint and affects a subsequent action; if none exists, classify the missing extra state instead of importing a new software memory tag.
5. Reject claims that a numerical row position, code phase index or prior group-size field has become an intrinsically generated physical actor, endpoint or clock.

**Disposition:** Author-side general code-defined theorem with three preregistered original-code/independent-verifier accepted cells and independently audited artifact ZIP. Full Genesis Pin and physical interpretation NOT_DERIVED, scientific_breakthrough=false. Independent whole-argument mathematical review pending; PR #229 remains DRAFT/UNMERGED.
