# Independent proof and admission gate

Prepared before this reviewer's scientific execution. The exploratory thread
finding is already known; these deductions are not presented as blind forecasts.

## Fixed diagnostic objects

The original parent array is `(-1,0,0,0,1,1)`. Indexed views are vertex masks.
The active input is `[1,23,47]`, with view 2 losing vertex 2. The quiet diagnostic
input is `[5,23,43]`, with view 0 losing the same vertex. Both adopt
`[1,23,43]`. The declared finite universe is the six simultaneous permutations
of the three view addresses, for both arms. These are twelve identities, not a
claim about every allowed input or the earlier quiet families.

Write `u` for the permuted original view 1 and `v` for the permuted original
view 2. Projecting root children 1, 2 and 3 to their holding-view sets gives

\[
A=(\{u,v\},\{u,v\},\{v\}),\quad
Z=(\{u,v\},\{u\},\{v\}),
\]

\[
B=(\{u,v\},\{u,v\},\{u,v\}),\quad
E=(\{u,v\},\{u\},\{u,v\}).
\]

The active root cover changes from 1 to 2. The quiet root cover stays at 2:
its third child requires `v`, while its second child lacks `v`. Children 4 and
5 of vertex 1 lie in different views throughout, so the global cover is 2 in
both arms. This is why the global diagnostic cannot substitute for the local
old cap in this fixture.

## Exact route result

The unique minimum cover of `Z` consists of the two indispensable labels
`{u,v}`. An ordered packet `(u,v)` yields `E`; `(v,u)` yields `A`.
The original M1 `layers` branch builds both of these endpoints from `Z` before
calling clipping. Consequently its returned root path is

\[
(E,B,A)\quad\hbox{if }u<v,
\qquad
(A,B,E)\quad\hbox{if }v<u.
\]

Each returned state has cover 1. The intermediate `B` is necessary for the
source's add-before-delete primitive joining order. There are three view
permutations with each direction. The quiet diagnostic supplies old cap 2;
both legs are empty, and the output is the singleton path `(Z)`.

These identities can be checked without executing or reimplementing the
producer's dynamic-programming cover search: the singleton second and third
root rows force the two labels, and the endpoint/union calculation fixes the
three returned states. The companion checker reconstructs occurrence receipts
by exhaustive bit masks over indexed views, without importing either source
producer, either original verifier, or the primary audit harness.

## Exactly what the authentic receipt contributes

The adopted root state `Z` is shared by the two histories, but the original
receipts differ. Their old caps are 1 and 2. Supplying cap 2 to the active
adopted state makes the route singleton; supplying cap 1 to the quiet adopted
state produces the three-state route. These are counterfactual audit inputs,
not admissible substitute physical histories. They isolate conditional
dependence on the externally bound old cap.

In the active case exactly one generated endpoint is the receipt's actual old
root projection `A`. That old projection can therefore orient the returned
path toward `E`. This removes information-theoretic ambiguity for an analyst
with access to the authentic receipt. The current original M1 output code
does not perform that comparison. A label-invariant interpretation of the
whole returned route does not establish a native orientation/adoption step.

## A returned route is not the executed accepted receipt

The current adopted root state is `Z`, of cover 2. Every returned active route
state has cover 1. Therefore `Z` is absent from the route, and the route cannot
be used as a live continuation beginning at `Z` without an additional rule.
The exact lower-bound/cap requirement and inclusion of `Z` cannot both hold.
This is an elementary statement about this interface, not a general no-go.

The oriented route `A -> B -> E` preserves the *source edit identity*: view 2
still loses vertex 2 in its second edge. It does not preserve the entire
original active receipt. The original receipt is `A -> Z` with local cover
`1 -> 2` and `trigger=true`; the route's corresponding deletion is `B -> E`
with cover `1 -> 1` and `trigger=false`. Any full-state overlay that displays
the route must be labelled an audit reconstruction. The output cannot record
a compensating write as if it had already occurred before the accepted loss.

A genuine original enclosing operation could, in principle, take a pending
source edit and perform precompensation before producing a narrower loss
receipt. That is a different, source-traceable event contract. No such enclosing
dispatch is established by the M1 call itself, and a post-hoc reclassification
would not supply it.

## Original-verifier metadata and original campaign scope

The thread's minimal case `['M1', {'kind':'layers','q':q}, Z, {}]` reaches the
producer. The original v16.54 verifier also requires palette size `k`, floors
`a`, and the declared original peak. Thus a minimal producer return must not
be described as having passed the original verifier.

The separately declared validation case supplies `k=3`, `a=[1,1,1]`, and
`peak=2`, with `q` still taken from the authentic receipt. These are validation
premises, not generated native metadata. They supply neither endpoint,
packet pair, receiver address, nor a repair gain. This case is outside the
historical enumerated M1 campaign (`k` from 4 through 6 and the layers cap 3).
Passing the generic original verifier therefore validates these new finite
certificates, not retrospective membership in the historical campaign.

## Admission criteria and bounded conclusion

A complete native example still requires an existing original operation that
binds the actual occurrence and native domain to the constructor, or an
equivalent consumer, and actually adopts an appropriate receiver consequence.
The old cap, incidence projection, M1 case dispatch, output direction and
full-state adoption must each have an explicit source producer or remain
labelled supplied/audit analysis.

This diagnostic may establish endpoint-free *conditional route construction*.
It does not establish a native invocation, restore an actual earlier history,
derive the input parent tree, certify every earlier structural quiet input, or
realize the fixed nine-dimensional coherent quantum quiet family. Failure of
this interface does not exclude another receipt consumer or another authentic
enclosing transition.
