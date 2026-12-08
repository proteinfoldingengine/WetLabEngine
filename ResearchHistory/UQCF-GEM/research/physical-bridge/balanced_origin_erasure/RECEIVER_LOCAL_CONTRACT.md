# Prospective receiver-only provenance distinguishability test

Date: 2026-12-05 America/Phoenix. Follows PR #229 transient-source theorem and the independently reviewed original M5 noncyclic (3,5), h=3 result. The first-complete-row whole-table source witness is already known; the **receiver-local inference** below has not been numerically adjudicated for this protocol.

## Question

The complete M5 intermediate unordered table identifies mover v uniquely for h>=3. Does that guarantee a receiver can identify v from the exact h-hyperedges it could see *inside the receiving module*, even if we generously grant every current positive edge there, rather than just actually receiver-owned stored rows?

## Frozen structural family

- h>=2. The original small complete module S has exactly h labels; old large complete module T has h+2 labels; total 2h+2. These are initially disjoint and the balancing direction is T→S. Mover v is an arbitrarily chosen member of T (in the actual stock example h=3, S={0,1,2}, v=3).
- Let U=S∪{v}, |U|=h+1. First-stage receiving exact-h rows in the *uncolored* current hypergraph are the one existing edge S and k of the h new star edges `U\{s_j}` for k=1,...,h, where s_j are distinct labels of S. No edge is tagged as old/new, and no global source/donor row is visible.
- This is an **analytical generously granted receiver-local observation**, not a native ownership/read contract. In the actual historical M5, newly written triples remain in old donor storage slots. We are deliberately giving the receiver *more* than the stock local storage trace.
- Other labels outside U are not given as identifiable references. For k>=1 the union of local visible edges is U and is recoverable from that view itself.

## Prospectively registered predictions

P1. For each k=1,...,h the receiver-local edge family is exactly
`R_k={U\{x}:x∈{v,s_1,...,s_k}}`.
Its automorphism group acting on U is `S_(k+1) × S_(h-k)`, order `(k+1)! (h-k)!`. The orbit of mover v has size **k+1**. Thus v is never uniquely receiver-identifiable from the uncolored local h-edges, even though it is globally identifiable in the whole-table after the first replacement.

P2. For the exact historical M5 (3,5),h=3 family, the k=1,2,3 receiver-only mover orbits are respectively **2,3,4** labels, with automorphism sizes **4,6,24**. At k=1 the full-table mover orbit is 1 (already known); no contradiction because the two permitted observation algebras differ.

P3. A supplied tag distinguishing the one original old receiving edge S makes v identifiable as the unique member of U\S at each k. This is a conditional marker control, **not** an actual stock persisted record or adopted native axiom. Without that prior edge mark, forgetting the tag must restore the k+1 ambiguity.

P4. Exhaustively enumerate the full permutation groups for h=2..5 and each k=1..h. Reject an inaccurate orbit or group-size claim. Check permutation covariance under relabeling, edge-set restoration after forgetting any diagnostic tag, and explicit h=2 boundary. Test at least one source-label relabeling that maps the uncolored receiver-positive state onto itself while moving v.

P5. In the pinned original M5 (3,5) fixture, check actual row **slot** ownership: all three newly written star triples use source-group old slots, not rows initially belonging to the receiving S. Historical source blobs must remain pinned; a decoder analyzing a granted receiver projection is not proof the original worker itself performs that read.

## Verification and rejection conditions

- Freeze this registration before the numerical verifier is written/executed.
- Implement standard-library exact set enumeration, independent of stock producer and of the previous source-orbit checker; do not reuse predicted group formula to compute actual automorphism group.
- Keep and publish the actual failed attempts if any, the exact deterministic output, all tests, and an independent original stock-slot comparison if available. Declared scope is abstract local subhypergraph; physical access remains UNSUPPLIED.
- No new physical clock, read primitive, topology, quantum interference, origin-grade or intrinsic actor selector is claimed.
- Any proof must distinguish receiver-local **view** (hypothetical) from actually receiver-owned stored data (the stock fixture).
- Independent mathematical review needed before promotion; keep PR draft/unmerged.

Status: **PREREGISTRATION ONLY**. Native receiver provenance access NOT_DERIVED, scientific_breakthrough=false.
