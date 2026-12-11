# Targeted caller screen: donor restriction and activation in v16.22–v16.25

This companion records the earlier static source search. Its no-execution statements apply to that search; the separate bounded v16.37/v16.39 replay is reported in the packet root. Source identities are included in the unified packet SOURCE_MANIFEST.json.


Source snapshot: `0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8`.

**Finding: no original event-to-restricted-donor-to-receiver chain was found in
the inspected callers.** There are useful original operations on both sides of
that missing edge: a multi-view gluing continuation that adopts intermediate
results, a locator that can obtain a required datum from a third view, and a
before/after-aware refinement certificate producer. The original callers do
not connect these into the requested event-associated receiver update.

This is a targeted follow-on source screen, not a new experimental failure and
not a replacement or republication of PR286's existing source boundary. It did
not rerun whole-source gluing or direct-refinement candidates. No scientific
module or original test/campaign was executed.

## Corpus boundary and method

The packet contains all **18 root-level Python files** in these four named
directories, plus their **six type/proof documents**, for **24 originals**:

- `v16.22-response-selection-closure`
- `v16.23-overlap-descent`
- `v16.24-consistency-order`
- `v16.25-pruning-refinement-closure`

`REMOTE_INVENTORY.json` records the four directory inventories at the pin.
`SOURCE_MANIFEST.json` records each materialized file's original path, Git blob,
SHA-256 and byte count. All 24 local originals matched their remotely declared
Git blob and byte count. `STATIC_INTERFACES.json` records parsed definitions,
imports and call expressions; this is a syntax inventory, not a dynamic call
graph. `CALLER_LEDGER.json` preserves the 45 syntax-visible calls to ten named
producer/restriction functions. `STATIC_VERIFICATION.json` records source
integrity and report-anchor checks, with zero scientific modules executed.
The engines, relevant verifier consumers, tests, publishers and proof
claims were read at their actual definitions. The `evidence/` directories,
transitive older campaigns launched by publishers, and callers elsewhere in
the archive are outside this screen.

The admission question allows the occurrence as input and allows an original
pending operation as event context. It does not demand a serialized receipt or
a derivation of the occurrence's origin. The missing association is a program
edge that chooses the needed donor/restriction and makes the receiving action
active for that occurrence.

## 1. v16.23 constructs intersections and performs gluing, but does not select a restricted donor

Original `engine.py`, blob `b18f52109ccff9c7dc77542d3b8f3e5d5989102a`:

| Operation | What the original source produces or consumes | Admission boundary |
| --- | --- | --- |
| `push(p,X,Y,values)`, 50–57 | Sums source coefficients along ancestral retraction fibers from a supplied fine view to a supplied retained view | `Y` is supplied; it is not selected from an occurrence or receiver need |
| `glue(p,Y,Z,y,z,positive=False)`, 59–68 | Derives `U=Y union Z` and `J=Y intersection Z`; checks equality of actual pushforwards to `J`; returns the inclusion-exclusion source on `U` | The full two local views and their values are already supplied |
| `glue_many(p,views,values,positive=False)`, 70–80 | Retains the next supplied view/value, assigns the newly glued source to `x`, updates `current` to the union, and consumes both in the next iteration | Real original continuation and intermediate adoption, but no event-associated choice or restriction of a donor |
| `glue_response(p,Y,Z,y,z)`, 82–86 | Fixes root-zero representatives, checks overlap equality, and returns a joined potential class on the union | Already supplied response classes, not a source-occurrence dispatcher |

In `glue`, the intersection is a compatibility domain. It is not used as a
newly chosen donor view passed to another gluing operation. The output keeps
the union of the full supplied inputs. Inside `glue_many`, the active frame
does retain a pending list iteration and consumes each returned result. That
pending context receives full supplied view/value pairs; no inspected branch
reduces a donor according to an accepted edit, reads a pending source event, or
adopts the union as a changed member of the original indexed cover.

The distinction between event source and donor therefore matters. Naming the
event's source view as one argument to `glue` does not establish that this view
contains the missing datum. If another view contains it, an existing caller
must select that view and any necessary retained subview. These functions have
the map operations needed to use supplied choices, but the inspected calls do
not make the missing choices from the event.

### Actual callers

The only non-test direct calls to `glue` in these four root-level Python sets
are in `glue_many` and `cone_summary`. The latter enumerates local integer
mass compositions with totals zero through two, indexes one side by its
overlap pushforward, glues compatible pairs, and records positivity counts or
a negative witness (`engine.py`, 137–151). Its enclosing `case` enumerates all
retained pairs; `produce` enumerates tree cases. It does not process an
occurring loss or update a receiver view.

`glue_many` and `glue_response` have only test callers within this corpus.
`test_gate.py` invokes them on supplied fixtures to check associativity,
positivity, repeated views and potential-gauge independence. The tests adopt
returned tuples into local variables or assertions. They do not provide a
native event-to-donor caller.

The independent `verify.py`, blob
`71ae5cd88f1045ee89d276cedbe99daa2645e99d`, does have a separate `combine`
consumer at 256–271. It applies decoded gluing matrices to generated basis
vectors, feeds the result into a second combination, and checks both
parenthesizations. This is real mathematical application and intermediate
consumption within verification. Its source is exhaustive certificate testing,
not a pending receiver transition associated with the accepted occurrence.

## 2. v16.24 already locates data in whichever view contains them

