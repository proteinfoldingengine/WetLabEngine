# Both star-cut sequences occur from one precursor; neither first cut enables the second

The original v16.43 star normalizer executes both sequences proposed in Q875 from the same physical holdings, in uninterrupted calls with different presentations. Withholding only the first deletion leaves the second physical deletion unchanged in all 36 presentations. The normalizer selected a minimum cover before either edit. This identifies where the two histories diverge and why an observed change in view c alone cannot establish source-to-receiver delivery.

## Data and prediction

There are three labeled leaves with holdings {a}, {a,b}, {b,c}. All labels contain the common root. Only the order of leaves and the order of labels vary. The initial cover rank is two. The default path and the two separately initialized after-table paths were known from the [prior test](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7297651567). Before enumeration, the [registered prediction](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7297918181) specified all 36 presentations and the first-trim omission test. Each factual path ran the unchanged historical normalizer to return. The registered comparison takes its first two physical edits. Physical site and label names are held fixed across presentations.

| First deletion | Second deletion | Presentations |
| --- | --- | ---: |
| a at 2 | c at 3 | 6 |
| c at 3 | a at 2 | 6 |
| b at 3 | b at 2 | 9 |
| b at 2 | b at 3 | 9 |
| b at 2 | c at 3 | 3 |
| c at 3 | b at 2 | 3 |

Every sequence also occurs in reverse. In particular, both focal sequences actually occur from the precursor; a historical run in the default presentation alone missed them. These are new replays of the inherited routine on a state within its registered three-leaf, three-label domain. A presentation is supplied per run. Counts measure presentations.

## What selects the second deletion?

The stock routine first chooses a minimum cover H, then keeps one member of H at each leaf and deletes the surplus. The precursor has exactly two such covers, {a,b} and {a,c}. The two focal after-tables each have a unique minimum cover. On those inputs the stock first deletion is c at 3 or b at 2 respectively in every presentation. The reverse-order examples already show that neither focal pair has intrinsically determined precedence. [Pinned stock worker](https://github.com/proteinfoldingengine/WetLabEngine/blob/5ec0c38891cbd412e439cc7c7c2056bdee33190e/ResearchHistory/UQCF-GEM/demos/v16.43-star-fiber-classification/producer.py#L5-L17)

For the diagnostic arm, skip the literal first surplus deletion once, continue the same sweep, execute the next deletion using the original code and stop at that boundary. In all 36 matched arms the second deletion has exactly the same sign, physical site and physical label. The four tables (initial, first deletion only, second only, both) all have rank two. A physical-set implementation reconstructed the exact prefix and the omission states in every arm. Seven coverage and data corruption controls were rejected.

**General first-sweep argument.** At a leaf v, all earlier leaf trims leave its row intact. The value kept there is the first member of its input row in the already chosen H, under the supplied label order. The surplus list is taken from that row. Thus omitting edits at earlier leaves cannot change any later leaf's first-sweep trim list. Even within one row the stock loop iterates over a list computed before its deletions. Every intermediate table in such an omission retains a member of H at every leaf, so its cover rank is at most the initial rank; since its rows only shrink, its rank is at least the initial rank. This proof assumes a valid initial minimum cover and applies only through this sweep. Later recoloring reads current holdings and falls outside the proof.

**Scientific boundary.** In a deletion-only interval conditioned on the exact profile, the two focal after-states genuinely constrain the next available cut differently. In these original stock runs, an earlier cover and local keep choice already suffice to produce the later cut. No diagnostic reader participates in the factual runs. The stock caller's outer all-starts sweep supplies its start from a state catalog. Its graph builder creates undirected adjacency by testing insertions on enumerated states; the normalizer takes each catalog state, not a specific edge's deletion receipt. This reader is a minimum-cover reader, distinct from the v16.52 ternary overlap anchor. No event-bound first-anchor invocation or physical receiver follows here. [Graph construction](https://github.com/proteinfoldingengine/WetLabEngine/blob/5ec0c38891cbd412e439cc7c7c2056bdee33190e/ResearchHistory/UQCF-GEM/demos/v16.43-star-fiber-classification/graph_producer.py#L44-L79) · [Stock caller](https://github.com/proteinfoldingengine/WetLabEngine/blob/5ec0c38891cbd412e439cc7c7c2056bdee33190e/ResearchHistory/UQCF-GEM/demos/v16.43-star-fiber-classification/producer.py#L38-L48)

From this directory, reproduce the two evidence files with Python 3.

```sh
python3 -B replay.py > /tmp/star-cut-paths.json && cmp paths.json /tmp/star-cut-paths.json
python3 -B independent.py > /tmp/star-cut-results.json && cmp results.json /tmp/star-cut-results.json
```
