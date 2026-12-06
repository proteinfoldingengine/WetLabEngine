# One binary distinction determines a contraction at identical holdings

One original v16.52 invocation revisits the same complete physical table with the same measured entry ranks, tree, presentation, receiving leaf, pair of labels, replacement helper, caller line and saved site list. Leaf 8 holds both 3 and 4 on each visit. On the first visit it just gained 3 and loses 4. On the second it just gained 4 and loses 3. At this boundary the identity of the incoming gain is sufficient to determine the next contraction without a program phase, path index or choice of leaf. The two visits prove that any predictor correct on both needs at least two distinguishable inputs beyond the shared data.

This is a result about the direction of a replacement already in progress. The stock helper receives the ordered operands before the gain. The experiment identifies what an occurrence record would need to tell a receiver at this boundary. The archived helper has no observed writer of that record at the gain or at an earlier cut.

## Same invocation, same physical leaf

Both observations are in certified case 5894, tree J, full entry rank vector (2,2,3,2,2,3). Frame numbers locate the evidence and play no role in the inference. The complete table is [76417,40983,24615,6031,451] at both frames. The helper has scope {8}, and the native list named used is [8] in both.

| Original frame | Physical gain at leaf 8 | Holdings at leaf 8 | Next original contraction there |
|---:|---|---|---|
| 21 | Gain 3 | {3,4} | Lose 4 |
| 35 | Gain 4 | {3,4} | Lose 3 |

The receiver is a single physical leaf, so there is no remaining site selection at either of these two cuts. Each occurrence originates in the same stock disjoint transport caller and line. The two invocations of the replacement helper receive opposite ordered role pairs. [Original operand and receiver evidence](consumer.json)

## What can be reconstructed inside any stock replacement

Fix the scope and the unordered pair of role labels. For the proof, call the source x and the destination y. At entry the destination is absent in the scope. The original helper saves the list U of sites carrying x, copies y to each member of U, then erases x in reverse traversal order. Write X and Y for the current sets of sites carrying those labels in the scope.

Throughout the call, **U = X ∪ Y** as a set. Copying leaves all original occurrences of x in place. Erasure begins when y occupies every site of U. No other site is edited. The saved order in used is also reconstructible by restricting the supplied tree traversal to U. Consequently this saved list carries no independent record of which role arrived.

Given the orientation, the complete outstanding additions are precisely y on U minus Y, and the complete outstanding removals are x on X. These sets require no presentation order. The exact next stock site on a multi-site support does depend on its supplied traversal. When the current edit just completed was a gain of j, j is the destination. When it was a loss of j, j is the source. Thus an actual signed transfer edit together with its unordered pair recovers the orientation at every non-entry frame. At full overlap a binary choice of which role arrived suffices. The lower bound above applies to a single active replacement at full overlap with its unordered pair and scope known.

All 7,236 original physical paths were replayed exactly. Across 48,969 replacements, the live union reproduced the stored support at all 248,045 local frames. The preceding physical edit recovered the ordered roles at all 199,076 non-entry frames. At all 48,969 full-overlap frames the last gain identified the subsequent loss label. [Complete operand census](operand.json)

## Cut versus prior absence

The marked source is label 0 at site 10 in the archive comparison. Cases 5895 and 5894 start with identical holdings elsewhere, identical entry ranks and the same presentation. In 5895 the original ternary reader at node 9 sees the extra membership and selects label 0 on children 10 and 11. In 5894 it selects label 3 on children 10 and 12. The difference is already readable before the cut. After 20 matching edits elsewhere, 5895 removes 3, restores 3 and removes 0, all at site 10. From that cut onward its **entire 76-edit suffix** equals the control suffix beginning at frame 20. The complete local edit histories at both leaves 8 and 12 agree, including the two opposed leaf-8 contractions above. Comparing different visits across the two runs would misattribute the difference to the source cut.

A read-only intervention hid just the extra membership during the actual anchor selection in 5895, then restored the unmodified physical table before subsequent processing. The original reader chose 3 in place of 0. Its altered 97-edit path passed the separate verifier, and both remote leaf histories were unchanged. Showing a spurious membership to the reader in the absent arm switched the anchor in reverse but produced a path rejected for state admission. This asymmetric control establishes sensitivity of the reader to the visible presence. The failed arm supplies no admissible continuation. [Reader intervention and four matched visits](consumer.json)

