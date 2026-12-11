# Independent source review: event identity and live adoption

Scope: receipt-packet-handoff preregistration
`254bc28d54d5913bb3c35545c6708d0ea477841a`.
Reviewer: separately assigned same-model source-audit agent. This is not an
external Gemini acceptance and does not promote the native bridge.

## Main assessment

The M1/layers construction is a meaningful inherited conditional producer. It
computes both endpoints from the adopted root projection and the supplied cap.
The direct `clip([A,Z],q)` refusal therefore must not be used to deny this
enclosing construction. Its new limitation is stronger and more specific:
**the returned cap-preserving route describes a different full transition
history from the actual accepted loss.**

## 1. The original and compensated losses have distinct receipts

Use the fixed six-vertex tree `p=(-1,0,0,0,1,1)` and indexed bit-mask views:

- A = `[1,23,47]`.
- Z = `[1,23,43]`.
- B = `[1,31,47]`.
- E = `[1,31,43]`.

The actual v16.26 occurrence is A→Z: view 2 loses vertex 2. The only root-child
cover of size one before this event is view 2. After the loss, view 1 covers
children {1,2}, and view 2 covers {1,3}; two views are needed. The original
receipt therefore has root cover 1→2 and `trigger=true`.

The derived compensation is the gain of vertex 3 by view 1, giving A→B.
The following loss B→E has the same source index, lost vertex and local
source membership change (47→43). But view 1 now covers all three root
children both before and after that loss. Its original receipt therefore has
root cover 1→1 and `trigger=false`. Full `before` and `after` differ as well.

Consequently, the uncompensated and compensated receipt objects cannot be
identified. A record containing `(source index, lost vertex)` is not the same
object as an authenticated full occurrence receipt.

This conclusion follows directly from the v16.26 `atomic` receipt fields and
the two cover calculations. It does not depend on source traversal order.
The primary and algorithmically independent replay should compare the entire
returned receipts, not only those two local event fields or `delta_h`.

## 2. Two event contracts must be kept separate

If the accepted occurrence means the already realized full transition A→Z,
the returned A→B→E route does not replay that occurrence. It replaces it with
a different global pre-state at the point of the source loss. Claiming that
the compensation occurred before the accepted receipt would require changing
the authenticated history.

If the allowed input is instead a pending request to remove vertex 2 from
view 2, an original enclosing transition could in principle execute A→B→E
while preserving that local request. That is a legitimate separate contract.
It requires a source-native enclosing operation that accepts and retains the
pending request, derives the compensation, and actually performs both steps.
No such wrapper is identified in the inspected call chain.

The audit should not ban enclosing transitions. It should require the
existing source to establish that event association, rather than infer it
from equality of the local loss labels after changing the full state.

## 3. Rooting the path is not current-state adoption

When the accepted current state is Z and old cap is one, no state in a
successful cap-one M1/layers output equals Z, whose cover is two. This follows
from `clip`'s termination condition. Selecting the output endpoint E may
suggest the valid live gain Z→E, but the output route does not execute that
gain from Z, and the original M1 consumer does not make that endpoint choice.

The authentic receipt can distinguish the old endpoint A from E in the
reported fixture. That is enough information for a new adapter to choose an
orientation. The inspected original code does not perform this comparison.
Report information sufficiency and native productive use separately.

## 4. Verification and control recommendations

The frozen replay should preserve raw original producer output before any
diagnostic reversal. All six relabelings should be compared as complete
canonical records, with their declared native orientation. Complete identity
and record checks should reject missing or duplicated arms, substituted
receipts, false orientation claims, and changes to the output path.

The unchanged v16.54 verifier can check a complete identity with explicit
palette, floor and peak metadata; the abbreviated identity in the thread
does not carry all required verifier fields. Label the new domain and cap
values as outside the original M1 campaign enumeration.

The live-adoption negative control should retain A→Z exactly. An audit-level
proposal Z→E is informative only if labelled a new diagnostic composition.
It must not be silently attributed to `produce` or `factor`.

## Verdict on source-level qualification

`CONDITIONAL_ROUTE_PRODUCER_CONFIRMED_BY_SOURCE`.
`NATIVE_RECEIPT_DISPATCH_NOT_FOUND_IN_INSPECTED_SUBTREE`.
`FULL_EVENT_PRESERVING_ADOPTION_NOT_DERIVED`.

The source-level conclusion is bounded to the fifteen original v16.54 Python
files and the imported clearance binding. It is not an archive-wide no-go.
