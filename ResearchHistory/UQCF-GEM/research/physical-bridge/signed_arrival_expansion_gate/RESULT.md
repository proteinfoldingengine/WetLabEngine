# What can a signed arrival release?

On the site-7 input from #260, both proposed copies are permitted in all 18 legal one-edit predecessors as well as at the endpoint. Ten of the arrivals make site 7 the only singly represented maximal proper holding in #260's classification. The permissions for its two copies are already present in those ten cases. Site selection and the onset of permission therefore have different histories here. Whether an existing process acts on either distinction remains open.

## A restriction on newly permitted edits

Use the pinned universal signed menu for a finite table of nonempty holdings with one full root. Consider one legal single-label edit at site A that stays within this domain. Hold a different nonroot site R fixed. A *newly permitted* edit is absent from the pre-edit menu and present in the post-edit menu. All such edits at R have the same label and direction as the incoming edit.

For a gain of label b at R, b must be absent at R. Its blockers are the other holdings that contain R's holding and lack b. For a loss of b at R, b must be present and R must have size at least two. Its blockers are the other nonroot holdings contained in R's holding that carry b. The nonroot condition on blockers follows the archived loss guard. Equality is included in both subset tests.

Every permitted edit preserves every pre-existing inclusion between sites. A gain at A must be present in every old upper holding of A. A loss at A must be absent from every old lower holding of A. Other inclusions are unchanged. Thus an existing blocker cannot cease to be comparable to R. For a move at R to become legal, the edited site must have been the only blocker, and it must gain the missing b or lose the protected b, respectively. Conversely, if the legal edit at the only blocker does this, that blocker clears. No other site changes and none can become a new blocker relative to the fixed R. This proves necessity and sufficiency, including with equal holdings. A different-label or opposite-sign edit may change other aspects of eligibility or suppress a competing option. Neither case is a new direct permission for that move.

By iteration, a sequence containing only removals cannot newly permit a gain at a receiver that stays untouched. The site-7 copies concern different labels, so a single remote edit cannot newly permit both. The 18-predecessor result below is stronger for this input.

## Checks fixed before running

The worker is the actual while-loop from the archived unbounded worker at `57f1af8cd95c878d4102c103eddef7e4411045cd`. The experiment starts that loop once per arm. A passive Python call observer records the unchanged advance function's returned table. We supplied no second instruction to that worker.

| Nonroot masks, fixed full root 15 | Prediction | Observed writes |
| --- | --- | --- |
| 3, 7, 2, 4, 2 | Two successive removals | Site 0 loses bit 1, then site 1 loses bit 1, then the loop stops |
| 3, 7, 2, 4, 3 | No writes | The loop stops at its initial state |

In the active arm, site 0 initially protects bit 1 at site 1. Its own loss removes the last protection. In the idle arm the last holding also protects the bit at site 0. The added bit belongs to the preparation. The example gives a conditional action/idle distinction inside the same supplied invocation. A separate gain control on masks (1,3,5), full root 15, supplies a bit-2 gain at the third site and opens a bit-2 gain at the first site.

| Exhaustive four-nonroot-site panel | Tables | In-domain signed edits | Newly permitted remote gains | Newly permitted remote losses | False positives / negatives |
| --- | ---: | ---: | ---: | ---: | ---: |
| Three labels | 1,296 | 3,072 | 0 | 0 | 0 / 0 |
| Four labels | 38,416 | 261,888 | 28,800 | 28,800 | 0 / 0 |

The counts of releases are ordered pairs of an arrival and a newly permitted edit at a different site. Every predicted pair agreed with the pinned pre/post menus. The three-label panel gave only negative cases. We separately registered the four-label extension after learning this and before running the larger panel. The enumeration used every ordered nonroot tuple of nonempty proper holdings, including duplicates, and excluded transitions making a second full root. The theorem is a statement about the signed menu, independent of any run schedule.

## What the site-7 worker does

Four incoming edits touch one of the two copy targets and fourteen touch neither. Both gains (site 6, bit 1 and site 10, bit 4) are legal before and after every arrival. We also started the unchanged unique-loss loop at every predecessor. Seventeen runs make no edit. One makes a different removal, at site 2, then stops. Zero reach the working frame and zero perform either gain. On the frame itself the loop sees two possible removals and stops. The trace and all 18 predecessor comparisons are in result.json.

We traced the separate writer in the pinned v16.53 producer (3ec4aa66e2ce5d3080c664a4626496796abf899d). On the binary site-7 example, normalize enters _normalize. When the supplied coordinate is one the branch at producer.py lines 147–151 fills missing child labels. A running enclosing normalizer can invoke a child at lines 162 or 223, conditional on an exact parent and its supplied tree, palette and traversal. #259 already observed the two writes in one such invocation. The archived one-edit advance just returns the edited rows. Neither it nor the tested loss loop contains this recursive entry. The candidate loss worker cannot drive the copies through the hypothesized release of a missing gain permission. This leaves open any mechanism that reads existing permission or another retained distinction and starts a gain-capable operation.

## Replay

Use Python 3.10 or later. From a checkout of this study, the following commands read the two exact historical blobs into a temporary directory, reproduce the full result and compare it byte for byte. Fetch the named archive commit if the checkout is shallow.

```bash
study=ResearchHistory/UQCF-GEM/research/physical-bridge/signed_arrival_expansion_gate
archive=ResearchHistory/UQCF-GEM/research/physical-bridge/holdings_only_causal_pair
ref=57f1af8cd95c878d4102c103eddef7e4411045cd
work=$(mktemp -d)
git show "$ref:$archive/study.py" > "$work/study.py"
git show "$ref:$archive/unbounded.py" > "$work/unbounded.py"
python3 -B "$study/study.py" "$work" > "$work/result.json"
cmp "$study/result.json" "$work/result.json"
```
