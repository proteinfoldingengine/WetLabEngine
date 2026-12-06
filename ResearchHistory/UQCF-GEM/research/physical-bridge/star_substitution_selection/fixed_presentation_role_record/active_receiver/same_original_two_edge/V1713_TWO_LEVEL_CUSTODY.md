# The archived V1713 driver itself carries the first returned patch into the next merge

The [two-cut result](V1713_P1_TWO_CUT_WITNESS_REVIEW.md) supplied one patch already containing both labelled source amounts. Here the two source operands enter **separate first-level blocks**, use the **same numeric coordinate positions**, and are never assembled externally into a combined patch. The original V1713 loop forwards its own returned first effective patch into the next merge. The complete final patch distinguishes the two amounts globally at fixed block layout. It is not a binding of V1713 to either P1 cut.

## Same stock losses, separate operands

In the unchanged verified 95/47 v16.53 membership path, cut 4 removes role 0's leaf 4 and cut 11 removes role 1's leaf 3, both under parent 1. Use the same positive-total P1 grade family (1−x−y)e_1+x e_4+y e_3. With inherited projections on losses and blank gains, before the first cut the two donor coefficients (parent, doomed leaf) are (1−x,x), and before the second they are (1−y,y). The other nonzero source amount has already contributed to the donor's parent by the relevant time. The replay extracts these pairs from the actual donor's chart in the previously pinned overlay; it does not observe them in original grade-free v16.53 state. After the relevant cut the corresponding coarse donor record is (1,0), taking zero as the omitted leaf coefficient. The later cut's record by itself cannot reconstruct x.

For both source pairs use the *same* six-dimensional numeric encoding b(a)=(1−a)e_0+a e_j, with parent at 0 and any j distinct from 0. Use the original V1713 g=17/100 and the same all-ones left reference 1 in both first-level blocks. Give the original loop these four prepared patches [1,b(x),1,b(y)]. The caller supplied the encoding, the source-to-block assignments, the reference patches and all four input arrays at initialization. Relative progression here is the order of original loop operations, not physical time. Both input records are preloaded to replay the archive; the historical driver is not shown to wait for cut 11 or read either cut.

## Exact global distinction in the full patch, without different numeric slots

Write s=g², P for the archived unit cyclic shift, K_q(b)=q⊙Pb−b⊙Pq and C(q,b)=q+sK_q(b), the original reduced merge. First-level output is A+xB and A+yB with

    A = 1 + s(P−I)e_0,
    B = s(P−I)(e_j−e_0).

At the next archive iteration the two effective patches are merged. K is bilinear and skew under exchange, so K_A(A)=K_B(B)=0 and

    Z(x,y) = C(A+xB,A+yB) = A+xB+s(y−x)K_A(B).

The interaction does not vanish: K_A(B) is independent of B for every relative cyclic placement. A two-row coefficient matrix for the linear dependence on (x,y) has the following exact minors:

| j | output rows | determinant |
|---:|---|---|
| 1 | 0,3 | s³ |
| 2 | 0,1 | s³ |
| 3 | 0,1 | s³ |
| 4 | 0,2 | −s³ |
| 5 | 0,2 | −2s³ |

These are polynomial identities, verified symbolically via an independent expansion of archived merge indexing. They hold for every g≠0 in exact arithmetic. Rotating both numeric positions rotates the given rows and output. Consequently, at any one fixed declared layout the **full final patch** distinguishes all (x,y) exactly, including (1/2,1/4) and (1/4,1/2), and the displayed two coordinates suffice algebraically. This does not say that the two output rows are a native observer, the original printed shape medians recover the amounts, or a receiver ignorant of the layout can decode a universal absolute provenance. It avoids the previous local-metric inverse and does not need distinct coordinate slots for the two source events: the two ordered reduction blocks supply that distinction. Exchanging the event-to-block assignment and the two values simultaneously still leaves the original input list identical.

## The first effective patch really is used next

The replay executes the actual pinned archival `while len(states)>=2` body on the four prepared inputs, sinks its print output and traces the original calls without changing their numerical results. It runs 4→2→1, with the normal six per-patch diagnostic calls. The exact first returned list object is the second call's input; even the first effective patch object is read by the normal diagnostic and then used by the next stock `rg_step`. The final patch remains in the loop's state list; the original loop does not print that full final patch. This is an automatic live program handoff, not a new mailbox or a later observer manually assembling two scalar values.

Separately, for 75 exact rational preparations covering all five relative slot choices, replace **only** the first returned effective patch, by the one the archive would have produced on its actual ordinary post-cut-4 donor encoding (1,0). Keep the later block fixed and replay the same second merge. Its final patch recovers exactly (0,y). Replacing both source inputs by actual post-cut donor grades recovers (0,0). Those interventions happen in the analysis only. They show which earlier live input matters; they do not establish that the actual stock P1 cut writes anything into an archive patch.

**Boundary.** An original archive operation consumes its own prior value-bearing output without an added relay between reduction levels. Two inputs can share one numeric coordinate convention. The remaining supplied step is mapping the two P1 event-bound original values into the correct initial **blocks** and committing those operands in an actual interaction. The standard grade-free worker, original event certificates and unchanged V1713 input generator do not provide that mapping, native arrival, ownership or physical geometry. No broader origin, clock or force claim is made.

[Prior two-cut witness](V1713_P1_TWO_CUT_WITNESS_REVIEW.md) · [Exact replay](v1713_two_level_custody.py) · [Independent challenge request](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7465328006)
