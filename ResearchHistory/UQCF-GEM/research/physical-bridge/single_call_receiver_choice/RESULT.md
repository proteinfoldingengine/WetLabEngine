# A live count selects restoration or delivery inside one archived call

An originally executed v16.43 normalizer can restore a just-lost label to its source or write it to another leaf in the very next edit. Two comparisons identify what selects the response. Holding the program and presentation fixed, a third leaf's holdings can switch the destination. Holding the entire starting state fixed, leaf order can also switch it. These are complete paths in the original campaign certificate. No second worker, receiver probe or splice is used.

## The state-selected response

The five leaves below are listed in the fixed order the historical worker visits. Each label column also contains the common root. The cover number is the fewest labels hitting all leaf rows.

| Leaf | Restoration preparation | Delivery preparation |
|---|---|---|
| 0 | {2} | {2} |
| 1, remote receiver | {0} | {0} |
| 2, source of the loss | {1,2} | {1,2} |
| 3, changed preparation | {1} | {0} |
| 4 | {1} | {1} |

Both calls measure cover three, first remove 2 at leaf 2, and end at the same physical singletons (0,1,2,0,0). In original record **797**, the next edit restores 2 to leaf 2. In record **4037**, the next edit gives 2 to leaf 1.

After the loss, leaf 0 is the sole holder of 2. Before changing leaf 0, the program reads the current singleton colors and makes a second copy of 2 at the earliest eligible later leaf. An eligible leaf holds a color duplicated elsewhere. When leaf 3 holds 1, leaf 1 is the only holder of 0 and must keep it. Leaf 2 qualifies. When leaf 3 holds 0, leaf 1 qualifies first. The count and search execute inside the same running normalizer, which appends the selected gain to its returned path. [Worker, lines 21–32](https://github.com/proteinfoldingengine/WetLabEngine/blob/0e93d6108a9161aeca384af7e204473816c8ee77/ResearchHistory/UQCF-GEM/demos/v16.43-star-fiber-classification/producer.py#L21) · [Exact paths and census](fixed_order.json)

Across all 2,401 four-leaf and 16,807 five-leaf archive starts with three labels and fixed order, there are zero and seven such matched pairs, respectively. All seven interventions replace a singleton at one third leaf, changing two membership bits. In each delivery preparation the remote gain was already legal before the common loss. The pair shows selection by the current state. A separate four-leaf construction below shows genuine enabling by the loss.

The five-leaf contrast depends on presentation. It holds in 7 of 720 shared leaf and palette orders for this witness (7 of 360 with the named first loss in both arms). Two of the 12 orders giving the focal physical endpoint exhibit the contrast. Starting instead from the common union at leaf 3, {0,1}, the stock call itself generates the three-edit prefix ending in restoration in 11 presentations and delivery in 9. The two sets have no common physical endpoint in that stronger control. [Complete comparison](common_prior.json)

## A loss that makes one remote site eligible

Use four named leaves S={0,2}, J={2}, K={1}, D={0}, with a full root and cover three. Before S loses 2, the only legal single-membership edits preserving exact cover are S+1, S−0 and S−2. After S−2 they are S+1, S+2, D+1 and D+2. Thus D is the only newly eligible site away from the source, and D+2 is the only off-source gain of the released label. This follows from the current holdings and the exact-cover rule, without specifying an endpoint or how to normalize.

**General proof.** On a star with k labels, cover k holds exactly when every label has a singleton leaf. If label j lacks one, the other k−1 labels hit every leaf. Conversely, a singleton {j} requires j in every cover. Consider k+1 leaves consisting of one singleton of each label and one doubleton S={a,b}. Before S loses b, each other leaf is indispensable as the sole singleton of its color. After the loss, the prior {a} leaf D shares that role with S. It can gain any of the k−1 other labels. Every other off-source leaf remains indispensable. Both outcomes of the source contraction yield a unique off-source site in this sense. All 144 indexed three-label doubleton-loss cases passed the graph check. [Exact menus](geometry.json)

**What the stock worker chooses.** With leaf order S,J,K,D and palette 0,1,2, record **1162** takes S−2 and then D+2. With D,J,K,S and the same palette, record **1165** takes the same physical S−2 and then S+2, restoring the source. The presentations start and finish at identical named holdings. After the loss S and D both hold {0}. Interchanging them preserves the current state and physical endpoint. In each call one is the already processed first leaf and the other is eligible for the backup write. The traversal distinguishes them. In a further original control (record **1047**), S starts at {2}, gains 0 and loses 2. These edits take the count of singleton color 2 from two to one and create the need for the backup. A restart at the shared compact state (record **1161**) reproduces the full delivery suffix. For the mixed-source start, the code projects each row to its first label when reading colors. Its input count can therefore agree on both sides of a preparatory loss even when that loss changes exact-cover eligibility. [All four archive records](replay.json)

The common endpoint exchanges J’s and K’s singleton labels and restores both S and D to {0}. A graph search over the 132 exact-cover states gives four shortest continuations of eight edits. The stock worker realizes all four across the presentations with the same loss and endpoint. Every exact-cover path to that endpoint must temporarily make S or D a nonzero singleton: until one does, J and K must continue to provide both nonzero singleton witnesses. Making that spare leaf a nonzero singleton and restoring it costs at least four edits, in addition to the four needed at J and K. Allowing a one-unit cover excursion admits six four-edit shortest paths, all confined to J and K. In that broader move set D+2 was already legal before the loss. [Independent graph search and routes](geometry.json)

## Extent of order independence

Every one of the 144 presentations of the four-leaf witness starts with a loss at S. Half release 2, half release 0. Among the 72 releasing 2, 16 next send 2 to D, 16 restore 2 at S, 36 add 1 at S or D, and four end immediately. These are enumeration counts. The worker supplies no probability law.

Over the entire four-leaf, three-label domain (345,744 presentations), 168 starts have one signed first edit across all presentations. Zero force two consecutive signed edits at different sites. Of 9,696 groups conditioned on a particular observed first loss, 1,080 have a unique next signed edit at a different site. All 1,080 second edits are losses that were already legal initially, and every pair occurs in the opposite order in an original presentation. No such group forces immediate delivery of the lost label. [Census](census.json) · [Reverse-order check](geometry.json)

## Archive and reproduction

The original GitHub Actions [run 36797815686](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/36797815686) produced artifact 11134507084. I downloaded the 66,625,051-byte ZIP and matched its recorded SHA-256, `b08a46a74f104eaa85bf09895ea0d9d304f60f250b624135e34069ed4db6d288`. The extracted scientific certificate matches both the published SHA-256, `f2de35e7f7fea13621c332cae71dbdc69da63cf8dd806827601fa90b07145a25`, and the file used by these scripts. The original verifier checked the complete (4,3) and (5,3) graph entries. The four-leaf replay also regenerated every one of its 2,401 complete paths. [Archive record](https://github.com/proteinfoldingengine/WetLabEngine/blob/0e93d6108a9161aeca384af7e204473816c8ee77/ResearchHistory/UQCF-GEM/demos/v16.43-star-fiber-classification/evidence/ARTIFACT.json) · [Campaign certificate](https://github.com/proteinfoldingengine/WetLabEngine/blob/0e93d6108a9161aeca384af7e204473816c8ee77/ResearchHistory/UQCF-GEM/demos/v16.43-star-fiber-classification/evidence/science/scientific/CERTIFICATE.json.gz)

From this directory in a repository checkout, use Python 3.10+ with its standard library. In a shell with pipefail enabled, each command should finish with an empty diff.

    python replay.py | diff - replay.json
    python census.py | diff - census.json
    python geometry.py | diff - geometry.json
    python fixed_order.py | diff - fixed_order.json
    python common_prior.py | diff - common_prior.json

Each [focal](PLAN.md), [census](CENSUS_PLAN.md), [geometry](GEOMETRY_PLAN.md), [fixed-order](FIXED_ORDER_PLAN.md), and [common-prior](COMMON_PRIOR_PLAN.md) protocol was frozen before its test. This is a retrospective analysis of published original records. The star, initial holdings, invocation, visitation order and canonicalization law remain supplied. The program does make and execute the second choice internally. Deriving the first activation or a unique continuation independent of presentation remains open. This is a different stock worker and configuration from [#195](https://github.com/proteinfoldingengine/WetLabEngine/pull/195).
