# Three uncolored current edges can identify the incoming source: sharp access certificate

Date: **2026-12-05 (America/Phoenix)**. Status: **author-side exact mathematical theorem**, with preregistered independent permutation census and original historical parity/legality controls **all reproduced successfully** in [scoped Actions run 47600054255](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47600054255). Downloaded evidence was independently SHA-256 checked and read back in [CI_READBACK_47600054255.md](CI_READBACK_47600054255.md). Independent whole-argument scientific review remains pending. [Prospective contract](MINIMAL_ACCESS_CONTRACT.md). This extends [PR #229](https://github.com/proteinfoldingengine/WetLabEngine/pull/229), not a physical-world discovery. No extra reader or launch law is adopted.

## 1. Motivation and exact operational scope

The earlier [receiver-redundancy theorem](RECEIVER_REDUNDANCY_RESULT.md) proves that an incoming mover can be identified from the **entire** current positive hypergraph C_h(S) union {E} if the original receiver contains |S|>=h+1 labels. Yet the original M5 (4,6),h=3 worker still writes its first new receiving-star triple in an old **donor row slot**, and does not autonomously make it receiver-owned.

The present question is sharper:

> What is the *smallest uncolored unordered set of exact-h current relations* that could uniquely identify v, if a native receiver actually had access to those relations?

The readout is *only* an unordered hyperedge subset and its own incident label support. We do not supply an old/new edge tag, mover name, frame index, old partition, or any invisible label outside that support. The construction is conditional on one new edge existing, as in the historical worker. It is **not** a statement that these edges are accessible to a physical receiver.

## 2. Sharp theorem — minimum number of current relations

Let h>=2, S be a set of h+1 original labels, v not in S, P an (h−1)-subset of S. Let the new edge be E=P union {v}. The old unmodified complete receiving module contains C_h(S), the h-subsets of S.

For an uncolored observer given E and an arbitrary chosen subset B of the old exact-h edges C_h(S), define the currently visible uncolored hypergraph H(B)=B union {E}, with visible vertex set the union of these edges.

**Theorem M (minimum unmarked source certificate).**

- For h>=3, the minimum is **two old edges plus E**, or **three current exact-h edges in total**.
- For h=2, the minimum is **three old edges plus E**, or **four current exact-2 edges in total**.
- With exactly two old edges when h>=3, there are precisely C(h−1,2) successful unordered old-edge pairs among the C(h+1,2) choices.
- The selected source is intrinsic: every automorphism of the visible uncolored current hypergraph fixes v, so this conclusion is relabeling-equivariant.

**Proof (lower bound).** With only E, all its h incident vertices are interchangeable. With one distinct old h-edge A and E, the two edges have equal cardinality. An automorphism can swap A and E, exchanging their equally sized exclusive vertex sets, in particular mapping v in E\A to some old-only vertex of A\E. Thus two current edges never identify v.

**Proof (two old edges classification).** Because |S|=h+1, all old exact h-edges have the form A_a=S\{a}, for a in S. Choose two, A_a,A_b with a!=b. Set U=S union {v} and let {c,d}=S\P. Complement every h-edge in U. The three unordered hyperedges now correspond equivariantly to the three edges of an ordinary graph:

    {v,a},  {v,b},  {c,d}.

If a,b are both in P (equivalently {a,b} disjoint {c,d}), this complement graph consists of a path of length two centered at v and a separate single edge (plus possible isolated vertices). Its unique degree-two vertex is v; all automorphisms fix it. Equivalently, in the original h-hypergraph the new source v is its sole degree-one vertex, because the original vertices occur at least twice.

If precisely one of a,b is in {c,d}, the complement graph is a path of length three and its reflection moves v to a different vertex. If {a,b}={c,d}, the graph is a triangle and its automorphism group moves v. Thus **exactly** the pairs {a,b} subset P succeed, numbering C(h−1,2), and one such pair exists iff h>=3.

For h=2, |P|=1, so no two-old-edge witness succeeds. Taking all three old edges C_2(S) produces a triangle on S and adding the pendant E makes v the unique degree-one vertex. Thus h=2 requires four current edges. QED.

Note the complement graph is only a **mathematical proof technique** for an actually available edge set; constructing it in a newly installed receiver operation would itself be a supplied reader, not an inherited M5 consumer.

## 3. Concrete first-receipt certificate: the original (4,6),h=3 M5 system

Let S={0,1,2,3}, v=4, E={0,1,4}, P={0,1}. Two old receiving-core triples:

    A_0=S\{0}={1,2,3},
    A_1=S\{1}={0,2,3}

together with E={0,1,4} give the entire *minimal* uncolored current witness. Degrees are:

    deg(0)=deg(1)=deg(2)=deg(3)=2; deg(4)=1.

Thus a source is recoverable from only three current exact triples, not the five edges of the complete initial receiver-plus-first-new-edge projection.

Under the already verified original M5 (4,6) historical representation, the first new triple E is written at a **donor's originally held storage slot**, while A_0 and A_1 are initially complete-receiver-core rows. Hence the smallest *additional positive relation* a receiver would need is **one new cross-module edge**, plus two already present relations. This counts mathematical data accessibility, **not** an earned native receiver-owned interface. The exact original stock slot indices are **receiver old slots 3 and 2, donor incoming slot 4**, and the unchanged historical independent verifier returned an empty error list. [minimal_access_stock.py](minimal_access_stock.py) and [Actions run 47600054255](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47600054255) provide complete checked evidence.

## 4. Preregistered exact enumeration and adverse controls

[MINIMAL_ACCESS_CONTRACT.md](MINIMAL_ACCESS_CONTRACT.md) was committed before executing new checks. [minimal_access_verify.py](minimal_access_verify.py) is a standalone standard-library verifier importing none of M5 or PR #229's old orbit implementation. It:

- Enumerates every subset of the old complete h-core, for h=2,3,4,5;
- Enumerates *every permutation of the currently visible support* of the chosen uncolored edges, not a prepared source-labeled universe;
- Calculates source orbits and automorphism groups directly from preservation of the entire current hyperedge set;
- Checks the exact minimality, counterexamples, and nontrivial simultaneous relabeling covariance.

All four declared exact cells PASS locally; source and [expected byte-exact JSON](minimal_access_expected.json) have been committed. Enumeration reports 0 successful one-old-edge cases in every cell. With exactly two old edges the successful counts are 0,1,3,6 for h=2,3,4,5, matching C(h−1,2). For h=2, the unique three-old-edge case succeeds. For h>=3, no 2-edge (one old plus one new) witness succeeds.

This is **finite numerical checking supporting a written all-h proof**, not a claim that a finite test alone proves universality or establishes physical science.

## 5. Correctly scoped response to Track A v43's delete-before-add objection

[Track A v43](https://github.com/proteinfoldingengine/WetLabEngine/blob/7a232cddf3892804166e8a0fabb952059f85ed50/ResearchHistory/UQCF-GEM/research/physical-bridge/loop-results/2026-12-05_1748_trackA_v43_RESULT.md) notes that a *triple-level* endpoint-equivalent path can delete all old mover triples before adding the receiving triples and therefore contain no intermediate whole-table source locator.

That example is useful as a **map-versus-history** warning, but it is not automatically an admissible *primitive M5 execution*. The original source rows have cardinality exactly h, and the inherited primitive verifier requires every row to stay at or above floor h. Therefore the **first edit on a tight old row cannot be a deletion**: it would make that row size h−1 and violate the width guard. This limited impossibility follows directly from cardinality, not from the stock `Path.replace` order.

It is nevertheless not proved that the full stock sequence (all additions first on one row, complete that row, then move to the next row) is the **only** admissible global schedule. An add-delete-add-delete interleaving *within* one row preserves floor h and reaches the same first complete new edge. A more elaborate schedule that partially edits several rows before completing any could avoid some transient states; the present theorem does not exclude it. The original-source tests now **PASS**: the one-step delete-first fault is rejected with the exact `width floor` error (row size 3 -> 2). The supplied add-delete-add-delete first-row alternative has **zero** errors from the inherited primitive width and hitting-number guards, and its first completed triple table is identical to the stock first completed replacement, including the overlap source locator {3}. The alternative is not an original prescribed stock continuation; no broad multirow schedule theorem follows. See [CI_READBACK_47600054255.md](CI_READBACK_47600054255.md).

This is a **narrow correction**, not a claim that the primitive operation order has been derived.

## 6. Needed next native source-to-receiver result

After this theorem, the smallest operational question is much more concrete: can an inherited receiver obtain **one** donor-written new edge and compare it with **two** of its own old complete-core edges, without installing a diagnostic reader or an external route? More strongly, can it feed the resulting unique source label into an inherited operation before endpoint symmetry erases it?

If an inherited worker genuinely performs this access and consumption, it may close an information-to-interaction component. If not, a precise state/access boundary has been identified. **No new physical axiom or actor selector is adopted here.**

Status: AUTHOR-SIDE DERIVATION + preregistered exact bounded CI + original historical legality/verifier PASS and artifact readback. **Independent whole-argument science review remains PENDING.** The draft PR stays unmerged. Native bridge **NOT_DERIVED**; no quantum witness or spacetime/geometry derivation is claimed.
