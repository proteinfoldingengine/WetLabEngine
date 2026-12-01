# When a sibling determines the receiver's surviving label

The isolated rank-one star can keep its shared label or substitute either of two alternatives after exactly the same source cuts. The recursive worker supplies a constructive comparison: in a seven-site parent, a sibling's retained holding uniquely determines the receiver's compact label across all tested presentations. An exact deletion-only control identifies the remaining premise. Legal pruning can stop with every tip still holding the old label unless the receiver root must also become compact.

## Isolated star: a complete match up to the substitution

Use physical leaf holdings {0,2}, {1,2}, {2} (indexed state 34 in the identity presentation, v16.43). The unique common covering color is 2. With fixed physical leaf order, the first two primitive edits always remove 0 at leaf 1 and 1 at leaf 2. Every leaf now holds only 2. The original normalization keeps that state when 2 is first in the palette. If 0 or 1 is first, it adds that label to all three leaves, then removes 2 from all three. These are genuine separately indexed stock paths. The physical preparation, both signed edits, and every owner record obtained from them by the same physical update agree at the decision. Palette order changes the implicit canonical endpoint. This comparison does not claim identical endpoints.

For a nonempty rank-one star let C be the intersection of its leaf supports. The worker picks the first member c of C in the palette order. It removes every other membership at each leaf in palette order; at the end all leaves hold c. It then renames c to the first label of the ambient palette unless that is already c. The entire physical opening word is invariant under palette permutations with fixed leaf order exactly when C is a singleton and every leaf has at most two labels. Indeed, competing common labels can be made the survivor by placing either first, changing the end of the trim. With one common label, two extras in one leaf can be transposed, swapping their deletion order. With at most one extra there is nothing to choose. For any change from uniform c to uniform b the least primitive edit count is twice the number of leaves, by membership-bit distance and the add-all-then-remove-all path. Return is already admissible.

Independent comparison with the original compressed certificate covered 20,801 rank-one indexed inputs and 426,400 palette presentations across all eleven domains. Exactly 2,476 inputs had invariant opening words, including 2,444 with at least one loss. At every input each physical endpoint label occurred in (k−1)! presentations. Both focal inputs (34 and #223's 114) also replayed in the pinned worker. In the unordered preparation for 34, exchanging leaves 1,2 while exchanging labels 0,1 preserves the data and exchanges the two candidate new labels. It also preserves the original-unit structure at the uniform boundary up to isomorphism. It does not preserve the *ordered* opening word, but the three stock outcomes already share that word. This rules out recovering every ordered stock outcome from physical history alone. [Census](results.json)

## Parent constraint: the native branch reads the sibling

Use the v16.53 ternary parent with three children: source leaf S, receiver branch R with three tips, and reference leaf D. The top holds all four labels. S holds b, D holds 3, R holds {0,1,2}, and the three tips initially have the same holdings as in case 34. The initial cover ranks, directly measured, are two at the parent and one at R. The original normalizer is invoked with those ranks. The input arms b=0 and b=1 can be reached from one common preparation S={0,1} by deleting the other membership at S. These source contractions are legal choices used to prepare the arms. The enclosing worker does not initiate them in this test.

**Proposition.** At the boundary where R's own root and tips have compact width one, keep S and D unchanged, forbid new labels at R's root relative to its initial palette, and preserve the parent rank two. Then R's unique label is b. The three child roots are singletons, so their cover rank is their number of distinct labels. The candidate at R must be b or 3. Of these only b belonged to R. Nesting forces all tips to share b. This proof holds for any number of nonempty receiver tips. It identifies a boundary, without specifying an individual next edit. Admitting 3 at R's root gives a second exact solution; allowing rank three permits R to keep 2 when b is 0 or 1.

In the unmodified producer the only overlapping root pair is S and R, and its only common label is b. Consequently its anchor search returns b whatever the presentation. It places b first in the local palette passed to R. Inside R the rank-one worker expands memberships and trims to that role. The parent trims surplus labels at R itself after the recursive child call. At that boundary the whole receiver stores exactly b. This is a different original routine on a larger input, not the isolated star retroactively supplied with a target.

Each of the three arms passed all 864 presentations (six root-child orders × six receiving-leaf orders × 24 palette orders) with the original path verifier. All 2,592 complete paths were checked against their presentation-specific canonical endpoints. The whole receiver first reached compact b at edit 12 in every run. For b=0,1 the two tips initially lacking b gained it before losing 2 and kept it through that boundary (3,456 tip observations). The expansion actually exposes all three receiver labels at every tip in every arm. Thus it is the **surviving** label that is source-selective. In the b=2 control the recipient tips also undergo temporary edits. At full outer return the original b remained at the whole receiver in only 216/864 presentations per arm. These are controlled executions on constructed inputs. [Parent evidence](parent.json)

## What compaction adds beyond pruning

Impose nesting, both exact ranks, and the same fixed sibling and receiver-root palette boundaries. With deletions alone, the initially singleton third tip must keep 2; rank one then forces every other tip to keep 2. Nesting retains 2 at the receiver root. Parent rank two additionally requires b there. Every other surplus occurrence can be removed from tips before roots. Hence the unique deletion-minimal receiver has root {2,b} and tips {2},{2},{2}. For b=0 or 1 this is a legitimate terminal result of maximal exact pruning, different from the compact stock result.

An exhaustive search on this receiver reached six downward states per positive arm and found exactly that terminal table. With gains allowed, the compact b endpoint is eight primitive edits away by 336 shortest paths in each positive arm. Some start with a deletion and some with a gain. For b=2 the distance is four with six shortest paths. The stock worker uses twelve edits in each arm. No edit-minimization premise is needed. [Exact finite search](minimality.json)

The derived part is the surviving substitution and its receiver-wide destination under original parent compaction. The endpoint label need not be supplied in this comparison. Exact rank and the existing holdings permit a pruning-only alternative; they do not by themselves require activation of the compacting worker. The initial tree, constrained boundary, prepared source arm, and invocation remain inputs. No claim of an event receipt distinguishing a cut from prior absence or of a new autonomous launch.

## Reproduction

Set STAR and PARENT to the pinned v16.43-star-fiber-classification and v16.53-four-child-boundary demo directories in this checkout. From this directory:

```sh
set -e
python3 check.py "$STAR" "$STAR/evidence/science/scientific/CERTIFICATE.json.gz" > /tmp/sub-star.json
cmp results.json /tmp/sub-star.json
python3 parent.py "$PARENT" > /tmp/sub-parent.json
cmp parent.json /tmp/sub-parent.json
python3 minimality.py > /tmp/sub-minimal.json
cmp minimality.json /tmp/sub-minimal.json
```

The three prospective registrations precede their corresponding runs. The first program verifies the original certificate digest before evaluation. The parent experiment is independently checked by the inherited verifier; independent scientific review of this follow-up is pending.
