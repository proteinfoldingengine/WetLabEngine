# Receiver-local source-blindness theorem at a transient globally identifiable move

**Date:** 2026-12-05 America/Phoenix. **Status:** AUTHOR-SIDE GENERAL FINITE-COMBINATORIAL PROOF with preregistered exact permutation tests. The Python verifier passed locally, and its exact source/output bytes are committed on draft PR #229. Independent mathematical/whole-argument review and GitHub CI closeout must be distinguished from these author checks. Native bridge **NOT_DERIVED**; no new physical axiom; scientific_breakthrough=false.

## 1. The overlooked distinction

The prior [transient result](TRANSIENT_RESULT.md) proves that, after the FIRST actual M5-style source-containing row is rewritten, the complete uncolored h-hypergraph has two (h−1)-overlap components with supports intersecting at precisely the mover v. In the historical h=3,(3,5) example, the full table's mover orbit drops from five initial candidates to a singleton at frame 4.

**That positive whole-table result does not imply a receiver-local source read.** This paper proves the strongest natural uncolored receiving-module view still cannot identify v for the minimal complete receiving module. The original implementation stores new triples in old donor slots and has not established even that generously granted receiver access.

## 2. Scope and theorem

Fix h>=2, a small receiving module S with |S|=h and a larger initially disjoint donor module T with |T|=h+2. After selecting a mover v in T, put U=S union {v}, |U|=h+1. For k=1,...,h, let s_1,...,s_k be distinct elements of S. Give the receiver the entire **uncolored positive h-edge family** it could associate with its eventual module, ignoring original donor storage location:

    R_k = {S} union { U minus {s_j} : 1<=j<=k }.

The original S is the h-edge U minus {v}; therefore

    R_k = { U minus {x} : x in A_k },
    A_k = {v,s_1,...,s_k},  |A_k|=k+1.

For k>=1, the union of edges in R_k is all of U, so the reader need not be separately supplied a named U.

**Theorem R (receiver-local source orbit).** The full automorphism group of the uncolored R_k, acting on its own visible label support U, is

    Aut(R_k) ~= Sym(A_k) x Sym(U minus A_k)
             ~= S_(k+1) x S_(h-k).

It has order (k+1)!(h-k)!, and the candidate mover v has orbit exactly A_k, of cardinality k+1. Consequently **no deterministic relabeling-equivariant rule of receiver-local uncolored h-edges selects v uniquely** at any completed receiving-star frame k>=1.

**Proof.** Every local edge has cardinality h=|U|−1 and is the complement in U of a unique missing vertex. The complement map x -> U\{x} is equivariant and injective. Thus a permutation of U preserves R_k if and only if it preserves the set A_k of omitted vertices. The entire stabilizer consists of independent permutations of A_k and its complement. Since v belongs to A_k and all of A_k is permutable, v has orbit A_k. For k>=1 that orbit has size at least 2. QED.

This uses the entire uncolored receiver-local edge family, not a coarse statistic. It is an exact algebraic obstruction under a stated observation restriction, not a claim about every possible physical receiver algebra or an independent quantum theory.

## 3. The historical (3,5), h=3 case

| Completed new triples k | Uncolored receiver edges | Aut order | Mover orbit size |
|---|---|---:|---:|
| 1 | 2 | 4 | 2 |
| 2 | 3 | 6 | 3 |
| 3 | 4 (all triples on 4 labels) | 24 | 4 |

At first completion (frame 4), the **global** whole-table mover orbit is one, while the **generously granted local** receiving-module orbit is two. The global witness depends on simultaneously observing the donor-side exact rows. These two claims are compatible, because their observation domains differ.

In the archived stock M5 record, the three new receiving-star triples are actually written to storage slots selected from old source-containing rows (original donation), not newly owned by the original receiving row. Even granting those triples as receiver-visible is a hypothetical upper bound on access.

## 4. Supplied marker control and minimal missing interface

If one original receiving h-edge S is distinguished by a persistent old/new marker, then v is uniquely U\S. In the marked symmetry subgroup Aut(R_k,S), v is fixed. Removing that marker restores the full orbit of k+1 candidates. This is a conditional **history marker**, not produced by the unmodified M5 worker and not an authorized new physical postulate.

Thus two distinct requirements remain: a genuinely receiver-owned or otherwise intrinsically available record, and a source-distinguishing reference retained from a prior state or event. Repeated receipt of uncolored membership edges is not, by itself, a substitute for either.

## 5. Prospective exact test

The protocol [RECEIVER_LOCAL_CONTRACT.md](RECEIVER_LOCAL_CONTRACT.md) was committed before this numerical test.

[receiver_local_verify.py](receiver_local_verify.py) independently constructs each local hyperedge family and enumerates **every permutation of U**, with no calls to the M5 producer or the earlier whole-table orbit checker. For each h=2,3,4,5 and each k=1,...,h it checks:
- the actual full automorphism group and mover orbit against the written theorem;
- that tagging the original edge fixes v;
- erasing that tag restores mover ambiguity;
- covariance under a nontrivial label rotation, including conjugacy of the full automorphism group.

All fourteen declared cells PASS locally. The complete deterministic output is frozen in [receiver_local_expected.json](receiver_local_expected.json), and the Python source and expected output match their SHA-pinned GitHub blobs. A scoped GitHub workflow was updated to compare output bytes; its success must be verified independently before labeling this a CI-reviewed result.

## 6. What is and is not derived

**DERIVED under the declared finite family:** the exact local automorphism group, the k+1 mover ambiguity, the difference between a globally identifiable transient source and the receiver's own uncolored available relations, and the effect of one *supplied* historical edge marker.

**STILL OPEN:** a native receiver-owned record, an inherited read of the global transient overlap, intrinsic event/actor/source selection, an endogenous event order, original P1 source custody across the M5 row representation, and a quantum realization. The automorphism theorem is elementary symmetry mathematics applied to the current construction; novelty and physics claims are not made.

**Next challenge:** find an existing native operation that actually acquires source-defining information during the transient window, or prove a precisely typed no-go for the existing worker/receiver interface without introducing a new observer.
