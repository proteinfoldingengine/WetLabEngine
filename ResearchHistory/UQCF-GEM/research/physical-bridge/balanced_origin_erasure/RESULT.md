# Balanced complete modules erase their directed source (general theorem)

**Date:** 2026-12-05 America/Phoenix  
**Scope:** author-side analytical theorem for the *abstract complete-module family* specified by [CONTRACT.md](CONTRACT.md). Two prospective bounded enumeration cells passed. This extends the already known eight-label observation (Track B v42; PR #228), rather than claiming the underlying automorphism theorem as a new result of mathematics. **Independent scientific review pending.**

**Current program disposition:** native/source-aware receiver bridge **NOT_DERIVED**; physical dynamics **NOT_CLAIMED**; no new physical axiom adopted; `scientific_breakthrough=false`.

## 1. Objects and interpretation

Let V be a labeled set of 2n informational labels with integers h>=2, n>=h+1. For S subset V let C_h(S) be the collection of *all* h-element subsets of S. We forget storage order, group names and past states but retain the **entire unordered exact-hyperedge set**, not just pairwise co-occurrence.

Take an unordered partition {S,T} with |S|=n−1, |T|=n+1 and informational hypergraph

    H_before = C_h(S) union C_h(T).

The cardinality imbalance makes **T -> S** the only block direction that decreases the size gap by moving one label. This is an eligible *direction*, not a mechanism selecting a unique label within T. Choose a label v in T; the single-transfer/rebuild abstraction sets

    H_after = C_h(S union {v}) union C_h(T minus {v}).

The historical stock M5 noncyclic (3,5), h=3 example implements one instance, with a **supplied** group presentation, mode and invocation and an index-ordered mover. Nothing here generalizes the historical stock implementation beyond that case. The abstract reconstitution of full module cores is a model premise.

## 2. Theorem 1 — final-state symmetry erases mover and direction

**Statement.** In the family above,

    Aut(H_before) ~= S_(n−1) x S_(n+1),  order (n−1)!(n+1)!;
    Aut(H_after)  ~= (S_n x S_n) semidirect C_2, order 2(n!)².

The automorphism group of H_after acts transitively on V and contains an exchange of the two equal blocks. Consequently there is no deterministic relabeling-equivariant function of the final unordered hypergraph that returns (a) one specific moved label or (b) an ordered former source/recipient pair.

**Proof.** Form the 2-section graph of the h-uniform hypergraph: two vertices are adjacent iff they occur together in at least one h-edge. Since 2<=h<=n−1, a full C_h block of size n, n−1, or n+1 has complete 2-section and every edge is internal to one of the two groups. Thus the two blocks are exactly its connected components. An automorphism of H_before must preserve the unequal-sized components and may permute vertices freely within each; this gives S_(n−1) x S_(n+1). After balancing, the two components have size n, permitting independent S_n permutations and their exchange. Every such permutation preserves the complete cores and there are no further permutations. Any vertex of V is mapped to any other by an automorphism. A covariant unique-vertex selection would have to be fixed by all automorphisms of H_after, which is impossible. An oriented block selection is contradicted by the block exchange. QED.

**Important qualification:** this is an endpoint-only information theorem. A distinct physical state with an extra stored record could break the symmetry, and an ordered program could preserve a hidden call state. Neither record is part of the declared endpoint.

## 3. Theorem 2 — exactly 2n labeled one-transfer precursors, but a matched before/after pair identifies the mover

Fix the **labeled** final partition {A,B}, |A|=|B|=n. For each v in A, a valid preceding unequal partition is

    {A minus {v}, B union {v}};

for each v in B the preceding unequal partition is

    {B minus {v}, A union {v}}.

All 2n such preceding unordered complete-h-core hypergraphs are distinct, because their two 2-section component sizes identify the smaller group, and different removed v yield different smaller groups. Conversely, any one-label balancing predecessor must be of one of these forms. Thus there are **exactly 2n** possible labeled predecessors for this abstract one-transfer relationship.

If both before and after full hypergraphs are available with a *retained identity correspondence*, the unique initial (n−1)-block S is a subset of exactly one final n-block A. Then

    moved label = the unique element of A minus S.

This proves recoverability from a matched two-frame historical relation, **not** from the endpoint alone. Retaining the old frame and the across-frame correspondence is an additional memory/access premise unless an inherited native operation produces them. For eight labels the fixed endpoint has eight possible labeled predecessors; for six labels it has six.

Under an optional uniform distribution over those 2n predecessor possibilities, an external record identifying the full predecessor would require at least log2(2n) bits of information on average. This is a coding observation, not physical entropy/time.

## 4. Theorem 3 — one surviving old cross-block edge can break the source ambiguity, but it is SUPPLIED

Suppose v lies in the post-move receiving block A and originated in the old large group T. Retain one old h-edge

    E = {v} union Q,  Q subset T minus {v}, |Q|=h−1,

in addition to H_after, while leaving the rest of the balanced cores unchanged.

First, the two original n-blocks are intrinsically recoverable as the only n-vertex subsets spanning *all* of their own h-subsets. Any mixed n-set has at least two distinct mixed h-subsets (for h>=3 fix a cross pair, then choose h−2 of the remaining n−2>=h−1; for h=2 there are at least n−1 cross pairs). The augmented hypergraph contains exactly one mixed h-edge, E, so no mixed n-set is complete.

- **For h>=3**, E meets one recovered n-block in exactly one vertex (v) and the other in h−1>=2 vertices. This uniquely determines v and identifies its recipient block. The marked automorphism group has order (n−1)!(h−1)!(n−h+1)!, and fixes v.
- **For h=2**, E joins one vertex of each final component. Swapping the components also swaps the two endpoints; the mover still has a two-point orbit. The marked automorphism group has order 2[(n−1)!]².

The old edge E is **not retained by the unmodified M5 complete-module endpoint**. The theorem states a minimal structural counterexample to the endpoint no-go if a new history mark were permitted, NOT a native event, implemented reader, or adoption of an extra record axiom. For h>=3, one such mixed-edge marker suffices; zero cannot. Nothing asserts that it is the only possible minimal record type.

## 5. Exact prospective bounded verification

The preregistration preceded the executable comparison. `verify.py` uses only Python's standard library, imports neither historical M5 code nor any project certificate, enumerates all 6! and 8! label permutations in the registered cells, constructs all reverse predecessor hypergraphs, checks relabeling equivariance, and rejects incorrect owner/erased-marker claims.

| Declared cell | Initial module sizes | Final module sizes | Before Aut | After Aut | Labeled precursors | Aut with one old cross-edge | Mover orbit after marker |
|---|---|---|---:|---:|---:|---:|---:|
| n=3, h=2 | 2,4 | 3,3 | 48 | 72 | 6 | 8 | 2 |
| n=4, h=3 | 3,5 | 4,4 | 720 | 1,152 | 8 | 24 | 1 |

**Result:** both exact registered cells PASS. All permutations are assessed for these cells, not merely sampled. The unrestricted all-n assertions rest on the written proofs; this finite check is independent implementation evidence, not formal certification.

Files:
- `verify.py`: executable bounded check, local SHA-256 `8e327a019c564810e0224574a62949a3666b7746107f469203ba7f9e21555b99`, exact Git blob `a65cc1360330ba57de900b7e8155351c1547a754`.
- `expected.json`: exact local stdout, SHA-256 `b3eb25490e221e0a84420e8aebb880c90341ea7aca07375b727270224111ce60`, Git blob `c3e8098a99eda39bcb59f761e6aa29ae76bc892a`.
- Reproduce from this directory with `python -B verify.py | cmp - expected.json`.

Both local output blobs were read back from GitHub and confirmed against their local git-hash-object identifiers. No new code was executed in GitHub Actions, no repository-wide suite ran, and no independent agent verdict has yet been obtained for these new theorems.

## 6. Relation to the Genesis Pin and the actual 13-site custody test

The results diagnose **different** missing arrows:

1. **Noncyclic M5:** the complete module *before* balance has an internally identifiable larger-to-smaller direction; the balanced endpoint loses a record of the mover/source, under the unordered exact-hyperedge observation. A subsequent action cannot recover the past arrow from the symmetric endpoint alone.
2. **v16.53 original custody (PR #228):** the P1 original units can survive identical membership returns and travel onward, but the stock normalizer chooses actions from membership/presentation/planning state, not from those original tags. A retained original without a consumer is not enough.
3. **Classical/quantum junction:** neither test creates cross-owner quantum coherence or a physical chronology. The project-specific quantum no-go work remains separate.

The next constructive target is an **inherited** operation that preserves a source-distinguishing structural record during an actual interaction and then **uses that same record** in a receiver-owned decision. A hypothetical old-edge marker demonstrates a sufficient mathematical resource but does not supply its native generation or access.

## 7. Requested independent objections

1. Challenge the all-n 2-section/automorphism argument, especially boundary ranks h=2 and n=h+1.
2. Challenge the exact 2n predecessor count and distinguish it from the fixed-min-index donor choices of an actual M5 invocation.
3. Challenge uniqueness of the recovered two n-blocks after adding exactly one historical cross-edge, and the h=2 two-mover control.
4. Check the historical M5 code really replaces old exact mover-containing h-edges; do not silently treat full padding rows, canonicalization or caller state as a native history mark.
5. Test the possibility of an original *receiver-owned* record in inherited operations; do not promote a supplied marker, before/after pairing, or group presentation into a derived law.

**Disposition:** AUTHOR ANALYTICAL RESULT + bounded local checks. Independent review, pinned CI and scientific closeout are NOT completed; PR should remain DRAFT/UNMERGED.