Original `engine.py`, blob `666617d33bf8925699d0dc440565588a5e40e57e`, contains a
closer donor-related operation than whole-view gluing:

1. `child_covers` at 82–97 computes a minimum subfamily covering each vertex's
   children, including an explicit support of view indices.
2. `sharp_witness` at 110–131 selects a vertex whose current covering number
   attains `h` and constructs a formal sharpness witness.
3. For the selected vertex and each immediate child, 123–127 choose the first
   view containing that node and build subtree-sum coefficients in that view.

That third step can obtain a required datum from a third view. The donor is
selected by actual current incidence, not assumed to equal the source view.
However, the returned object is a separating functional and synthetic witness
record. The routine creates `c` from the chosen critical vertex; it does not
receive the actual local data or an accepted occurrence, restrict a donor
carrier for a subsequent glue, or update an indexed receiver.

The original consumer is `certify` at 133–146. It computes current cover
numbers, enumerates a finite grid of subtree coordinates, and includes the
witness in a certificate. `produce` and tests call `certify` on enumerated or
specified covers. There is no conditional handoff from a before/after loss
event into this donor lookup.

The independent verifier supplies a second clear positive. In `verify.py`,
blob `f3d0cd6e54731e13771c9d1e2c2fa3f0db8a33a3`, 162–172 construct a left inverse
for the actual stacked local fiber maps. For each node `v`, 166 chooses a view
containing it and 168–169 extract its subtree sum from that view. The verifier
then multiplies by the inverse zeta map and checks the resulting left-inverse
identity. This can read across the whole supplied cover and is not confined
to an event's source view.

This is a certificate/reconstruction consumer. It has no receiving-state write
or activation rule attached to the actual occurrence. Promoting its selected
view into a physical donor or reusing its internal node choice as an event
request would require an additional caller. The source's own H2 describes a
minimum cover as a proof/certificate witness, and H5 describes the selected
view coefficients as a separating certificate.

## 3. v16.25 is before/after-aware, with genuine staged consumption

Original `engine.py`, blob `e9c576a2590c8e16812f1b3fa0436111e3648f1c`:

`certify_refinement(raw,before,after)` at 55–57 accepts an indexed same-union
refinement, validates each retained subview, compares the two consistency
orders, and constructs composition records. It would be inaccurate to say
that this source cannot represent a change merely because it has no field
named `receipt`.

`composition_records` at 47–54 derives an intermediate view through
`midpoint(p,y,z)`. For every standard basis input in each original view it
computes both a direct pushforward and a staged pushforward. In the staged
expression, the output of `push_between(p,y,m,x)` is actually consumed by
`push_between(p,m,z,...)`. The pending final target `z` remains available across
that computation. This is a genuine original internal continuation.

The endpoint `z` is nevertheless the supplied `after` view for the same index.
The operation creates per-view comparison certificates. It neither selects a
different donor view nor joins an absent membership or source datum into a
receiver. The original test callers give both endpoints explicitly and pass
the certificate to `verify_case`; the main campaign enumerates componentwise
refinements and records threshold transitions. No inspected call forwards this
before/after comparison into `glue`, `glue_many`, `glue_response`, or the
v16.24 donor locator.

This observation identifies a caller boundary. It is not a rerun of the
direct-refinement failure and does not rebrand the older refinement theorem as
a new no-go.

## 4. v16.22 preserves a real reference response without event activation

Original `engine.py`, blob `9b71ce47bbef83132f00270f8a9a19e7721864d6`, constructs
actual retained source/potential comparison maps (`maps`, 74–92), the fixed
reduced tree Laplacian (`root_laplacian`, 130–134), and candidate response
matrices (`candidate`, 137–144). `produce` at 150–165 constructs and returns the
fixed Green inverse and the full formal comparison solution certificate.

The fixed inherited inverse remains unique when its inverse equation is part
of the premise set. The broader comparison family has the separate depth
freedom described in its proof. Neither fact supplies an event-to-donor
association. The original verifier applies the unit/depth candidates to a
fixed balanced source witness at 277–284 and returns the output distinction.
No inspected caller selects a donor restriction, invokes a receiver response
because of the accepted event, or adopts that response as a changed retained
state.

These are formal rational source and quotient-potential objects. Membership
sets, source amounts and response classes must keep their original types; a
common array size does not justify identifying them.

## Decision and next admissible edge

This screen leaves three useful pieces explicitly available:

| Original piece | Positive scope | Still missing for the target |
| --- | --- | --- |
| `glue_many` | Original continuation retains supplied next operands and consumes intermediate unions | Event-associated donor/restriction choice and receiver adoption |
| v16.24 donor lookup / left inverse | Finds a datum in a containing view, including a third view | Binding of required datum to the accepted occurrence and a receiving action |
| `certify_refinement` / staged pushforward | Represents before/after change and consumes an internally produced intermediate result | Cross-view donor selection, joint consumer dispatch, and receiving-state adoption |

An admissible next candidate must expose an original caller joining one of
these pieces to the actual occurrence or its original enclosing pending
context. In particular, it must trace the donor separately from the event's
source and show where the needed retained donor domain comes from. Merely
composing these functions in new audit code would not establish that edge.

No complete candidate is proposed for scientific execution on this evidence.
No quiet-family result was recalculated, and no archive-wide absence theorem
is claimed. The new work here is the focused caller accounting; the inherited
mathematics and PR286 boundary retain their existing status.