## How often do the effects survive physical alignment?

The first census grouped visits by physical tree, complete rank vector, palette size and entire labelled table. The v16.52 campaign uses the same default physical traversal and label order inside each group. Of 187,935 table groups, 7,800 had two distinct outgoing edits. Sixty-four groups also admitted two inputs differing in just one membership, with a factual cut versus never-held absence up to the compared visits. Two such complete tables gave different edits at the same remote leaf. All four visit pairs at those two tables came from 5895/5894. The common suffix explains all four.

For the stricter test, project away only the marked initial membership on the factual physical prefix and require the entire sequence of tables to match the control up to the actual first cut, including the order of every other edit. Then compare every subsequent edit.

| Domain | Single-membership input pairs | Matched physical prefixes through the cut | Identical complete suffix | Different suffix |
|---|---:|---:|---:|---:|
| Registered v16.52 preparations | 305 | 12 | 12 | 0 |
| All admissible three-label seven-site starts with parent rank two | 22,290 | 7,371 | 7,284 | 87 |

In **every one of the 87** the initially absent arm first gained and lost exactly the marked membership, returning to the common table. Its remaining physical path then matched the factual suffix exactly. There was no change at any other cell in these aligned suffix comparisons. The seven-site test covered all 5,910 admissible starts under the specified ranks and palette. All completed paths passed the independent support-set and primitive-edit checks. [Archive census](campaign.json) · [Seven-site census](prepared.json) · [Archive alignment](aligned_campaign.json) · [Seven-site alignment](aligned_prepared.json)

A separate comparison removed only edits of the marked membership from each complete physical edit sequence. Among the 305 archived pairs, all 147 first disagreements on other memberships began before the factual cut. In the seven-site domain, 4,578 began before it and 1,952 involved a source never cut. The remaining 15,760 pairs had identical sequences on all other memberships. A held-out test used each of the 603 minimum-width compact reversal seeds across all five original tree shapes. All 2,289 admissible single additions passed verification. Of those, 1,889 had an identical sequence on other memberships, 284 first diverged before the cut, and 116 diverged with the source never cut. There were zero first post-cut disagreements on other memberships in any of these three finite comparisons. A difference already visible before a cut can still affect later operations; this test classifies the first difference. [Registered pairs](remote_campaign.json) · [All seven-site pairs](remote_prepared.json) · [Nested held-out controls](nested.json)

## What would advance the launch question

The partial result supplies a precise test. Look for an existing operation that writes the direction onto the receiver when the event actually occurs, keeps it distinguishable after the live label sets coincide, and exposes it to an unchanged consumer in matched histories. For a source cut, require that changing its occurrence under equal ranks and equal receiver prior changes the consumer's output. The saved site list examined here is fully determined by current holdings and the supplied scope and pair. The ordered operands already exist before the relevant gain, and the first ternary reader in the focal source test reads the original presence.

## Reproduction

The six prospective registrations precede their respective runs. The stronger alignment, read intervention and operand tests are follow-ups to the initial census. Counts of visits and pairs include overlapping histories and are not counts of independent observations.

Run ordinary Python 3 from this directory. The earlier observer is in the sibling locked_clearance directory on the same PR.

~~~sh
set -eu
base=$(git rev-parse --show-toplevel)/ResearchHistory/UQCF-GEM/demos/v16.52-recursive-ternary-composition
out=$(mktemp -d)
for mode in campaign prepared; do
  python3 census.py "$base" "$mode" > "$out/$mode.json"
  python3 alignment.py "$base" "$mode" > "$out/aligned_$mode.json"
  python3 remote.py "$base" "$mode" > "$out/remote_$mode.json"
done
python3 consumer.py "$base" ../locked_clearance "$out/campaign.json" > "$out/consumer.json"
python3 nested.py "$base" > "$out/nested.json"
python3 operand.py "$base" > "$out/operand.json"
for name in campaign prepared aligned_campaign aligned_prepared remote_campaign remote_prepared consumer nested operand; do
  cmp "$name.json" "$out/$name.json"
done
~~~
