# A physical cut determines the peer, and retained ownership can identify it from a single table

In all 13,706 disjoint-child exchanges in the original v16.52 campaign, the last physical cut of the first transfer identifies the next receiving child and the label it gains. In 5,348 exchanges the current holdings and the inherited original-grade assignment suffice without the last edit. The latter test scanned every frame, including input and return. It was given the fixed tree and the entry rank vector measured from the input. It received no slot, branch, program phase, ordered role pair or next receiver.

The original worker also has a concrete writer and reader. It stores a child's new role after completing a transfer and later samples that value for delivery to another child. A controlled change to that read produced 429 different paths that passed the original independent verifier through the same canonical endpoint. The worker reads stored role values; its code does not read the mathematical grade assignment. The results concern selection during an existing invocation. The first cut that starts it, and a receiver-owned receipt certifying that cut's occurrence against prior absence, remain open.

## The route from a signed cut

At the exchange boundary let P be the parent of the site S that just lost role a. Its entry cover number equals its number of children. All child roots now hold their compact numbers of labels. Role a is absent from all of them. Exactly one pair of child roots overlaps, namely S and another child T, in just one role b. The next physical edit is a gain of a at T. The complete ensuing transfer adds a where b currently occurs in T's subtree and clears b from those sites. Both the receiver T and that set of sites are determined without ordering any candidates. Nesting forces the first gain at the root T. The stock traversal supplies the order among proper descendants.

To see why, consider two disjoint compact child roles just before an original exchange. Its first leg substitutes b for a at S. After the final loss of a at S, b is held at S and at its previous child T. All other child-root roles retain their previous owners. The second leg uses the captured a on b's footprint at T. This proves the forward implication for every such stock exchange. The previous cut also distinguishes S and T when the holding table is symmetric under their interchange.

The converse was tested directly over all 263,927 physical edits in the 7,236 certified runs. Among 148,906 losses, the predicate above found precisely the 13,706 observed first-half completions. It made zero additional predictions, missed none and predicted every subsequent peer edit set. For 6,789 transfers that set covered more than one site. Scoring the separately specified stock traversal reproduced the exact ordered word in all cases. A second implementation verified the receiver from the compressed certificate without importing the worker or the first checker. [Route census](route.json) · [Independent check](recheck.json)

In case 3494 one invocation reaches the same complete table [14335,10881,123009] twice. Losing 2 at site 8 is followed by a gain of 2 at site 9. At the other visit, losing 2 at 9 is followed by a gain of 2 at 8. There are 295 such visit pairs with identical table, missing and shared roles, parent and unordered child pair. In every pair the individually tracked original custody differed, including at the paired roots. Thus these pairs demonstrate ambiguity of holdings alone. [Token-by-token comparison](custody.json)

## A prediction using the present state alone

Retain one original unit per initially held incidence. A gain introduces zero original units. A loss moves the original grade of that label from the deleted site to its still-held parent. On this fixed tree, a site owns positive original grade precisely when its original incidence has never been lost. The original unit at such a site remains there, while a site that loses a label must be empty of that label throughout its proper subtree at the deletion. Subsequent gains bring no original units back down. The two computations here independently use the running intersection of supports and explicit same-label parent transfers. [Agent derivation](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7331787794)

At a compact single-overlap boundary let b be the lone shared label. The first child of the exchange could accept b only because b was absent throughout that child's scope. Its new b therefore has zero original grade. If exactly one of the two roots holds positive original b grade, it is T, the peer. If, additionally, exactly one role a of P's current palette is absent from all child roots, that role is the payload. These tests yield a function of the current holdings and grade on the stated domain.

| Roles missing from P's child roots | Overlapping roots with positive original b grade | Stock exchange boundaries |
|---:|---:|---:|
| 1 | 1 | 5,348 |
| 1 | 0 | 5,613 |
| 2 | 1 | 1,644 |
| 2 | 0 | 1,094 |
| 3 | 1 | 7 |

Across all 271,163 frames the compact single-overlap condition itself occurred at precisely the 13,706 exchange boundaries. The additional two tests predicted both role and receiver at all 5,348 qualifying frames. There were zero wrong predictions, stops or competing parent predictions. The other 8,358 boundaries are outside this joint rule. In 1,651 of those, the positive-grade test still identifies the peer but several labels are absent. The raw-certificate checker rejected the exchanged receiver in all 5,348 positive cases. [Current-state predictor](state.json)

**Case 26.** Parent 1 holds {0,1,2} and has entry cover number three. At frame 6 its leaves 2, 3 and 4 hold {0}, {1}, {0}. The missing label is 2. Leaf 4 retains its original 0, whereas leaf 2 holds a copy with zero original grade. The next stock edit gives 2 to leaf 4, then removes 0 there and transfers its original unit to the parent. Giving 2 to leaf 2 and removing 0 there also restores the entry ranks with admissible primitive edits. Thus the retained state predicts which recovery the inherited exchange takes. Rank restoration and grade conservation by themselves permit both.

