# An early source cut controls a later native operation through two receiving leaves

The unchanged v16.53 normalizer contracts physical label 1 at source 9 before the first original ternary anchor read. Later, with the source row identical in the cut and held-bit histories, sites 10 and 11 are the only places on the whole object that differ. The original worker reads their actual holdings. With the cut it performs a clearance at both sites; with that one cut withheld it skips the clearance. Both complete paths reach the same canonical endpoint.

There is also an implication within the stock program on this shape. Across all admitted preparations under the successful canonical-call assumptions below, the particular late clearance occurs exactly when the worker previously cut the label it now writes back to those leaves. The full ordered inputs and the invocation are supplied. A separate control bounds this history identification if other admissible paths are allowed.

## Physical preparation

The fixed outer root H=0 has four children in order: leaves 1 and 2, carrier U=3, and branch V=12. U has four children: binary B=4 (tips 5,6), leaves 7 and 8, and binary source S=9 (receiving tips 10,11). V has two children: ternary T=13 (tips 14,15,16) and leaf 17. Internal cover ranks at H,U,B,S,V,T respectively are 2,1,2,1,2,2. The global priority is initially (0,1,2).

| Physical sites | Initial holdings |
|---|---|
| 0, 12 | {0,1,2} |
| 1, 2, 17 | {2} |
| 3, 4, 13 | {0,1} |
| 5, 7, 8, 9, 10, 11, 14, 16 | {0} |
| 6, 15 | {1} |

