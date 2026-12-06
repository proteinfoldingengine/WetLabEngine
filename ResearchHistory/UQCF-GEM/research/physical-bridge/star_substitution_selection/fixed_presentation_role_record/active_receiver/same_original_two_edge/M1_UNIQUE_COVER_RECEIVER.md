# M1: one remote row forces a different packet pair at the same pairwise geometry

**Scope:** analytical result and exploratory archived replay, not a registered campaign or a physical interaction. We extend the M7 offered-edit comparison by letting an existing producer compute the operation's pair and place its writes. The call, floor and hitting band are still supplied.

Use the six indexed width-three supports below. R is the observer of its own holdings, not an argument selecting a destination.

| Row | Arm A | Arm B |
|---|---|---|
| R | 012 | 012 |
| S | 034 | 034 |
| T | 145 | 145 |
| U | 126 | 126 |
| V | 013 | 013 |
| W | 056 | 235 |

The full indexed pairwise intersection matrix is identical, including row sizes. The only changed row W intersects each unchanged row in exactly one member in both arms. Both use exactly labels 0–6. No row/label isomorphism is possible: column size multisets are (2,2,2,2,2,4,4) and (1,2,2,3,3,3,4).

Among the unchanged rows, S and T share just 4; if a covering pair uses 4 then the other member must hit R,U,V, whose common member is 1. Without 4, the pair chooses one of 0,3 from S and one of 1,5 from T. Checking R,U,V leaves only (0,1) and (1,3). Those three candidates are exhaustive; no singleton hits the common rows. W_A intersects only (0,1), W_B only (1,3), so the full tables have unique minimum covers, respectively. Removing W allows all three pairs; the W contrast is needed.

## What the unchanged code constructs

Pinned v16.54 producer `packet_family(kind=layers)` runs two legs from the provided rank-two seed to q=1. Its first leg selects the first permutation of the minimum cover and the second leg selects the last. For a two-element cover {x,y}, the legs copy x onto **every old y-holder** or y onto **every old x-holder**, respectively, each reducing the hitting number to one (everyone then holds the copied label). R is neither passed to the producer nor named as its target. The legs thus determine an unordered pair of receiver endpoint supports independently of numerical priority. The code reverses one leg, joins them, and applies `clip`, which preserves endpoints because they are already below the peak; it can add transient edits.

- A: R already has both 0 and 1; both packet endpoints leave R at 012.
- B: R holds 1 but not 3; exactly one endpoint adds 3, so every completed stock path connects 012 and 0123 in some order. Its own holdings carry that distinction. This does not require a separate receiver readout, but no subsequent native operation consuming the distinction is shown.

Reproduction uses the unmodified original producer and full stock verifier, with a separate direct subset search for the cover and an endpoint oracle using the analytic result. Every consistent label bijection is tested in both arms. The analytical invariant is **endpoint activity**, not invariance of chronological direction, first edit, intermediate local state, or entire path. The replay includes adverse example rank map (0,2,3,4,5,1,6) in B: the clipped path transiently adds semantic label 5 at R before its terminal semantic label 3. Numeric priority puts the enriched endpoint first in exactly half the B presentations. Erasing the B reference receiver endpoint edit fails the stock verifier.

For the displayed row order, a stronger label-specific statement holds: semantic 3 never appears at R anywhere in A, and necessarily appears in B. In A the only raw rank-two frames are the seed and the first midpoint of each leg. Their complete minimum-cover lists are respectively (01), (01,02,06) after adding 0 to T, and (01,15,16) after adding 1 to S. No shadow can write 3 there, and the union-join adds only labels held at a corresponding endpoint row. B has 3 at an endpoint. This stronger full-path claim does depend on row order: in A order R,W,T,U,V,S with rank map (2,3,4,0,1,5,6), the shadow transiently adds semantic 3 at R, then removes it. The unordered endpoint distinction survives that control and the endpoint proof does not use row priority.

The `layers` invocation, q=1, peak=2, full seed and presentational ordering are supplied. These are prepared cases outside the registered M1 producer grid (q=3 and singleton anchors in the original grid). The two preparations change one remote row, not an observed native W event. No source-specific ownership of the newly held label is proven (other rows already hold 3); no local trigger, physical routing, or intrinsic direction is proven. This shows that the archived software can derive **which cover pair participates and whether that generated path must change R**, at fixed initial pairwise geometry and identical seed at R, beyond rejecting an edit someone proposed.
