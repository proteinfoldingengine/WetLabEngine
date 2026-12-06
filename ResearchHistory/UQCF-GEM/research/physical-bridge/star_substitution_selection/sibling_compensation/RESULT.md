# Which edits must precede the first ternary anchor?

In the unchanged v16.52 normalizer, **every possible first ternary anchor can be reached without any prior loss**. The proof preserves the physical starting table, tree, measured cover numbers and chosen physical anchor. For the anchor selected in the archived presentation, it can also preserve every ordered child-support read made by the selector. This excludes an earlier contraction as a necessary cause of this particular read. The result is about a specific inherited program once called.

There is a positive counterpart. The gains that must occur before a particular first anchor have an exact description in terms of ancestor holdings. In 96 archive inputs the very first membership edit is a uniquely determined gain, independent of child or label presentation. In a paired preparation, 32 of those gains lead to a later cut with *identical original identities at the receiving parent* and zero versus one original delivered. We located the native holdings read and compared the full downstream control flow. The distinguishing original changes the formal receiver grade while the worker takes the same branches and makes the same edits.

## The first-anchor theorem

Use a finite rooted tree of arity two or three, nested nonempty label holdings, their entry cover numbers, and the pinned stock normalizer. Vary child order and the presentation of the global palette while tracking labels and sites in fixed physical coordinates. A signed edit specifies the site, label and gain or loss. An anchor specifies a ternary vertex, an unordered pair of its children, and a label shared by that pair. The worker tests for an anchor exactly when the ternary vertex has cover number two. The statements below concern prefixes through the first such read. [Original selector and recursive worker](../../../../demos/v16.52-recursive-ternary-composition/producer.py#L81-L124)

1. **Possible first anchors.** Take every ternary vertex of cover number two with no such ancestor. At each, list all pairs of children and all labels the pair already shares in the initial table. The resulting list, in physical coordinates, is exactly the set of attainable first anchors.
2. **Required edits for a chosen anchor.** Follow the ancestor path to its vertex. At a rank-one ancestor, the routine first gives each immediate child every label then held by that ancestor. Collect every missing incidence that this expansion supplies. Compute the next path vertex's palette from the expanded row if its parent has rank one, and from its initial row otherwise. The collected gains are precisely the individual signed edits common to every presentation giving the chosen first anchor.
3. **Required edits without prescribing an anchor.** Intersect these sets over the possible first vertices. An empty intersection allows the possibility that different presentations each require some gain at different locations. Existence of an entirely empty prefix is the stronger condition that at least one chosen vertex has an empty required set.

**Proof.** The selector runs before descent at a ternary vertex of rank two. Earlier descent can only occur through ancestors of rank one or rank equal to their arity. At a rank-one ancestor the initial expansion modifies only immediate child rows. At a full-rank ancestor the replacement operations run after its recursive child calls. Work in an earlier sibling subtree, including its final child-row trim, is disjoint from the next subtree. Thus no earlier edit can reach a strict descendant of the first anchor vertex. The holdings of the children it tests are still their initial physical holdings. On this ancestor path no earlier anchor has reordered labels. The local palette is obtained from the global order by restriction, and includes every physically shared child label.

Conversely, put the path child first at each ancestor of a candidate vertex, put the selected pair first at that vertex, and place the desired shared label first in the palette. The unchanged worker realizes that anchor. Along this direct descent the only primitive edits are the listed rank-one expansions. Every presentation reaching the vertex already had to execute those expansions, since the ancestor performs them before visiting any child. Their operands at that point are independent of earlier sibling work. This proves the exact intersection and the loss-free realization. For the factual anchor, keep its child order and the global palette fixed, changing only ancestor child visits. This preserves the sequence and values of all support reads inside the original selector.

**Occurrence assumption.** Calling the normalizer and performing its rank-one expansion are inherited software behavior. Merely holding the starting table already meets its measured rank and nesting constraints. Those constraints also permit staying there. The theorem classifies events conditional on running this worker. It gives no autonomous requirement to begin.

## Archive and read trace

All 7,236 certified inputs were inspected. For each of the 5,748 with a ternary anchor, the program replayed the original prefix against the certificate, checked the real selector's child reads against initial holdings, and reached the same anchor in the original program with identical ordered child reads and zero earlier losses. It additionally realized all 16,956 predicted case–anchor combinations by the direct descent. These replay checks end at the first selector, before its child-processing loop. They make no assertion about later equality under that presentation change. [Trace code](anchor.py) · [Counts and traced examples](anchor.json)

| Quantity | Archive cases |
|---|---:|
| Any edits before the first anchor in the stock run | 1,782 |
| Any losses before it in the stock run | 1,166 |
| At least one such loss transferred positive original grade | 964 |
| Exactly one possible physical first anchor across presentations | 1,050 |
| Some specific gain mandatory before every possible first anchor | 921 |
| An anchor reachable with no prior edits at all | 4,815 |
| Every presentation needs an edit, but no individual edit is common to all | 12 |
| Exactly one missing root-child incidence at a rank-one root with a later anchor | 96 |

Case 121 demonstrates the distinction directly. Before the stock selector reads shared label 1 at children 6 and 7 of vertex 5, label-1 originals from sites 2, 3 and 4 flow into site 1; four originals then flow from 1 to root 0. Visiting vertex 5 first gives the identical selector reads at the unchanged initial table, with **zero** edits. We also enumerated every child and palette presentation in cases 121 and 156, 432 per case, independently combining their observed edit sets. Case 121 has two possible anchors and no shared required edit. Case 156 has two possible anchors and one common first edit, gain label 1 at site 9. [Complete enumeration](orders_check.json) · [Code](orders_check.py)

## An unchanged receiver read after a unique gain

For each of the 96 unique root gains, compare the registered initial table to a second preparation in which the sole missing incidence is already held. Root rank one, all other ranks, nesting, and the root palette are preserved. These are two invocations of the original program with its default order. The modified preparation differs by **one original at the source**. In the first arm a gain creates zero original units there under the accepted P1 accounting.

After expansion, the entire physical holdings table and the complete remaining physical edit sequence matched in every pair. The stock parent actually read the affected child's current label list in its support call and passed the affected label into that child's recursive normalization. The captured label list and child input were identical in each pair. We also compared the complete producer call, line and return sequence from the end of root expansion through return. All 96 pairs matched. Temporary diagnostic path lengths count the extra initial gain in the first arm.

| Fate of the original present only in the second preparation | Paired runs |
|---|---:|
| The child retains it through return | 64 |
| The same later child-to-root cut delivers it, with identical pre-cut parent identity sets | 32 |

Every original common to the two preparations followed the same owners after alignment. In the 32 later-loss pairs, the additional unit stayed at the root after delivery. The inherited typed P1 aggregator was evaluated on the two live source states at the cut. The audited worker has no grade argument at this read or at its stock cut decision. An unchanged branch and equal holdings can coexist with different formal receiver grades. [Paired runs and original identities](gain_control.json) · [Consumer and typed transfer check](gain_control.py)

In case 156 both arms reach the same immediate cut of label 1 at site 9. Root 0 owns exactly the same two originals just before it, one of each label. In the arm where site 9 just gained label 1 the cut delivers zero and root 0 retains label-1 grade one. In the preheld arm the cut delivers one and the root reaches grade two. The physical holdings after that cut are identical. The two source inventories differ, as required to escape the previously accepted fixed-cut identity theorem at equal parent identities. [Previous theorem and independent review](../local_role_swap/REVIEW.md)

## Test with the original source inventory held fixed

We separately tested the original sibling-compensation question. Match tree, full target rank profile, complete current table, outgoing source and label, and the initial support of that label on the entire tree. Allow arbitrary initial differences on other labels. For each matching group we count unordered pairs of visits, including different visits within a single run. The final column asks whether different amounts reached a parent that already held equal grade of the transmitted label. Equality of all parent grades is a stronger condition.

| Cohort, default worker presentation | Inputs | Matched visit pairs | Different amount sent | Of those, equal parent grade for that label |
|---|---:|---:|---:|---:|
| Certified v16.52 runs | 7,236 | 26,391 | 460 | 0 |
| All three-label shape A preparations of root rank two | 5,910 | 1,479,648 | 32,642 | 0 |
| Remaining three-label shape A preparations | 15,013 | 27,161,425 | 0 | 0 |
| All three-label balanced seven-site binary preparations | 6,241 | 3,402,009 | 0 | 0 |

The two shape A rows partition all its nested three-label tables with full root. The archive is a separately defined cohort. We also tested all 71 nonidentity combinations of shape-preserving sibling permutations and label orders on each rank-two shape A preparation, keeping the physical starting table fixed. The 419,610 directed presentation comparisons gave 547,764 matching visits. In 8,204 the amount differed, and in none of those did the parent grade match. These finite results leave open other programs or histories. The accepted three-site constructed example already proves the effect is possible under primitive admissibility alone. [Search](search.py) · [Archive](campaign.json) · [Shape A rank two](rank_two.json) · [Other ranks](other_ranks.json) · [Balanced tree](balanced.json) · [Presentation controls](presentation.json)

## Scientific consequence

A contraction in an earlier sibling cannot be a necessary input to the first v16.52 ternary selector. Any proposed presentation-independent origin for that read has to account for this loss-free realization. For the receiver question, case 156 gives a concrete pair on which to test an inherited consumer: the same receiver, the same prior identities, the same holdings after the cut, and different formal grades. A qualifying next result would identify an original operation that actually takes the affected receiver state as an operand and produces different retained output, with the source acquisition and invocation premises identified separately. The first internally required contraction and downstream use of an occurrence record remain open.

## Reproduction

Run from this directory with CPython 3.12 (reference run 3.12.16). Diagnostic line-event counts and digests are interpreter-sensitive. The common loader uses the pinned stock producer, certificate, independent verifier, prior original-unit replay and typed pruning code. [Initial registration](PLAN.md) · [Registration for the subsequent paired gain test](GAIN_PLAN.md)

```bash
set -euo pipefail
src="$(git rev-parse --show-toplevel)/ResearchHistory/UQCF-GEM/demos/v16.52-recursive-ternary-composition"
for cohort in campaign rank_two other_ranks balanced
do
  python3 search.py "$src" .. "$cohort" | cmp "$cohort.json" -
done
for analysis in anchor orders_check presentation gain_control
do
  python3 "$analysis.py" "$src" .. | cmp "$analysis.json" -
done
```

The exact mandatory-gain classification and the exhaustive order checks were developed after the initial search registration. The already-held comparison was registered after identifying the 96-case cohort and before running that comparison. Independent review of this follow-up is requested.