The historical four-child routine visits all four children, lifts its root path, and visits them again. Its deletion rule collects the labels actually present at the proper descendants of the child being contracted. If the outgoing label occurs there, it finds a spare carried by the child root, copies the occupied footprint to the spare, and removes the outgoing label in reverse order before deleting it at the child root. All these operations belong to the original full run. [Original clearance and guard](https://github.com/proteinfoldingengine/WetLabEngine/blob/13a62aac997b7e28a0adb6a270d16b3677974f57/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/producer.py#L35) · [Original two child sweeps](https://github.com/proteinfoldingengine/WetLabEngine/blob/13a62aac997b7e28a0adb6a270d16b3677974f57/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/producer.py#L212).

## The paired continuation

1. At edit 3 the worker adds 1 at S during U's first expansion. At edit 6 it removes that same bit as the last root step of U's first lift. S retains 0 and each tip holds only 0. Both adjacent states have the exact full target profile. Withhold only deletion 6 in the comparison arm, keep executing the same worker, and recompute every subsequent operation from its current state. The alternate path has 46 edits, the stock path 44. Each passes the historical verifier with maximum total rank excursion one.
2. On first entry to the only original ternary anchor at T the actual state is at frame 6 and the held-bit state is at frame 9. The only difference anywhere is physical 1 at S. Both anchor reads select physical 0 on the pair (14,16). The held branch produced and erased a short pulse on the tips before this read. The anchor does not read S.
3. H aligns U to {1,2}. Its inherited clearance moves 0 into 2 at proper descendants of U in both arms. At the second visit to U, S retains {2} following the cut and {1,2} following the omission, while both tips hold {2} in both arms. In the next child sweep, the existing rank-one routine at S leaves the tips at {2} in the first arm and changes them to {1} in the second. The following U expansion puts 1 back at the factual source. The earlier distinguishing bit at S is now erased.
4. Immediately before U applies its last deletion at S, all 18 holdings agree except at the two tips. The full rank profiles are exact. In the stock call, the proper union at S is {2}, so the original deletion of 2 invokes clearance with the unique spare 1. It adds 1 at 10 and 11, removes 2 at 11 and 10, and finally removes 2 at S. In the omission, the proper union is {1}. The same original deletion removes 2 at S immediately. This is a native read of a difference entirely on receiving sites, with a different executed outcome. The literal returning label is the physical 1 cut at edit 6; physical 2 is the intervening donor. No cross-label correspondence is declared.

| Same native decision | Source 9 | Tip 10 | Tip 11 | Next operations |
|---|---|---|---|---|
| Stock frame 39 | {1,2} | {2} | {2} | Four tip edits, then source deletion |
| Omission frame 45 | {1,2} | {1} | {1} | Source deletion |

Only the factual arm executes entirely unchanged from the identical preparation. In the counterfactual the single last deletion at S is suppressed once. No new comparison, observer, receipt or scheduler drives the factual execution. The shared endpoint erases the distinction.

**What the holdings force at this decision.** With the siblings fixed, both carrier leaves 7 and 8 hold only 1. Preserving U's rank one and making S compact forces the surviving S role to be 1. Nesting and nonempty rows force both receiver roles to be 1 as well. From the factual guard five bits must change. Maintaining rank one at S forces both tips to acquire 1 before either can drop 2, and both must drop 2 before S drops it. There are four shortest exact-rank sequences, corresponding to the two choices of tip order in each half. From the held guard only the source deletion is needed. An exhaustive three-row adjacency calculation reproduced the distances and path counts (5,4) and (1,1). This supplemental calculation was made after the matched runs. The late receiver set and payload are forced under this local completion condition; that condition alone does not initiate the outer run.

## When the late read identifies the early cut

This extension was registered separately after the focal result. Fix the 18-site shape, ranks, three physical labels and the indicated child positions. Allow any global priority (a,b,c). Let A be the initial set of labels at U, with its order inherited from the global priority. Allow any admitted starting holdings on this shape for which the unmodified normalizer succeeds and the first child calls in question return their canonical holdings. Then the following are equivalent:

- A contains both a and b.
- During the first root lift of U the worker removes physical b at S before the first original anchor read.
- At the final source deletion in U's second lift both tips hold c, and the original guard clears c into physical b at both of them.

The later consumer fixes b as its only spare in this branch. The statement follows the same physical b backward through an actual stock history. It does not assume that a tip stores the event log.

**Proof.** B has width two, so A has at least two labels. The canonical H rows are {a},{a},{b,c},{a,b,c}. Indeed V has width three and holds all labels; two leading singleton a rows are feasible and are lexicographically first. To have rank two U must then exclude a and use both b and c. At rank-one U the compact rows are the first two local roles for B and the first local role for each other child, including S. U's first root expansion therefore puts every member of A at S. Its contraction removes every member except the first. The sole way b belongs to A and is not first is for a also to belong to A. At the end of this U call the proper union is exactly the first two roles of A. S and both tips hold its first role. Previous tip holdings have been normalized.

H expands U to all three labels and deletes a there to reach {b,c}. Its stock clearance transfers a only if a occurs below U. The resulting cases exhaust the domain:

| Initial A | Proper roles after first U | H's action below U | S and both tips after H lift | Second U clearance at S |
|---|---|---|---|---|
| {a,b} | a,b | a into c | c | c into b |
| {a,b,c} | a,b | a into c | c | c into b |
| {a,c} | a,c | a into b | b | skipped |
| {b,c} | b,c | a absent below U | b | skipped |

In the first child sweep of U's second visit, S holds only the indicated role and its tips retain it. The following U expansion can add a role at S's root and leaves its tips untouched. Removing c at S is its final compacting step. The guard therefore takes exactly the branch in the table. The first lift precedes the anchor in V, and the second lift follows it. This proves the equivalence under the stated structural and execution hypotheses.

The added stock sweep tested all four A for all six global priorities, with compact U interior and a second preparation having the full A at S and the same singleton tip priors. H's leading leaves held distinct singleton a and b to realize an exact outer parent for every A. In 24 of 48 unchanged full calls both the early b-cut and the late clearance occurred. In 24 neither occurred. In 12 positives the b-cut was followed by another first-lift deletion, extending beyond the original intervention's last-step restriction. All 48 stock paths passed the historical verifier. These are sampled interiors; the proof supplies the extension.

## Causal controls and remaining ordering dependence

On the original fixed physical preparation the first registration varied all six priorities, both orders of S's tips and both orders of H's identical leading leaves. All 24 stock runs passed. In 12, the last first-U root edit was the specified deletion of physical 1 at S. Four produced the receiver-only switch for the same final donor under its one-bit omission (priority 0,1,2 and all four leaf presentations). The eligible priorities (0,2,1) and (2,0,1) gave eight negative controls for that switch. The remaining twelve never met the physical-1 intervention condition. This test holds the named label and preparation fixed; the subsequent equivalence follows the actual physical middle-priority label as the presentation varies.

A second control suppresses both the preliminary source addition and its matched deletion in the first U lift. Its 42-edit focal path is the factual 44-edit run with exactly those two source edits removed. All later receiving writes and the clearance agree. A separate unchanged run starting with 1 already at S does execute the contraction, emits an earlier tip pulse and agrees with the focal stock path from the first anchor onward. These controls were verified on all 12 eligible presentations. The one-deletion control establishes causal dependence under the specified intervention. The two-edit control shows that if different allowed paths are admitted beyond the unmodified program, the receiver state by itself cannot certify that the cut happened. The stock-history equivalence has that explicit boundary.

**Genesis Pin status.** The registered example supplies an actual pre-anchor contraction, a retained difference carried onto distinct receivers, and an inherited consumer that uses that difference on the same object. The initial invocation, shape, ranks and presentation still enter from outside. In particular the stock choice of compact targets uses the supplied global priority. Priority-free selection and activation of this whole interaction remain open.

## Reproduction

Run `python3 -B replay.py > paths.json` followed by `python3 -B independent.py > results.json` in this directory. The first file runs the pinned historical normalizer and verifier and separately labels its controls. The second reconstructs physical holdings, four-child targets by enumerating covers, anchor reads, receiver unions and the actual signed edits. It matches every recorded sequence or full-sequence digest for both registrations and rejects three corruptions. For the paired cases the edit byte is twice (18 × physical label + physical site), plus one for addition. Frame zero is the prepared input.
