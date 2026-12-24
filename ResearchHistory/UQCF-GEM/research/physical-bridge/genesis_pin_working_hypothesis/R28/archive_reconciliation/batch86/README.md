# Batch 86 · Can every proper pruning change a record without fixing who receives it?

Yes. On a finite rooted tree with at least one edge, take nonnegative amounts and assume every leaf has positive amount. Every proper ancestral pruning increases some surviving vertex amount. Which vertex changes can vary. No pruning is forced by this conclusion.

## Three recovered claims

- [2781 · Uniform pruning](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/pruning_interaction_attempt/REVIEWED_DRAFT.md). For a prefix-closed view Y, the image under nearest-retained-ancestor retraction is exactly Y intersected with the retained set. Every image point is already in Y and every retained point of Y maps to itself. Thus membership of surviving vertices in each view stays fixed.
- [2772 · Wording correction](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/pruning_current_bridge/ANALYTICAL_REVIEW_RAW.md). A discarded edge may carry zero. The [published result, §8](https://github.com/proteinfoldingengine/WetLabEngine/blob/2aa29b2dd35e1e84e6e47574de73d9ce7cd9d2c2/ResearchHistory/UQCF-GEM/research/physical-bridge/pruning_current_bridge/RESULT.md) already corrected this. A removed subtree can have zero total even with nonzero signed entries.
- [2773 · Balance](https://github.com/proteinfoldingengine/WetLabEngine/blob/7c65bf4a13d2ebcde363f8ff28c50c0c27d7acc0/ResearchHistory/UQCF-GEM/research/physical-bridge/pruning_current_bridge/INDEX_APPEND.md). The representing current on an edge entering child c from below toward its parent equals the total below and including c if c is removed, and zero if c survives. Equivalently, each unit contributes along its path to its nearest retained ancestor. Retained edges see nothing even if a retained vertex gains amount.

## Exact extension across all proper choices

Let w be a real scalar on each vertex. For any proper root-containing ancestor-closed subset Z, transfer each amount to its nearest retained ancestor. Write g_Z(y) for the new amount minus the initial amount at retained y. Let S(c) be the original total in the subtree rooted at c, including c.

**The minimum over proper Z of the largest absolute gain on Z equals the smallest absolute sum of S(c) over any nonempty subset of children of any single parent.**

Indeed, the mass newly assigned to y consists exactly of the full subtrees of its children outside Z. A proper Z has at least one such boundary parent. The absolute gain there is at least the stated minimum, even if that minimum is zero. Conversely, discard precisely the subtrees of a minimizing sibling subset. Only their parent can gain or lose. This attains the minimum.

For nonnegative amounts the answer is exactly the smallest leaf amount. Every removed subtree contains a leaf, and removing one minimizing leaf realizes equality. A zero leaf permits a silent proper removal. For a signed difference between two inputs, nonzero individual subtree totals do not suffice. On a root with two leaves, compare unit mass on one leaf with unit mass on the other. The difference has child totals +1 and −1. Removing both leaves gives zero contrast in gains. This tests change relative to each input's baseline, not arbitrary output distinguishability.

**Who must be monitored?** When the minimum is positive, a fixed set of individually monitored vertices detects a nonzero gain at some surviving member for every proper Z exactly when it contains every internal vertex. Sufficiency follows from the boundary argument. For necessity, remove one child subtree at the omitted parent. Only that parent changes among survivors. A single preassigned vertex therefore suffices exactly for a star rooted at its center. On a three-vertex chain with unit amounts, removing the tip changes only the middle, while retaining just the root changes only the root. This lower bound concerns individual gain coordinates. A global sum of gains suffices for nonnegative amounts if supplied, and monitoring disappearance would be another problem.

The retraction preserves total amount, not all information. No reversible storage of the original allocation follows. The tree, transfer, access to before-and-after amounts and a proper removal are supplied. Allow the identity and the minimum is zero. This is a conditional statement about consequences, not a mechanism for physical initiation.

## Replay and screening scope

Run python3 check.py with assertions enabled. The output is 33 6381 52065 for increasing parent arrays on two through five vertices, assignments in {−1,0,1} and proper cut evaluations. The proof covers arbitrary finite trees and real weights.

Run python3 audit.py CACHE from this directory using the [Batch 85 cache layout](../batch85/SCREENING.md). [Hits](hits.json) lists inventory row, Git blob, extension, and one-based challenge and revision line numbers with repeated matches retained. All 338 distinct blobs were verified against the prior ledger and rescanned. Of 318 Markdown and 20 PDF records, 129 matched only the challenge pattern, 107 only the revision pattern, and 102 both. A technical correction in an observational paper and a hypothetical falsifier both trigger these searches. Counts confer no scientific review credit.
