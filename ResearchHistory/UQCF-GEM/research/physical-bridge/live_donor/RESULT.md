# A single live donor at the source, and four admissible places to write

An inherited v16.52 call can carry the label initially held by one outer leaf into both tips of a different branch, then use that label in its next replacement. Changing only the initial holding of the outer leaf switches the donor in the original worker. The two tips have identical starting holdings in the two runs. They distinguish the remote preparation at the replacement guard and agree again at return. A separate history comparison shows exactly why the same evidence cannot certify receipt of the source contraction.

## Prepared object and original anchor

Physical root 0 has leaf 1, binary source 2 with tips 3 and 4, and ternary site 5 with tips 6, 7, and 8. Their internal cover ranks in physical order are (3,1,2). The fixed root holds labels 0 through 4. The other initial holdings in physical site order are {2}, {0,1}, {0}, {0}, {3,4}, {3}, {3}, {4}. Source label 1 occurs only at the root and site 2. Its removal at site 2 is the only initial one-bit deletion that preserves nesting, nonempty rows, a fixed root and every rank. Every other nonroot row is either a singleton or needs each label for its descendants. Removing 1 leaves both source tips covered by 0.

The original worker first reads a shared label on entry to a ternary rank-two vertex. Only site 5 qualifies. Its original pair is always physical tips 6 and 7 with shared label 3. If source 2 precedes site 5, its local rank-one sweep first expands both tips, then trims both tips. When 0 precedes 1 in the palette this restores the initial physical object at frame 4. The outer caller deletes 1 at source 2 at edit 5. The original anchor read follows that edit, before the next write. The cut was already legal initially. Its fifth position and the subsequent write follow from the prepared traversal. The cut never changes site 5's pair or shared label.

## Complete presentation count

The 6 outer orders, 2 binary orders, 6 ternary orders and 120 palette orders give 8,640 full stock calls. All passed the historical path verifier. Counts refer to presentations of this one fixed object.

| Source 1 trimmed before anchor | Source retains 1 at return | Presentations |
|---|---|---:|
| Yes | Yes | 72 |
| Yes | No | 2,088 |
| No | Yes | 1,656 |
| No | No | 4,824 |

The trim condition is source-before-anchor and 0-before-1, giving 2,160 presentations. The disjoint root allocates its three children blocks of widths 1,1,2. Source 2 receives the single palette slot after the widths of its predecessors. A successful return of 1 under the trim condition requires outer order (1,2,5) and palette prefix (0,1). Thus there are 2 × 6 × 6 = 72 positives. These two independent conditions also classify every remaining presentation. The complete worker emits each path before any measurement. The independent checker reconstructs the four-way classification and the physical edits of every positive.

## What the original replacement consumes

Consider a positive. At the outer transport stage, leaf 1 holds 2, and source 2 and both tips hold 0. The stock swap for the first target slot puts 0 at leaf 1 and transfers 2 to the entire source branch. At the next slot, 1 is globally absent from proper branches. All three source sites hold only 2. Within that branch, 2 is the only donor whose replacement can perform any edits. Across all 72 positives, the next six states match the historical helper exactly. It reads the live footprint of 2, adds 1 to those three sites in preorder, then removes 2 in reverse order. Both tips retain 1 through return.

On the default presentation the matching guard is frame 17. Five-label vacancies and the live source donor are both singletons. The outer code still passes its child, incoming label and donor from ordered target slots and its role list. The helper tests destination vacancy and computes its footprint using that donor. It does not infer which call to make by enumerating all live holdings. Here the support uniquely determines the same operand conditional on that child. This removes the within-child donor ambiguity seen in the thirteen-site control of [#215](https://github.com/proteinfoldingengine/WetLabEngine/pull/215).

At that very same guard the original helper gives four nonempty exact-rank alternatives if the destination label is fixed at 1. These are separate diagnostic calls on copies of the guard. Each passes the historical admission and cover-rank checks at every frame and changes one bit per step. The stock continuation chooses the second row.

| Outer child | Donor | Proper sites receiving 1 |
|---:|---:|---|
| 1 | 0 | 1 |
| 2 | 2 | 2, 3, 4 |
| 5 | 3 | 5, 6, 8 |
| 5 | 4 | 5, 7 |

**Rank preservation.** Let the incoming label be present at a fixed root and absent from all its proper branches. Let the donor's nonroot footprint be nonempty and lie entirely inside one immediate child subtree. Assume initially admitted nested, nonempty holdings. For this helper the donor footprint contains every ancestor of each donor occurrence up to that child. Adding in preorder preserves nesting, as does deleting in reverse order once the full incoming copy exists. Nonempty rows are preserved. At any internal vertex let D be its initial set of immediate children covered by the donor. During addition, the donor still covers D and the incoming label covers a subset. During deletion, the incoming label covers D and the donor covers a subset. Other labels' incidences stay fixed. Any cover using the smaller incidence can use the larger instead; the larger also realizes the old incidence exactly. Hence minimum cover size is invariant at every step, including at the fixed root. Equal rank gives no preference among the four alternatives. For two leaves sharing the donor, replacing it at only one can increase the rank from 1 to 2. If the incoming label is already on the other leaf, an initially disjoint pair can decrease from 2 to 1. Both boundary controls are checked.

## One-site intervention and the contraction control

Give the same root six labels and keep the prepared order (0,1,2,3,4,5) in both runs. Change only outer leaf 1 from {2} to {5}. The source, both receiving tips, the anchor and its pair start identical. The compared worker is unmodified in both arms. Let d be the remote leaf's initial label. At physical tip 3 the full sequence, suppressing repeats, is

    {0}, {0,1}, {0}, {0,d}, {d}, {1,d}, {1}.

Both tips actually hold the physical label d. At frame 17 source 2 and each tip hold {2} in one run and {5} in the other. The original helper then consumes that label at the same three sites. The two entire endpoint objects agree. The available root-only labels are {1,5} and {1,2} respectively at the guard, so uniqueness of the incoming vacancy applies only to the five-label preparation. In this comparison fixed physical label identity distinguishes the remote preparation. Exchanging names 2 and 5 identifies the two local words if names are forgotten. Their footprints have identical shape. The tips had already held 1 during the initial expansion.

For each of the 72 five-label positive calls, retain the source bit continuously from its deletion until its first restoration, dropping those two edits. The historical verifier accepts every resulting path with the same start, canonical endpoint and peak excursion triple. The entire **joint** observation of all sites other than 2, with consecutive identical observations suppressed, is unchanged. The alternative histories test what the receiver data and admissibility determine. They are not outputs obtained by rerunning the stock normalizer. This exhibits a record of remote preparation consumed by an inherited operation while leaving the occurrence of the early source contraction unidentifiable from those receiver histories.

**Genesis Pin status.** The local donor, its physical origin in the paired intervention, and its actual use are established on this preparation. Choosing to apply that operation at this source still depends on the outer child and palette order. A receiver distinction attributable to the contraction itself under an internally determined continuation remains open.

## Reproduction

Run `python3 -B replay.py > paths.json` and then `python3 -B independent.py > results.json` in this directory. Only Python's standard library and the repository's frozen v16.52 producer, verifier and coverage files are required. The flags in paths.json are one byte per presentation in lexicographic product order, encoded as hex. Bit 0 is a pre-anchor trim and bit 1 is terminal source retention. For each positive the physical edit byte is twice (9 × label + site), plus one for addition. Frame 0 is the input. The independent script reconstructs the positive paths using physical sets, classifies the full domain by rank and ordering, and checks the paired intervention and rank controls.
