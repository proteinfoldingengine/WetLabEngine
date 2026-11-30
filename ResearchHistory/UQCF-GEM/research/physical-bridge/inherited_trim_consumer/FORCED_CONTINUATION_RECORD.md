# Forced continuation writes a retained owner-fiber contrast

Date: 2026-11-30 America/Phoenix.  Status: strongest positive analytical
construction frozen before verification code.  Proposed category B result in
support of the operation-first Path-A trace; not a physical receiver result.

## 1. New inherited source and target

The new source unavailable to the matched-trim attempt is the original v16.26
atomic retained-view deletion together with v16.27's consecutive use of an
event's actual `after` table as the next event's input.  The stock v16.27
enumerator filters by a supplied endpoint, but the theorem below proves that
the focal continuation is already the only endpoint-free legal atomic move.
Thus the endpoint does not choose that continuation in the focal arms.

The target is a same-provenance two-step trace.  Two first deletions start from
the same table and leave the candidate site with the same owner fiber.  The
current retained table then determines a unique legal second deletion, and
that inherited deletion writes different terminal owner fibers at the same
site.  This earns system-side consumption and a retained mathematical
distinction.  It does not identify that site with a physical receiver or make
the owner fiber accessible to one.

## 2. Frozen objects

Let `p` be a finite rooted parent map.  A retained table
`S=(S_0,...,S_{m-1})` is a tuple of nonempty ancestor-closed vertex sets, each
containing the root.  Its owner fiber is

`O_S(v) = { i : v in S_i }`.

The union is `U(S)=union_i S_i`.  For a nonroot `u in S_i`, the inherited
atomic deletion `d=(i,u)` is legal exactly when

1. `u` is a leaf of the induced view `S_i`; and
2. `|O_S(u)| >= 2`, so deleting `u` from `S_i` preserves `U(S)`.

Write `D(S)` for the set of all such endpoint-free legal deletions and
`S-d` for the inherited after-table.  No archive endpoint, priority, order or
reader is part of `D`.

## 3. Enabled-move locality theorem

**Theorem 3.1.**  Let `d=(i,u)` be legal in `S`, let `a=p(u)`, and put
`T=S-d`.  Then

`D(T) \ D(S) subset {(i,a)}`.

The candidate `(i,a)` belongs to the difference exactly when `a` is nonroot,
`u` was the last child of `a` present in `S_i`, and `|O_T(a)| >= 2`.

Every lost move other than the executed `(i,u)` has site `u`; it is a deletion
`(j,u)` whose union-preservation condition is destroyed when `i` ceases to own
`u`.  In particular, every move at a site outside `{u,a}` keeps the same
legality.

**Proof.**  Only the membership of `u` in view `i` changes.  The leaf status in
every other view is unchanged.  In view `i`, deleting a leaf cannot alter the
child set of any vertex except its parent `a`; hence only `a` can newly become
a leaf.  Ownership changes only at `u`, so the union-preservation condition is
unchanged at every site other than `u`.  This proves the inclusion and the
stated three conditions for `(i,a)`.  It also shows that a previously legal
move can be lost only at `u`, apart from the executed move itself.  QED.

**Corollary 3.2 (endpoint-free source-view handoff).**  If

`D(T) = {(i,a)}` and `(i,a) notin D(S)`,

then the actual retained after-table has exactly one legal continuation.  Its
view `i` is the view changed by the first event and its site is the parent of
the first cut.  An endpoint-filtered caller that takes this continuation did
not need its endpoint to select among legal atomic moves.

This is conditional on one more actual deletion occurring.  It does not prove
universal completion or install an autonomous scheduler.

## 4. Retained owner-fiber write

**Theorem 4.1.**  Fix one precursor `S`, one nonroot site `u` with nonroot
parent `a`, and distinct views `i != j`.  Suppose both `(i,u)` and `(j,u)` are
legal.  Let

`T_i=S-(i,u)` and `T_j=S-(j,u)`.

Assume

