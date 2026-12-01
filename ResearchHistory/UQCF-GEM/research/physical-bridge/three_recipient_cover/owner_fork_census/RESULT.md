# What original-unit ownership determines in the star archive

A fixed presentation and the complete current original-unit mass suffice to distinguish all distinct next outcomes in this finite archive. Removing presentation produces a matched counterexample even when the *entire physical history*, physical endpoint, initial owners and every subsequent owner are fixed. In the witness the necessary collective additions can nevertheless be recovered conditional on the inherited label substitution and exact rank.

## Fixed-presentation census

The inputs are all 74,185 indexed original v16.43 normalization paths across eleven star domains. No path was null. We scored 843,398 visits including return as an outcome. For a label z, place an original unit at each occupied site at preparation. A deletion transfers that site's units to the parent; adding a site leaves original ownership unchanged. Every star leaf can lose its own original unit only once. The intersection of its membership masks over the prefix gives the surviving leaf units. All displaced units of a given label accumulate at the root. Therefore current masses can be encoded by surviving masks and displaced counts per label. Keeping the identities of all original units also retains their initial domain. These are mathematical lifts; the worker receives no such mass array.

| Observation (domain fixed, runs pooled) | Observed distinct keys | Keys with more than one next outcome |
| --- | ---: | ---: |
| Indexed holdings | 74,185 | 488 |
| Holdings and total displaced count | 145,160 | 789 |
| Holdings and current mass per label and site | 231,788 | 0 |
| Holdings and all individual original owners | 843,398 | 0 |

Splitting one ambiguous key can produce several ambiguous keys. Counts across rows are not error rates. The complete owner graph includes the identities of initially present units and can implicitly identify the preparation. The anonymous mass result discards those identities. Zero collisions is finite compatibility with an outcome function; it supplies neither an inherited decision function nor an input-independent law. No random sampling or training was used.

Within individual runs, 1,190 repeated-holdings classes across 1,161 runs gave competing next outcomes. The displaced count alone resolves all of them within the same run. This follows from irreversibility once the complete owner result is known: if D is unchanged between two visits in a single run, no original unit left a leaf between them, so every individual owner is unchanged. The indicator D>0 leaves 753 of the 1,190 classes ambiguous. D modulo 2,3,4 leaves 129,20,3 respectively, while moduli 5 through 8 resolve all on this archive. These are diagnostics. A count of updates would have a different definition.

## Same physical past and endpoint, different next leaf

Use all 343 three-leaf three-label physical starts, all 36 presentations each, and compare every pair back in common physical names at first divergence. Require a deletion in the preceding common word. There were 10,026 unordered presentation-pair comparisons with different continuations and the same physical endpoint, of which 7,578 have an addition of the same label to different sites at first divergence. These are comparisons of presentations, not distinct physical preparations. No opposite-sign divergence passed the common-deletion filter in this domain.

In the longest same-endpoint example the leaves initially hold {0,1,2}, {0,1,2}, {2}. Keep the label order and swap only the presentation of leaves 2 and 3. The five common edits are removal of 0 then 1 at leaf 1, removal of 0 then 1 at leaf 2, and addition of 0 at leaf 1. The next actual edit adds 0 at leaf 2 versus leaf 3. Both archived executions end with only 0 at every leaf. The physical signed histories agree exactly through the fork. Hence *every* deterministic provenance update initialized from the same physical preparation and consuming only physical signed edits has the same value there, by induction. Matching the two stock first recipients would require different outputs from that same input. The witness was replayed separately in the original producer (indexed cases 114 and 214); every indexed state of each path matched the archive and the compared physical endpoints matched. This obstruction concerns reproducing both stock sequences. A different law or an additional native physical distinction could select different dynamics.

## Collective action conditional on the substitution

In this example the worker has already chosen to rename covering label 2 to 0. At the common boundary 2 covers every leaf and 0 is missing at exactly leaves 2 and 3. In an endpoint-directed path performing just the five outstanding toggles once each at rank one, the two additions must both precede every removal of 2: as soon as 2 loses any leaf only 0 can cover all three. Conversely any ordering of the two additions followed by any ordering of the three removals preserves rank one. Exactly 12 of 120 orders pass; each recipient is first in six. The unordered set of receiving leaves is determined once the substitution is fixed. This explanatory check followed inspection of the matched witness; it was not preregistered. The outer call and the choice of the ordinary target label are supplied in this implementation.

## Replay

From this directory use Python 3 with the pinned v16.43 certificate (SHA-256 f2de35e7f7fea13621c332cae71dbdc69da63cf8dd806827601fa90b07145a25). The arguments below are paths to the original star demo and its compressed certificate.

```sh
set -e
python3 check.py "$certificate" > /tmp/owner-run.json
cmp /tmp/owner-run.json result.json
python3 pooled.py "$certificate" > /tmp/owner-pooled.json
cmp /tmp/owner-pooled.json pooled.json
python3 orders.py "$certificate" > /tmp/owner-orders.json
cmp /tmp/owner-orders.json orders.json
python3 replay.py "$star_demo" "$certificate" > /tmp/owner-replay.json
cmp /tmp/owner-replay.json replay.json
python3 batch.py > /tmp/owner-batch.json
cmp /tmp/owner-batch.json batch.json
```

The three census outputs reproduced byte-for-byte from fresh processes. The two-worker witness replay and the five-toggle enumeration are separate checks. No contraction or invocation is derived here; independent review is open.
