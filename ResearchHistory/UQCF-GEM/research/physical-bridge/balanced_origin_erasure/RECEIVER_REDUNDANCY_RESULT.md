# A redundant receiving module can intrinsically distinguish a new source label

**Date:** 2026-12-05 (America/Phoenix). **Claim:** new scoped mathematical construction in the finite complete-module model, not an experimentally derived quantum mechanism. Preregistered hypotheses and adverse tests: [RECEIVER_REDUNDANCY_CONTRACT.md](RECEIVER_REDUNDANCY_CONTRACT.md). All seven declared **independent permutation tests passed locally**, including the m=h adverse controls and nontrivial relabeling transformations. Reproducibility code and exact expected output are committed. **Original historical M5 (4,6) stock and full balancing calls passed the unchanged independent historical verifier** in [Actions run 47590718602](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47590718602), all scoped steps green, artifacts downloaded and independently digested as recorded in [CI_READBACK_47590718602.md](CI_READBACK_47590718602.md). No independent whole-argument mathematical review has accepted this follow-up yet.

**Milestone:** native receiver ownership/consumption and physical Genesis Pin **NOT_DERIVED**. No physical axiom adopted; scientific_breakthrough=false. Remain DRAFT.

## 1. Observation-restriction correction to the prior no-go

The preceding [receiver-local result](RECEIVER_LOCAL_RESULT.md) proved for a **minimal h-label receiving module** that the mover has orbit k+1 after k newly present positive h-edges, even though the whole-table M5 source can be uniquely recovered during the transient rewrite.

That cannot be promoted to a general receiver blindness theorem. A larger complete receiving module contains redundant old incidences that can distinguish the new label *without retaining which particular old edge existed first*. The answer depends sharply on receiver capacity and the accessible edge family, not merely on the existence of a transfer.

## 2. Theorem: first-receipt source distinguishability from pure current incidence

Let h>=2, m>=h, S be an initially complete h-uniform receiving module of |S|=m labels, T an initially disjoint donor with |T|=m+2. Select a mover v in T. Choose any (h−1)-subset P of S. Immediately after the first new positive receiving relation appears, define the **hypothetically accessible uncolored receiver family**

    R = C_h(S) union {P union {v}}.

The receiver view is only this current unordered h-edge set. It contains **no supplied before-state correspondence, old/new marker, source index, global donor table, or historical register**. It does supply access to all of C_h(S), which remains a significant unearned operational premise in the historical M5 implementation.

**Theorem D (redundancy threshold).**

(a) If m>=h+1, the source v is uniquely definable from R as its only degree-one vertex. Its full automorphism group is

    Aut(R) ~= S_(h−1) x S_(m−h+1)

with order (h−1)!(m−h+1)!; every automorphism fixes v.

(b) If m=h, both v and the unique old label s in S\P have degree one and are swapped by an automorphism. The mover's orbit has size 2, and

    Aut(R) ~= S_(h−1) x S_2.

(c) Once complete receiving normalization constructs C_h(S∪{v}), the h-uniform receiver-local endpoint is fully symmetric under S_(m+1); v is no longer recoverable from the uncolored endpoint, so the local source witness is temporary.

**Proof.** In the old complete module C_h(S), each old label s occurs in exactly C(m−1,h−1) edges. New v appears in exactly one newly added edge. If m>h, C(m−1,h−1)>=h>=2 and therefore v is the unique degree-one vertex. Its location in R is intrinsic under every permutation. Among old labels, those in P have degree C(m−1,h−1)+1, whereas old labels in S\P have degree C(m−1,h−1). The automorphism group permutes these two old classes independently and fixes v, proving (a). If m=h, C_h(S) has only one edge and C(m−1,h−1)=1; v and the sole old vertex outside P each occur once, and the corresponding transposition preserves both h-edges. The other h−1 old vertices may be permuted freely, proving (b). The completed C_h(S∪{v}) is invariant under all permutations of its m+1 labels and has one orbit, proving (c). QED.

This theorem depends only on current receiving-edge incidence. It is not a theorem that the original receiving *storage slots* or local consumer actually contain that entire edge family.

## 3. Exact prospective controls

[receiver_redundancy_verify.py](receiver_redundancy_verify.py) independently enumerates the **full** permutation group on U=S∪{v} for every registered (h,m) cell, with one-label relabeling covariance tests, m=h negative controls, the singleton mover orbit when m>h, and full-final erasure. It imports neither the original M5 code nor the earlier source-orbit enumeration.