**Case 86.** At frame 22 the two singleton children 5 and 6 each hold only 2. All eleven original units have reached the outer root. Giving the missing 3 to either leaf and then clearing 2 restores the entry rank while leaving every original owner unchanged in both alternatives. The registered worker gives 3 to leaf 6 after 3 was cut at leaf 5. This explicitly locates a boundary where the positive-grade criterion has no recipient to select. [Both restorations](route.json) · [Individual custody](custody.json)

## What was actually written and read

In disjoint transport the original routine assigns a slot its requested destination only after the replacement returns. A later exchange samples both involved slots; the sampled role on one child becomes the destination on the other. In case 86, leaf 5 replaces 1 by 3, and its slot takes value 3 at frame 20. The parent samples that value. Leaf 5 then gains 2 and loses 3. At frame 22, 3 is absent from every child root, yet the earlier sample supplies 3 to leaf 6. If the same read exposes the stale value 1 instead, leaf 6 gains 1. The counterfactual preserves the complete physical prefix through frame 22 and ends at the same verified canonical table after two additional edits. This is a targeted read intervention. [Both physical paths](focal.json)

There were 9,824 cross-child reads from previously written slots. On 4,050 of the corresponding peer replacements, the ensuing outgoing cut moved at least one original unit at the peer. This includes 2,147 for which the writing transfer's own outgoing cuts moved zero original grade. By contrast, re-reading a committed slot as the **source on that same child** always clears a label that was absent there before the preceding write. None of its 24,511 ensuing physical cuts can move original grade.

| Change only one captured role to its previous value | Observed controls |
|---|---:|
| Changed peer gain, full admissible path to original endpoint | 429 |
| Changed peer gain, full admissible path to a different endpoint | 1,484 |
| Changed peer gain, admissible prefix before construction failed | 793 |
| Changed peer gain, some emitted state or move inadmissible | 1,237 |
| No peer edit, admissible prefix before construction failed | 5,881 |

In 128 of the 429 fully verified controls, the factual peer replacement cuts a previously unremoved original incidence. The intervention changes which label the receiver gains. The original exchange had already chosen the participating children and the peer's outgoing role. [Intervention census](peer.json) · [Slot census](slot.json)

In focal case 5894, the second loss at leaf 8 uses the value 3 written to its slot after frame 22. The later read begins at frame 34. Exposing its old value 4 there passes (4,4) to the helper, skips the factual transfer and eventually fails the native vacancy guard. Of the 590 within-invocation overlap pairs with opposite directions under the same physical slot and scope, each compared one previously written slot value with one initialized value. All 590 pairs differed in original custody. [Focal stale-source control](focal.json)

## Value versus occurrence

At the original cross read each compact role has at least one physical leaf in its child with exactly that label. The minimum-width canonical subtree gives those leaves for each child role. Initially its distinct slots occupy disjoint nonempty leaf sets. A completed replacement renames its entire column on the same sites. This preserves each slot's leaf set until a later replacement. The physical leaves therefore reproduce a stored value at the read, given the selected child and slot. Every one of the 27,412 sampled roles met this test, covering 37,326 leaf coordinates.

Across genuine calls there were 269 written-versus-initialized visit pairs at the same complete table, tree, entry rank vector, presentation, parent, ordered slot addresses and read side. In 151 pairs the role removed by the factual writer had never been held at its edited sites in the control prefix. In every pair the peer leg **and the entire remaining physical suffix** agreed. Cases 86 and 88 give the same value 3 from leaf 5 and the same delivery to leaf 6 in this strict comparison. The value captured from the slot survives an intermediate source loss even after the slot itself changes. At the cross read the same value is compatible with either history. [Matched prior-absence controls](boundary.json)

## Reproduction and scope

This is an unnumbered follow-up on draft PR #224. The seven prospective notes record which observations motivated each follow-up. Grade is the typed mathematical lift with unit initial incidences. The stock worker uses its own role slots. All claims about complete coverage refer to the archived v16.52 campaign, and a different initial grade assignment can change the domain of the current-state predictor. The topology, entry ranks and enclosing normalization remain inputs.

Run from this directory using Python 3. Each replay checks the frozen input digest. The independent raw checker imports no producer or shared prediction code.

~~~sh
set -eu
src=$(git rev-parse --show-toplevel)/ResearchHistory/UQCF-GEM/demos/v16.52-recursive-ternary-composition
out=$(mktemp -d)
for name in slot peer focal boundary route custody state recheck; do
  python3 "$name.py" "$src" > "$out/$name.json"
  cmp "$name.json" "$out/$name.json"
done
~~~
