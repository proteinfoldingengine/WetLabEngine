# First-replacement source intersection: a transient internal provenance witness

**Date:** 2026-12-05 America/Phoenix  
**Status:** AUTHOR-SIDE MATHEMATICAL THEOREM + bounded independent literal-reimplementation verification. **Original stock code has been inspected, not imported/executed in this follow-up.** Independent whole-argument, original-worker, artifact and publication review **PENDING**. This is a declared extension to [PR #229](https://github.com/proteinfoldingengine/WetLabEngine/pull/229), prospectively scoped before this computation in [TRANSIENT_CONTRACT.md](TRANSIENT_CONTRACT.md).

**Milestone:** actual native consumer and receiver-owned source read **NOT_DERIVED**. Physical result NOT_CLAIMED; scientific_breakthrough=false.

## 1. Discovery and the distinction it resolves

The [prior endpoint theorem](RESULT.md) says that a noncyclic M5-style complete-module balance from (n−1,n+1) to (n,n) erases the identity of its mover in the **final** unordered h-uniform informational structure. Its automorphism group becomes S_n wreath C2 and is transitive on all labels.

**New constructive finding:** under the same full-core assumptions, at the **first completed exact row replacement** within the inherited `relocate` algorithm, and for h>=3, the unordered h-edge structure contains a **canonical relabeling-equivariant source witness**. It does not require reading the prior partition or the numeric mover label. The later program writes destroy it. This bridges the earlier gap between *source information never created* and *source information created but not consumed*: the latter is the case for this bounded M5-type interaction.

No external reader, rank, physical time, actor or new history register has been added to the historical worker; the witness is presently an **analytical function of the whole intermediate table**, not an original operation that reads it.

## 2. Exact first-replacement theorem

Let n>=h+1 and h>=3, let S and T be disjoint label sets with |S|=n−1, |T|=n+1, and let v be any element of T. Let C_h(U) be the set of all h-subsets of U. The original complete-module table is

    H0 = C_h(S) union C_h(T).

The historical-type first mover-containing replacement changes one original exact h-edge E_old={v} union Q, Q subset T\{v}, |Q|=h−1, into one new exact h-edge E_new={v} union P, P subset S, |P|=h−1. The current unordered exact-h table at the end of this replacement is

    H1 = (H0 minus {E_old}) union {E_new}.

No before-frame partition is given to the readout below. Form the `(h−1)`-overlap graph J(H1): its vertices are the h-edges in H1; e,f are adjacent iff |e intersect f|=h−1. Let K1,K2 be its connected components, and let Supp(K) be the union of all informational labels appearing in its h-edges.

**Theorem T1 (intrinsic transient source).** J(H1) has exactly two connected components, with support sets S union {v} and T, respectively. Thus

    Supp(K1) intersect Supp(K2) = {v}.

The intersection uniquely identifies v and is covariant under every simultaneous relabeling of the entire hypergraph. The supports have different sizes n and n+1, so the source-containing larger support and receiver-containing smaller support are also canonically distinguished at this transient frame.

**Proof.**

(1) C_h(S) is a connected family in the (h−1)-overlap graph because the Johnson graph J(n−1,h) is connected; if n−1=h it is the single-edge graph. The new edge E_new shares h−1 labels P with an edge P union {s} of C_h(S), since S has at least one label s outside P. Hence one component has support precisely S union {v}.

(2) The remaining old donor edges C_h(T) minus {E_old} are connected under (h−1)-overlap. To prove the deletion does not disconnect, consider the connected Johnson graph J(n+1,h). Any two neighbors of the removed vertex E_old are of forms E_old−{a}+{x}, E_old−{b}+{y}, with a,b in E_old and x,y outside. If these neighbors are not already adjacent, the intermediate neighbor E_old−{a}+{y} joins them in two edges without passing through E_old. Thus paths through E_old can always be rerouted. Since |T|=n+1>=h+2, this family has enough edges to contain every label in T after the one removal. Its component support remains T.

(3) Original edges from C_h(S) and C_h(T) have no shared labels. E_new intersects every remaining donor h-edge in at most the single label v. For h>=3, this is strictly fewer than h−1 labels, so no overlap-graph edge joins the two components.

(4) Their supports meet only at v. Changing labels by a permutation sends connected components and supports to their permuted copies; their intersection is therefore an equivariant singleton selector. QED.

**Rank-two exception:** if h=2, the new crossing pair and donor edges share one label, which equals h−1, so the overlap graph is connected. That does *not* mean the mover is unidentifiable by every invariant. The exhaustive six-label control below finds a brief singleton mover orbit, but the two-component selector of T1 is unavailable. Do not generalize T1 to h=2.

## 3. Actual original M5 operation types inspected

Pinned v16.54 source: [model.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/3558f52ae88e62f24e2a32aebb40c1b58a303a21/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/model.py) and [mechanisms.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/3558f52ae88e62f24e2a32aebb40c1b58a303a21/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/mechanisms.py).

- The noncyclic M5 rule selects a group pair using the inherited supplied size/lexicographic balancing rule and selects the mover by `min(groups[i])`; **these are not derived from the temporary source witness**.
- `relocate` computes the old mover-containing exact-core slots, changes the mutable group descriptions and constructs the new mover-star list. It then uses `Path.replace` to rewrite each old slot to the corresponding new exact h-edge, or full-palette padding.
- `Path.replace` performs all sorted additions before all sorted deletions, appending each primitive membership frame. The first *completed* row replacement really is H1 (not a new artificial endpoint). The original M5's given (3,5),h=3 relocation has six old mover rows, three new exact-star rows and three full-palette padding rows, totaling 27 primitive toggles.
- Once the `relocate` call ends, the unordered exact-h endpoint has the full `S_n wreath C2` symmetry proved previously. `balance_route` recomputes eligibility *after* the entire relocation; it does not invoke a native reader of J(H1) inside the source-sensitive window.
- The old source-containing exact-h rows are all overwritten. The exact counts in general are `C(n,h−1)` old slots, `C(n−1,h−1)` new exact edges and `C(n−1,h−2)` full pads.

The overlap selector is a mathematical property of a genuine intermediate *table shape*. No original code path computing or consuming that selector has been identified. The needed original code execution and independent review remain open.

## 4. Bounded exact complete-table orbit audit

The [registered protocol](TRANSIENT_CONTRACT.md) required the **entire unordered row multiset**, including non-h-size partial rows during `Path.replace`, not only a favorable h-edge subset. [transient_verify.py](transient_verify.py) independently and literally reimplements the archived subset-replacement rule, then checks **every permutation in S8 and S6 for every primitive frame**. No supplied source/destination group colors or before partition enter the invariance test.

| Case | Primitive edits | First frame with unique mover | Last frame with unique mover | Final mover orbit |
|---|---:|---:|---:|---:|
| (n,h)=(4,3) | 27 | 4 | 22 | all 8 labels |
| (n,h)=(3,2) | 8 | 2 | 3 | all 6 labels |

Full-row-completion checkpoints for (4,3):
- entry 0: automorphism group 720, mover orbit size 5;
- frame 4 (first complete rewrite): group size 8, mover orbit {3};
- frames 8, 12, 17, 22: mover orbit remains {3}, with respective group sizes 4, 36, 12, 24;
- frame 27: group size 1152, mover orbit all eight labels.

In the (4,3) first completed frame the overlap-graph components contain **2 and 9** exact triple rows, with supports **4 and 5** labels and singleton overlap {3}. This is the concrete witness of Theorem T1.

In the (3,2) control the completed frames have automorphism sizes 48, 2, 8, 72 and mover orbits of sizes 4, 1, 2, 6. The shared-label overlap graph itself has one component, an explicit adverse control against extending the h>=3 structural formula.

The standalone analytical overlap-component checker also tested n,h=(5,3),(5,4),(6,3),(7,5),(8,4), and 16 relabeling perturbations per cell; all passed. These finite examples support, but are not the premise of, Theorem T1.

## 5. Verification artifacts and honest limits

- `transient_verify.py` — standard-library independent primitive row-replacement simulator + complete S6/S8 orbit census; SHA-256 `bb10cbe643582bde7ee2946041832738660b62e1bfc47eb6c0feb3360b0931a5`, Git blob `308db8460bf35d5c598a17315da5d8f95db6f2b5`.
- `transient_expected.json` — frozen full per-frame orbit and automorphism counts; SHA-256 `ad2d4ad1f0c2859c6877649bf4ae619ab00ae11cab75d9a0657775d8ce0c0c1a`, Git blob `72f39505f458d255faca9c696c124fe474f7e3d5`.
- `python -B transient_verify.py | cmp - transient_expected.json` and `python -m py_compile transient_verify.py` passed on the local exact bytes; both committed blobs were checked for equality with local git-hash-object identities. An initial exploratory NumPy attempt failed at a missing `h` argument; it was repaired before the independently implemented standard-library verifier, and no result was derived from that failed run.
- No original v16.54 stock code was **executed** by this follow-up; source methods and their order were inspected, and their prescribed primitive semantics were independently reimplemented. The original-worker-versus-independent path equality must be checked in independent review.
- The original producer's historical validator and complete M5 campaign were **not** rerun, nor was a new CI workflow or independent Gemini mathematical review completed.
- This is an **intermediate actual program-table distinction**, not receiver-owned access or a physically occurring event before time.

## 6. Constructive follow-up (do not add an external reader)

The next target is now narrower than merely asking for an abstract provenance register:

**Does any pre-existing inherited operation actually read the source-carrying intermediate table before it reverts to the balanced symmetric endpoint, and does that same read change a later native action?**

A meaningful positive witness must name the exact original consumer at the actual primitive boundary. It must read the already present source-bearing state (not a new overlap-graph decoder), run without externally supplied reentrant invocation or priority, and change a later permitted operation under fixed complete receiver prior. Failing that, a bounded negative result should show the original M5 planner does not consume any transient source distinction before the rewrite completes.

The source audit currently supports the negative for this `relocate` call: the mutable group plan is set before row writes, the inner loop uses precomputed `slots` and `newstar`, and the next balance decision is made only after completion. This is **source-inspection evidence**, not a theorem about all inherited UQCF-GEM operations.

**Publication status:** New author-side mathematical consequence; no physical claim; native bridge NOT_DERIVED. Keep draft and seek independent review before promotion.
