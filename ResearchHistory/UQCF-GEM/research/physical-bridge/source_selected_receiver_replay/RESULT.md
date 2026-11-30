# A single source membership redirects a receiver write in two archived runs

In v16.52 cases 316 and 317, the same receiver subtree starts with exactly the same holdings. Its first write adds label 0 at leaf 7 in case 316 and at leaf 6 in case 317. Both are complete original runs. A third, verified replay isolates the cause to the first of two additions made by the original initializer at a different branch. The outer normalization takes the prepared holdings, tree, palette size and prescribed ranks. Its caller supplies no destination leaf or desired label assignment. The ordered tree, default label priority, preparation mode and call to normalize are inherited inputs.

## Source, receiver and controls

The root's three children are source 1, receiver 5 and leaf 9. Source and receiver each have three leaves. In both registered inputs the rank profile is (2,3,3), the palette has four labels, and the initial receiver holds {0,1,2} at site 5 and {1}, {2}, {0} at leaves 6, 7, 8. The case specification differs only in compact versus inflated preparation. Observing the actual initializer at the end of each eligibility check gives exactly two accepted additions between the compact and inflated states. It adds label 0 to source 1, then to that source's child 2. Every other membership is identical. The independent verifier admits all three states with the same exact rank profile.

| Receiver observation | Registered 316, before the additions | Intermediate, only 0 at source 1 added | Registered 317, both additions |
| --- | --- | --- | --- |
| Ordered labels passed into the receiver's recursive call | 1, 0, 2 | 0, 1, 2 | 0, 1, 2 |
| First receiver write | Add 0 at leaf 7 | Add 0 at leaf 6 | Add 0 at leaf 6 |
| Leaf holdings (6, 7, 8) at receiver return | {1}, {0}, {2} | {0}, {1}, {2} | {0}, {1}, {2} |
| Leaf holdings (6, 7, 8) at outer return | {0}, {1}, {3} | {0}, {1}, {3} | {0}, {1}, {3} |
| Total primitive edits in the normalization | 34 | 21 | 20 |

The receiver readout differs through the completion of all three child normalizations. The intermediate and inflated runs have exactly the same entire receiver-local edit sequence through outer return. The intermediate state actually occurs during the stock initializer. Calling normalize at that intermediate state is an intervention. The two flanking calls, including all of their edits, match the stored campaign paths. Both initial preparations independently reconstruct from the verifier. The receiver index used by the diagnostic only selects the output to inspect.

The root picks the first pair of branches sharing a label and the first label they share. At the registered order it picks branches 1 and 5 in both runs. Their shared labels change from {1,2} to {0,1,2}. Giving the first shared label the first slot in the receiver palette changes the recursive update on that receiver's otherwise identical holdings. The source change at site 2 is outside this read. The sibling pair 314/315 gives a different observable at the same receiver. Its first write changes from adding label 2 to adding label 0 at the **same** leaf 6. The same intermediate-state intervention isolates the source-1 membership in that pair. [Original initializer and normalizer](https://github.com/proteinfoldingengine/WetLabEngine/blob/2b9988887921b38d238ca9acf7bc0753c4ff9dc3/ResearchHistory/UQCF-GEM/demos/v16.52-recursive-ternary-composition/producer.py) · [Receiver replay](replay.py) · [Exact outputs](result.json)

## A later write reads the resulting state

After all children return, the stock caller invokes its original transport on receiver 5. In cases 316 and 317 its first replacement adds the same arriving label 3 to the receiver root. The next addition reaches leaf 7 in case 316 and leaf 8 in case 317. The program enumerates the current sites holding its selected donor. Its donors are 0 and 2 respectively. All these additions and removals were checked against the live supports and the two archived paths. The earlier source choice therefore reaches a second receiving operation. The two arms of this later comparison also differ in the donor passed to that operation.

For the stricter same-donor test, we screened all 2,412 campaign paths with a ternary root of rank two. Among pairs with the same tree, ranks and palette size, 109 pair/receiving-branch comparisons have identical prior holdings throughout that branch, a different root anchor (pair or label), and a different receiver record at child return. Six have just two source membership differences, the minimum in this screen. A pair can contribute more than one branch.

Of these 109 comparisons, 63 have a later replacement at the receiving branch in both arms. No pair has both the same donor and arriving label on the first replacement. Of 91 replacement pairs aligned by ordinal within their respective outer transports, five have the same donor and arriving label. All five address the same sites in both runs. A later reader that holds both labels fixed and changes recipient solely in response to receiver memory remains open in this screen. [Actual calls and counts](relay.json) · [Reader replay](relay.py)

## Ordering and invocation

For each focal pair, the experiment permuted the three root branches and four labels in all 144 presentations while tracking the same physical sites and labels. The stock check and independent verifier ran on the compact, intermediate and inflated states in every presentation. Every difference at receiver return obeyed the preregistered condition. The source–receiver pair must be inspected before the other overlapping pair, and label 0 must precede the two old shared labels. Three branch orders and eight label orders satisfy this condition. The receiver record differs in exactly 24 of 144 presentations per pair. In 12 of 144, both arms make a first local write and its site differs. These are counts of presentations of fixed inputs. They show the extent of reliance on the inherited priority.

One control tests what a successful restart can establish. Case 884 deletes label 1 at site 5 at edit 30 in the original running normalizer. Restarting immediately afterward reproduces **all ten** remaining edits. Restarting immediately before the deletion yields a different receiver record. However, the original outer call chose its root anchor exactly once at entry, with a different branch pair from either restart. At the deletion it was already in role transport. Matching the remaining edits would therefore be insufficient evidence that the deletion launched a fresh root decision. [Timing trace](result.json)

## Evidence and scope

The checked certificate contains 7,236 cases and has SHA-256 `374769815047dbfeebf14cc73b628ca4510dc385075cfb67e440b5a20533f0b9`. The registered inputs and paths were checked against that certificate, and the focal full paths and all ordering controls also passed the independent primitive, admission, excursion and endpoint verifier. In this normalizer the canonical endpoint is fixed by tree, rank profile, palette size and presentation. Distinct local records can drive further edits before converging. The choice to run the original preparation and normalization, their priority conventions, and physical receiver access remain outside the demonstrated result.

From this directory in a repository checkout with the committed certificate, run:

```sh
python3 -B replay.py > /tmp/uqcf-source-receiver-replay.json
cmp /tmp/uqcf-source-receiver-replay.json result.json
python3 -B relay.py > /tmp/uqcf-source-receiver-relay.json
cmp /tmp/uqcf-source-receiver-relay.json relay.json
```

[Initial test](PLAN.md) · [Predicted ordering dependence](ORDER_PLAN.md) · [Downstream test](RELAY_PLAN.md) · [Prior case-266 vacancy comparison](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7283178364)
