# Endpoint quotient under a fixed inherited packet type

Status: **necessary source mathematics only; physical bridge NOT_DERIVED**.

This supplement corrects and strengthens the provisional criterion in PR #270 comment
`7595481469`.  It asks a deliberately narrower question than general event binding:
once the accepted occurrence is already typed as one inherited v16.54 M1 packet, can the
observed first edit and current table determine the native receiver endpoint without
supplying a literal second operand or a receiver address?

## Immutable inspected source

Authoritative source commit:
`0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8`.

* `ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/model.py`,
  blob `a4a6407990c36084ab3b6e8e7da9022a4f9d63a8`.
  `Path.packet(x,y,original)` scans the frozen base rows in presentation order and calls
  `toggle(i,x,True)` exactly when row `i` contains `y`; `toggle` records no vertex when
  `x` is already present.
* `.../mechanisms.py`, blob `ab3541cba29d5e1ebd4fe6c56128daf020c1a81f`.
  The M1 packet family calls `route.packet(*ch,a)`, and the total dispatcher routes M1 to
  that family.
* `.../universe.py`, blob `517ab8e20bc364c106e9a9b3ffaac23dc3a3b258`.
  The original M1 generator sets `pairs = list(permutations(range(t),2))`; its generic
  API therefore admits all ordered distinct label pairs, not only pairs in a minimum
  cover.
* `.../verifier.py`, blob `e19999dfd46cd134d8191a59da7b8bf2cdb74b43`.
  The independent verifier reconstructs an M1 packet endpoint by adding `x` to precisely
  the initial rows that contain `y`.

No coordinate, cover, software diagnostic, or mask below is called a physical receiver.
The receiver rows are existing rows of the same provenance-bound table, and the only
consumer operation used is the inherited `Path.packet` write.

## Fixed contract and corrected eligible set

Let `A=(A_0,...,A_{n-1})` be the current ordered table, let `tau(A)=q`, and suppose the
first actual recorded edit is addition of label `x` to row `i`, producing `B`.  Fix the
operation contract to one original M1 packet `packet(x,y,A)` whose completed endpoint
`C_y` has `tau(C_y)=q-1`.

The eligible operand set is

```
Y_i(A,x) = { y :
    y in A_i and x not in A_i,
    i = min { j : y in A_j and x not in A_j },
    and x,y occur together in some q-element minimum cover of A }.
```

The middle clause is the correction missing from comment `7595481469`.  Earlier
`y`-holding rows that already contain `x` are no-ops, but an earlier `y`-holding row that
lacks `x` would have been the first actual edit.  Such a `y` is incompatible with the
observed edit at row `i`.

The minimum-cover clause is not an original API restriction.  It follows from the fixed
cover-reducing contract: if `K` is a `(q-1)`-cover of `C_y`, every original row not met by
`K` must be a `y`-holding row newly met by `x`.  Hence `x` is in `K`, and `K union {y}`
covers `A`.  Since `tau(A)=q`, this is a q-element minimum cover containing `x,y`.

For every eligible `y`, define the residual receiver mask after the observed first edit

```
M_y = { j : y in A_j and x not in B_j }.
```

The inherited packet endpoint is exactly `B` with `x` added to every row in `M_y`.
Consequently:

**Endpoint-quotient theorem.**  Under the fixed packet and cover-reduction contract,
the completed endpoint is independent of the unresolved eligible operand `y` if and
only if all masks `M_y` are identical.  When their common value is nonempty, the
existing native receiver row set is therefore determined by `(A,B,i,x,packet type)`
without selecting a literal `y` or adding a reader, copy gate, READS graph, tensor split,
instrument, or new dispatcher.

This is endpoint identification, not proof that the accepted event is a packet and not
a probability law.

## Positive control: different operands, one forced native endpoint

Use the exact ordered table

```
A = ({1,2}, {1,2}, {0}, {3}),  floors = (2,2,1,1),  i=0,  x=0.
```

Its minimum covers are `{0,1,3}` and `{0,2,3}`.  Both `y=1` and `y=2` are eligible,
including first-edit compatibility.  After the common first edit, both residual masks
are `{1}`.  Each original packet therefore has cover counts `3 -> 3 -> 2` and the same
completed native endpoint: row 1 gains `0`.  The label choice is unresolved but is
behaviorally quotiented out.

This removes one real premise on this fixture: **given the packet operation type**, no
separate operand-label selection or receiver-address selection is needed to identify the
endpoint.

## Required adverse controls

1. **Different-mask control.**  On
   `A=({1,2},{1},{2},{0})`, `i=0`, `x=0`, both `y=1` and `y=2` satisfy the same fixed
   contract, but their residual masks are `{1}` and `{2}`.  The two legal packet
   endpoints differ.  The theorem therefore refuses receiver identification.
2. **First-edit compatibility control.**  On
   `A=({1},{1},{0},{2})`, an asserted first edit at row 1 with `x=0,y=1` is impossible:
   row 0 is the earlier `y`-holder lacking `x`.  A criterion omitting the minimum-index
   clause admits a false operand.
3. **Isolated-gain control.**  Original `toggle(i,x,True)` reaches the same `B` and stops.
   It does not execute the residual mask and does not change the receiver.  A common
   nonempty mask cannot type the event as a packet.
4. **Generic-API scope control.**  The original universe's ordered-pair API does not
   itself require `x,y` to share a minimum cover.  That fact is earned here only under
   the stated one-step cover-reduction premise.

## Credit and exact remaining correspondence

* **New necessary mathematics:** the first-edit-compatible endpoint quotient, the proof
  that minimum-cover co-occurrence follows under the cover-reducing contract, and the
  positive/different-mask controls.
* **Physical identification:** none.  No new native rule binds the accepted atemporal
  pruning occurrence to M1 packet activation.
* **Verification:** the fixed fixtures and immutable source identities are checked by
  `verify_endpoint_quotient.py`; verification does not itself count as native progress.

On the positive fixture the first unsupported correspondence is narrowed to

```
(accepted event, current provenance-bound state)
    -> inherited M1 packet operation type.
```

Once that typing is supplied, the observed edit and common residual mask determine the
existing native endpoint without a literal `y`.  Outside the common-mask class, the
operand relation/receiver domain remains additionally unresolved.  Occurrence,
probabilities, receiver availability in general, PN/Bl/Side, Path B, broad C3/C4-C6,
and physical origin remain open.