`D(T_i)={(i,a)}` and D(T_j)={(j,a)}`,

and accept the actual continuation in each arm.  Put

`R_i=T_i-(i,a)` and `R_j=T_j-(j,a)`.

Then

1. `O_S(a)=O_{T_i}(a)=O_{T_j}(a)`: the candidate site's complete owner fiber
   is the same initially and immediately after either first event;
2. `O_{R_i}(a)=O_S(a)\{i}` and `O_{R_j}(a)=O_S(a)\{j}`, so the retained outputs
   are distinct;
3. the second inherited deletion consumes the exact actual after-table from
   the first event; its identity is fixed by that table's singleton legal set;
4. if `D(R_i)=D(R_j)=empty`, the distinct owner fibers are terminal under the
   inherited same-union deletion grammar.

**Proof.**  The first deletions remove `u`, not `a`, so the owner fiber at `a`
is unchanged.  The singleton sets make the stated second deletions the only
legal continuations.  Those deletions remove `a` from view `i` or `j`
respectively, giving the two displayed fibers.  Distinct views yield distinct
sets.  Empty terminal legal sets give the final statement.  QED.

This is a source-event -> retained-state -> inherited-consumer -> retained-state
trace on one indexed table.  It does not yet establish event -> receiver
record.

## 5. Existing original witness

Use the original v16.27 `((())())` group, cases 2 and 3 (zero-based):

`p=(-1,0,0,1)`,
`S_x={0,1,3}` and `S_y={0,1,2,3}`.

The common precursor has exactly two endpoint-free legal cuts, `(x,3)` and
`(y,3)`.  In both arms `O(1)={x,y}` after the first cut.  Direct evaluation of
the inherited atomic rule gives

- after `(x,3)`: `D={(x,1)}`;
- after `(y,3)`: `D={(y,1)}`.

Each is the next deletion in the original archived path.  The outputs satisfy

- x-arm: `O(1)={y}`;
- y-arm: `O(1)={x}`;

and both have empty endpoint-free legal sets.  View `y` is structurally
distinguished without a numerical name because it alone owns root child 2 in
the precursor.  Cases 6 and 7 repeat the construction with an additional
root-only view.

The original certificate is historical evidence, not a newly discovered
preregistered count.  Its disclosed exploratory scan over 56,498 paths and
3,881 distinct transitions is diagnostic only and is not needed for Theorems
3.1 or 4.1.

## 6. Adversarial boundary and controls

The construction fails, as it should, under each of these controls:

1. if `u` is not the last `i`-child of `a`, `(i,a)` is not newly enabled;
2. if `a` is the root, it cannot be deleted;
3. if `|O_T(a)|=1`, deleting `(i,a)` would break union preservation;
4. if another legal move remains, the table does not uniquely determine the
   next event;
5. if the continuation does not actually occur, legality alone writes no
   output;
6. if the owner fiber is not justified as receiver-owned and accessible, the
   distinct terminal table rows are not an observation.

The endpoint-filtered stock `legal_steps` is not treated as a physical reader.
The earned consumer is only the second inherited atomic deletion, whose input
is the first event's actual retained after-table and whose legality is unique
without the endpoint.  Actual atemporal occurrence is accepted input, but an
identification of this mathematical deletion sequence with the physical event
and a receiver association for `O(a)` remain unearned.

## 7. Credit and next unsupported correspondence

- **Necessary mathematics proposed:** the first atomic deletion can force the
  identity of the only legal continuation, and the continued inherited
  operation writes a terminal owner-fiber contrast at a site whose initial
  owner fiber was identical.
- **Physical identification:** none.  A vertex, view index, legal move or
  software enumeration is not a receiver.
- **First unsupported correspondence:** a native source tying the owner fiber
  `O(a)` to an identifiable receiver with available access, or another
  inherited operation that consumes `R_i/R_j` and delivers their distinction
  to such a receiver.

Path B remains closed.  No probability law, geometry, clock, external
alignment, tensor split, copy gate, READS graph, instrument or reader is added.
Broad C3/C4-C6 and physical origin remain open.
