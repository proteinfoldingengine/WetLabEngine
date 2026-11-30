# Two natural P1 vacancy gates with retained stock writes

Date: 2026-11-30 (America/Phoenix).

Status: positive conditional operation-to-record-to-observable-distinction construction, with a donor-selection counterexample. This is a necessary-mathematics and source-identification advance, not a physical-grade identification, receiver-access result, or derived invocation law. Native bridge **NOT_DERIVED**.

## Consequential correction to the earlier trace

The accepted case-266 result at scientific commit `c0010d1` remains correct in its narrow form: the label-2 contraction

\[
\{0,1,5,6,8\}\longrightarrow\{0,5,6,8\}
\]

is followed by a stock consumer on the same logical label state. It does **not**, however, transmit that particular deletion to the later child-5 scan. The changed vertex is 1, while the worker reads

\[
V_5=\{5,6,7,8\}.
\]

Both supports restrict to \(\{5,6,8\}\) on \(V_5\). Suppressing that one deletion, conditional on reaching the same call, leaves the guard, write footprint and replacements unchanged. The earlier proof established provenance and post-contraction support consumption, not an observable distinction caused by that deletion.

## Exact inherited witness

Use historical v16.52 case 266:

\[
F=(T,T,L),\qquad k=3,\qquad q=(2,2,2),
\]

with compact mode and reversal. Preorder vertices are root 0; first ternary child 1 with leaves 2,3,4; second ternary child 5 with leaves 6,7,8; and final leaf 9.

The initial label supports are

\[
S_0=\{0,5,7\},\quad
S_1=\{0,1,3,9\},\quad
S_2=\{0,1,2,4,5,6,8\}.
\]

After the child-1 transport, the stock child-5 reversal uses the literal calls

1. `replace_role(0,1)`,
2. `replace_role(2,0)`,
3. `replace_role(1,2)`.

The full original path contains 20 primitive edits and is accepted by the independent stock verifier with profiles only \((2,2,2)\) and \((1,2,2)\).

## Vacancy gate A: label 0 enables the next 2-to-0 transfer

The first child-5 call adds label 1 at vertices 5 and 7, then removes label 0 in reverse order 7,5. Immediately before and after the last removal:

\[
X_0=\{0,1,2,4,5\}
\longrightarrow
Y_0=\{0,1,2,4\}.
\]

Vertex 5 is a leaf of the prefix-closed support \(X_0\), because its only label-0 descendant 7 has already been removed. This is a literal legal P1 leaf contraction. Across these adjacent actual states:

- all label-1 and label-2 supports are identical;
- the descendant holdings at 6,7,8 are identical, namely \(\{2\},\{1\},\{2\}\);
- only the label-0 membership at vertex 5 changes;
- \(X_0\cap V_5=\{5\}\), while \(Y_0\cap V_5=\varnothing\).

The next literal caller invokes `replace_role(2,0)` on child 5 with the same call arguments.

- On the actual predecessor \(X_0\), the inherited destination-occupancy guard sees label 0 at vertex 5, raises `role destination occupied`, and emits zero edits.
- On the actual boundary state \(Y_0\), the guard passes. The routine reads label 2 at \(\{5,6,8\}\), adds label 0 at those three vertices, then removes label 2 in reverse order, emitting the complete six-edit stock transfer.

The new label 0 at leaves 6 and 8 persists through outer return. The rejecting arm is an isolated invocation of the same inherited helper on a genuine adjacent predecessor; it is not claimed to be a second canonical full execution.

## Vacancy gate B: label 2 enables the next 1-to-2 transfer

During the six-edit transfer just enabled by gate A, the final removal contracts

\[
X_2=\{0,5\}
\longrightarrow
Y_2=\{0\}.
\]

Vertex 5 is again a leaf of the current prefix-closed label support. Across these adjacent actual states:

- all label-0 and label-1 supports are identical;
- descendant holdings at 6,7,8 are identical, namely \(\{0\},\{1\},\{0\}\);
- only label-2 membership at vertex 5 changes.

The next literal caller invokes `replace_role(1,2)` on child 5.

- On \(X_2\), the destination-occupancy guard sees label 2 at vertex 5, refuses before any write and emits zero edits.
- On \(Y_2\), the guard passes, reads label 1 at \(\{5,7\}\), and emits the complete four-edit stock transfer.

Leaf 7 holds label 1 on both sides of the contraction and retains the newly written label 2 at outer return. Both gate-A and gate-B predecessor/boundary states have the same profile \((1,2,2)\), so the profile itself does not distinguish either event.

## P1 and the observable mathematical distinction

For the accepted incidence grade

\[
m_Z=P_{TZ}\mathbf 1_T,
\]

strict positivity gives \(\operatorname{supp}(m_Z)=Z\), and each legal leaf contraction gives

\[
m_Y=P_{XY}m_X.
\]

The inherited guard uses the destination support, not numerical fiber multiplicities:

\[
G_d(Z;V_5)=
\mathbf 1\!\left[\operatorname{supp}(m_Z)\cap V_5=\varnothing\right].
\]

For gate A, \(G_0(X_0;V_5)=0\) and \(G_0(Y_0;V_5)=1\). For gate B, \(G_2(X_2;V_5)=0\) and \(G_2(Y_2;V_5)=1\). Thus each actual P1 contraction changes the next inherited call's executability and yields a retained descendant write on the accepted path. This is an observable distinction in the inherited mathematical operation. It is not yet a physical observation or observer query.

## Donor-selection counterexample

The two gates constrain sequencing **after an opening donor has been chosen**. They do not derive that choice.

At the common start of the child-5 reversal, the roles are label 2 and label 0, while spare label 1 is vacant. From the identical complete state:

- the original normalizer performs \(0\to1,2\to0,1\to2\), requiring 14 child-5 edits and 20 edits overall;
- an alternative literal-helper sequence performs \(2\to1,0\to2,1\to0\), requiring 16 child-5 edits and 22 edits overall.

Both sequences:

- use only the inherited `replace_role` primitive;
- preserve fixed root, prefix closure and nonempty supports;
- have total profile excursion at most one;
- reach the identical complete indexed canonical endpoint;
- agree through the first child-5 addition of label 1 at vertex 5.

They diverge on the next primitive: the original adds label 1 at leaf 7, while the alternative adds it at leaf 6. The alternative ordering is a rejecting control supplied for analysis; it is not an output of the unmodified normalizer and no independent cost law is claimed.

Therefore the current informational state and canonical endpoint do not select the opening donor. The unmodified normalizer's fixed iteration order supplies that choice. Vacancy then forces the downstream transfers within the selected ordering.

## Credit and remaining assumptions

- **Necessary mathematics:** two literal P1 leaf contractions change the inherited destination-vacancy guard and thereby the existence of retained stock writes.
- **Source identification:** both contractions, both passing calls and the retained leaves occur naturally in one original archived, verifier-accepted path.
- **Consequential correction:** the earlier vertex-1 deletion is outside the later read footprint and cannot be credited as delivery of that particular change.
- **Verification:** exact deterministic reconstruction checks the 20-edit original path, both adjacent-state guards, retained leaves, the 22-edit counterexample, identical endpoints and unit-excursion scope. Independent whole-argument review and publication audit are required before acceptance.
- **Still SUPPLIED:** selection or initiation of the opening donor/call order; identification of the software support grade as a physical L6/native record; typing either membership removal as the accepted atemporal measurement event; ambient reference; physical ownership/access; preparability and complete blindness; an observer readout or probability law.

No PN/Bl/Side premise, receiver-delivery closure, broad C3/C4-C6, physical origin, milestone or default-branch merge is claimed.
