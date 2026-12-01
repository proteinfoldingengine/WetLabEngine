# Identical holdings can hide both the origin of a vacancy and the order of the first anchor read

Two complete executions of the original v16.52 normalizer can start from the same physical holdings, make the same 19 signed edits, and finish at the same endpoint while placing the original anchor read on opposite sides of the source contraction. Both later use the same donor to write the same physical label to both receiving tips. The presentations differ. In a separate comparison with presentation fixed, two successful stock runs give identical downstream reads and receiver edits whether a source contraction created the vacancy or the source began with that label absent.

## Two runs with the same initial holdings and all 19 edits in common

Use the five-label object of [#216](https://github.com/proteinfoldingengine/WetLabEngine/pull/216). Physical root 0 has leaf 1, source 2 with tips 3 and 4, and ternary site 5 with tips 6, 7 and 8. Their respective internal cover ranks are 3, 1 and 2. The root holds all labels. Nonroot rows in site order are {2}, {0,1}, {0}, {0}, {3,4}, {3}, {3}, {4}. Indexing and physical label identity are held fixed for comparison across presentations. The table gives the ordered inputs in physical names. The source tips are presented as (3,4) and the ternary tips as (6,8,7) in both runs.

| Stock presentation | Outer children | Global palette | First anchor reads | Source contraction |
|---|---|---|---|---|
| 123 | (1,2,5) | (0,1,3,4,2) | After edit 5 | Edit 5 |
| 1576 | (1,5,2) | (0,3,4,1,2) | Before edit 1 | Edit 5 |

The anchor worker reads physical label 3 on tips 6 and 7. In this ternary presentation its canonical target is (3,4,3), exactly its input on (6,8,7), so the entire ternary visit emits zero edits. Moving that visit changes when the read occurs. The palette permutation keeps each physical branch's compact target labels in the same order. At frame 13, both runs have the same vacancy for 1, and the same donor 2 on sites 2,3,4. The stock helper restores 1 at edits 14–16 and removes 2 at edits 17–19. Both tips retain 1. All 20 whole-object holding tables, including the input, agree frame by frame. Thus even complete signed membership edits cannot identify which side of this particular silent read the cut occupied if the presentation is unknown. The full ordered program inputs distinguish the runs.

## What a receiver can distinguish on the identical preparation

On all 8,640 original presentations (6 × 2 × 6 × 120), the outer source sweep trims label 1 before the original anchor in 2,160, after that read in 2,160, and omits that particular trim in 4,320. “Absent” below means that the outer sweep kept 1. Each joint observation includes the complete *sequence* of its holdings, suppressing only consecutive repeats. Counts in the middle columns are distinct observed histories, not presentations.

| Observed sites | Pre only | Post only | Absent only | Both pre and post | Total histories |
|---|---:|---:|---:|---:|---:|
| Tip 3 | 10 | 22 | 39 | 7 | 78 |
| All sites except source 2 | 1,626 | 1,506 | 3,168 | 36 | 6,336 |
| All nine sites | 1,626 | 1,506 | 3,168 | 36 | 6,336 |

The first two projections were registered in advance. The all-site comparison was added after inspecting the reported mixed pair. The independent construction reproduced all three. For example, tip 3 also has the same complete word in presentations 0 and 1456 even though some edits elsewhere differ.

A single tip *does* distinguish whether the outer sweep trims 1 on this fixed preparation. Its initial {0} becomes {0,1}. Its next local holding is {0} exactly when the worker subsequently trims 1 at source 2, and {1} exactly when it keeps 1 there. This distinction forms **before** the source trim. The parent and the tip both act on the same local palette priority. The timing ambiguity also has a precise limit. With the supplied global palette known, the terminal tip role occupies slot 0 or 1 (zero-based) exactly when source 2 precedes site 5. If site 5 comes first, its width two places the source slot at 2 or 3. The independent checker verifies this across all presentations. Neither decoding comparison is used by the worker.

## Keeping the presentation fixed and varying only the source bit

On each of the 2,160 pre-anchor presentations run the untouched worker a second time with 1 initially absent at source 2. All other physical holdings and the entire presentation agree. The first run expands and trims both tips and then deletes 1 at the source. Its frame 5 equals the second run's frame 0. The complete subsequent state sequences are identical in every pair. The tips have an early pulse of 1 only in the first run, before the contraction. For all 72 pairs that end with 1 on both tips, the outer replacement reads identical full tables and makes identical six edits in the two stock executions. At the same guard, restoring only the occupied source bit on a diagnostic copy makes the unchanged helper reject before any write in all 72. The third arm changes just the guard input; it is not a second successful continuation from that input.

The width-two case from [#212](https://github.com/proteinfoldingengine/WetLabEngine/pull/212) gives a stronger equality. Its outer order is (1,2,5), child orders are (3,4) and (6,7,8), global palette is (0,1,2,3,4,5), and ranks are (3,2,2). Nonroot rows are {3}, {0,1,2}, {0}, {1}, {4,5}, {4}, {4}, {5}. In the first run the only initial legal pure contraction deletes label 2 at source 2 as edit 1. The matched run starts with only that bit absent. Both runs pass the historical verifier, with 43 and 42 edits. The first run's frame 1 equals the second run's input, and the entire remaining sequences agree. Even the *whole-run joint history* of every non-source site is identical. At frames 29 and 28 the two original calls read the same vacant source region and donor 3, then write label 2 to leaf 4 for its first acquisition. Relative to an occupied guard that write requires the vacancy. The two full runs show why it cannot establish how the vacancy arose. The control changes initial source preparation in this comparison only.

## Why the downstream executions coalesce

Consider an admitted maximal-rank outer parent in v16.52 and an earlier child C. Hold fixed the global palette, ordered tree, all target ranks, all other rows, and every proper descendant of C. Compare two admitted starts differing only in a single extra label x at the root of C, beyond C's compact prefix of width W. Assume the two child calls succeed with their canonical outputs, the same ordered first W roles, and that a later sibling contains the first original anchor. For this last timing statement C and its predecessors must contain no earlier anchor. The conclusion about the common continuation also applies without that timing condition.

1. Earlier siblings are normalized independently. A maximal-rank outer parent performs neither its own anchor search nor its own rank-one expansion. Its earlier child calls and role lists are identical.
2. At C, each proper descendant's canonical holdings use only the first W labels. For rank one the child palettes are prefixes; at maximal rank they are disjoint consecutive blocks whose widths sum to W. At ternary rank two the cyclic child assignment uses indices modulo W. Applying these assignments recursively fixes the same proper descendant holdings. The root of C can still carry x before the outer trim.
3. The outer loop removes every child-root role beyond width W, then appends precisely that first W-role list. The two whole holding tables and the parent's accumulated compact role lists therefore agree at the same loop boundary. All later sibling inputs, the outer slot owners, the incoming and donor choices, and all subsequent membership tests agree by deterministic execution. Past trace entries and prior path lengths can differ. The stock routine appends those diagnostics and never uses their contents or lengths to choose its next membership edit.

This suffices for equality from that phase onward. It does not assume identical earlier receiver histories for arbitrary C. The width-one and width-two examples exhibit the two different possibilities for those earlier histories. Nor does it assert that two distinct histories from the same *fully ordered* input can occur in this deterministic worker.

## Reproduction and scope

Run `python3 -B replay.py > paths.json` and `python3 -B independent.py > results.json` in this directory. The first script calls the historical producer and verifier with independent full invocations for the two preparations. The source-position control uses the original helper only on a copied guard. The second script reconstructs all physical edits using sets, compares the full-domain edit digest, enumerates projected holding words directly and checks the collision witnesses. Corrupting a witness by duplicating a presentation, reversing the anchor precedence, or removing its final edit is rejected. Case numbers index the lexicographic product of the three child-order permutations and the palette permutation, starting at zero.

The inherited guard consumes a present-tense distinction about vacancy. These results isolate two missing pieces of the Genesis Pin claim here: a receiver record that distinguishes a newly created vacancy from an initially available one, and an internally determined placement of the read relative to the contraction. The proofs concern this worker and the stated preparations and coalescence assumptions.