| h | m | First mover orbit | Final mover orbit | First Aut order |
|---|---|---:|---:|---:|
| 2 | 2 | 2 | 3 | 2 |
| 2 | 3 | 1 | 4 | 2 |
| 3 | 3 | 2 | 4 | 4 |
| 3 | 4 | 1 | 5 | 4 |
| 3 | 5 | 1 | 6 | 12 |
| 4 | 4 | 2 | 5 | 12 |
| 4 | 5 | 1 | 6 | 12 |

All seven tests PASS in an independent local run, with exactly reproduced [receiver_redundancy_expected.json](receiver_redundancy_expected.json). Exact source and expected output were also read back via GitHub blob identifiers.

## 4. Original stock (4,6), h=3 test: what it can and cannot demonstrate

A separate [receiver_redundancy_stock.py](receiver_redundancy_stock.py) imports the **unchanged pinned v16.54 `mechanisms.group_core/relocate/balance_route`, `model.Path`, and independent `verifier.verify_record`** on the new declared family:

    Small S={0,1,2,3}, large T={4,5,6,7,8,9};
    initial module sizes 4,6; h=3; k=10; rank target q=6;
    expected mover v=4 by inherited supplied min-index rule.

Registration predicted 24 initial exact triples, 10 old donor star rows, 6 receiving new-star triples, four padding rows, 52 primitive relocation edits, first complete rewrite at frame4. Before transfer the original receiver-local C3(S) contains four triples. After the first new edge, its current projected family contains five exact triples and source v has unique incidence degree one; after completion C3(S∪{v}) has ten triples and all five labels have degree six. **Every new edge is actually written in an old donor slot**, so projected local identifiability is NOT receiver-owned acquisition.

The script requires original blob identity, complete exact original-worker primitive path, a separate unchanged full `balance_route` invocation, and **historical independent verifier acceptance** for both relocate and full balance certificates. This larger test is not an archived generator fixture; no claim of original campaign inclusion is made. The unmodified original [scoped CI run 47590718602](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/47590718602) has now completed successfully: first completed primitive frame4; source degree 1 versus old labels at least 3; 10 original donor slots, 6 new-star edges, 52 primitive relocation edits; both original historical verifier result lists empty; actual full balancing prefix agrees exactly. Downloaded artifact digest independently checked in [CI_READBACK_47590718602.md](CI_READBACK_47590718602.md). This is not proof of actual receiver ownership or feedback.

## 5. How this narrows the Genesis Pin research target

This sharp threshold separates three distinct mathematical resources:

- **Structural possibility:** a whole-table transient source-identifying relation is generated by the historical-style M5 rewrite (already confirmed with exact stock parity).
- **Intrinsic information in a local projection:** when m>=h+1, the new label is uniquely determined by uncolored current local edge incidences; when m=h it is not.
- **Operational acquisition and feedback:** M5's actual new-star rows remain at old donor storage sites, `relocate` uses precomputed slots and targets, and no independently owned receiver interface or operation reading the local degree-one source before erasure has been shown.

A successful future step must demonstrate native **ownership**, **access**, **use**, and **structural consequence** of this distinction without inserting a row router, software callback, fixed target, additional reader or priority rule. This theorem alone is not that step.

## 6. Independent challenges requested

1. Recompute the Aut group and threshold m=h versus m>=h+1; search for an overlooked automorphism exchanging v at m=h+1.
2. Run the original stock (4,6) fixture against pinned original verifier, examine q=6 guard and floor three on every primitive edit; retain any failing output.
3. Prove or refute that actually receiving storage can access the full positive local projection; in M5 this is specifically obstructed by old donor-slot placement.
4. Name an existing original native consumer actually reading a source-dependent degree-one incidence, not a post hoc detector.
5. Challenge whether any source label is intrinsically selected before the first balancing edit; min-index is supplied and presentation-dependent.
6. Distinguish this purely classical combinatorial finding from quantum record/operator consumption and any physical geometry claims.

**Status:** author mathematical result + seven preregistered permutation cells and original-stock/full-balance exact CI PASS with archived readback. Independent whole-argument mathematical review and any merge certification remain PENDING. Native/physical Genesis Pin remains NOT_DERIVED.
