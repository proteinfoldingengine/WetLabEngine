# A source withdrawal changes which writes can precede a fixed normalization

This follow-up uses the unchanged [six-site fixture](TERMINAL_RECORD.md), its uniquely decoded tree under the four-child bound, and the v16.26, v16.53 and v16.54 programs. We ask whether a v16.54 packet may run before v16.53 normalization **with the normalization target fixed at the profile measured immediately after the cut**. Holding the target fixed and measuring another target after an intervening write are distinct experiments. The constructions below are exploratory and await independent scientific review.

## Two concrete writes exchange their precedence constraints

The cut removes label 0 at Y or Z. Both historical receipts record a true trigger and an increase in global height from one to two. In the Y arm the affected parent is X, and the measured ranks at (R,X) are (1,2). In the Z arm the affected parent is R, and the ranks are (2,1). The old v16.26 factorizer returns exactly one atomic step for each supplied source-to-post-cut target. Applying it at the reached state with the same state as target returns an independently accepted empty sequence. The trigger field describes the failure of old covers at the parent. The examined factorizer consumes a caller-supplied target, the normalizer consumes a target profile, and the packet dispatcher consumes a case specifying the operation. The factorizer does not call either continuation.

| Supplied elementary packet | Can run first after the Y cut and still normalize to the recorded profile | Can run first after the Z cut and still normalize to the recorded profile |
|---|---|---|
| Add 1 at every site holding 0 | No. Three writes change the profile to (1,1). | Yes. Two writes preserve (2,1). |
| Add 2 at every site holding 0 | Yes. Three writes preserve (1,2). | No. Four writes change the profile to (1,1). |

Every packet itself is accepted in both columns. In the two incompatible cells the subsequent stock normalizer stops at its exact-parent guard. The archived independent path checker separately requires the initial state to have the target profile, so no path with that starting state can certify the frozen job. Normalizing first and applying the same supplied elementary packet afterward passes in every cell. Both possible orders were tested across all 1,440 matched label and sibling orderings for each source and each of the two displayed packets. Precedence here is a condition on completing two whole operations with their specified inputs. The program does not autonomously queue the pair, exclude stopping, or establish an order on arbitrary interleavings of their internal writes.

## Exact test using existing holdings

At an internal site let the rank be the smallest number of labels that together meet every child row. A completed packet copies label u into every row holding v, where u and v differ. The site's rank drops by exactly one if and only if some minimum cover of its children contains both labels. Otherwise it stays fixed.

Proof. No row loses a label. If a minimum cover contained both u and v, one can drop v after the packet since u now hits every row that v hit. Conversely, any post-packet cover can be lifted to an old cover by adjoining v, so the rank drops by at most one. If the rank did fall, a new minimum cover must contain u and omit v. Without u the packet helped none of its labels, and with both labels the cover already worked before the packet. Adjoining v therefore gives an old minimum cover containing the pair. Applying this argument independently at all internal nodes yields the exact start-profile admission test. Each complete packet preserves containment on the tree since the new footprint of u is the union of two ancestor-closed footprints.

The archive already gives the transversal bound and its attainment by selecting a pair in a minimum cover. Here the converse is used to classify *all* packet pairs against the entire protected rank vector. The test characterizes preservation of the normalizer's initial profile. Success of the normalizer's complete construction is checked separately on this fixture. [Historical proof review](../../../demos/v16.54-parent-support-connectivity/INDEPENDENT_PROOF_REVIEW.md)

At X after the Y cut, the children S={0} and Y={1} force the pair {0,1} in the rank-two cover. At R after the Z cut, Z={2} forces 2 and the other two children X and W share only 0, forcing {0,2}. There are no other forbidden unordered pairs in either arm. Exhausting all 20 ordered pairs at the reference presentation gives 16 preserving the target in both histories, two only in the Y history, and two only in the Z history. As an independent finite check of the local mathematical statement, we directly evaluated all 32,767 nonempty families of distinct nonempty child rows over four labels and all 12 directed pairs. Rank dropped once in 190,200 checks and was unchanged in 203,004. Repeated rows do not affect the minimum.

## Applying the full reduction to cover one

We also replayed the earlier M1 layers job with peak two and target one. Its returned terminal endpoint has a label common to the entire network. This forces every internal child rank to one. More generally an all-site cover hits every group of child rows, so its size always bounds every local rank from above. No holdings can simultaneously have all-site cover one and either post-cut rank vector. The terminal endpoint of M1 is also the endpoint of its second generated leg. Statements comparing successive operations pass its terminal holdings into the next call; they do not identify its complete returned path with a path starting at the post-cut state.

| Full operation order | Frozen post-cut normalization target | Normalization target measured on entry |
|---|---|---|
| Normalize, then reduce to cover one | Both calls pass | Both calls pass |
| Reduce to cover one, then normalize | Normalizer stops; exact start is inadmissible | Both calls pass with new target (1,1) |

All 2,880 frozen normalize-first runs passed. All 2,880 packet-first frozen jobs stopped with the original producer's “recursive call requires exact parent” error. A separate exact-start control rejected all of those starting states under the archived path checker. In 480 of 1,440 matched presentations the two full packet terminal states are identical even as named holdings: both equal the original pre-cut prior. A later reader of those holdings cannot recover which target had been recorded.

## If the target is remeasured

Fix the tree, label priority and sibling order throughout. Normalization at the measured ranks has an idempotent endpoint map because the canonical endpoint reproduces the target ranks. The full packet endpoint map for target one has no effect on an input already at cover one. After any packet endpoint the remeasured normalization target is all ones, so its canonical endpoint has the first palette label at every nonroot site and the full palette at R. This is the unique common fixed endpoint for these maps on this carrier. At a common fixed point the packet must have already reached cover one; normalizing its all-ones profile then forces the stated holdings.

From the two prepared cuts, ignoring calls that leave the endpoint unchanged, the packet-first route reaches this endpoint in two endpoint changes, and the normalize-first route in three, across all 2,880 cut/presentation combinations. This describes maximal sequences of endpoint changes under the two tested maps, without requiring the archive to initiate or continue a sequence. Holding a common palette priority fixed matters for the identity of the retained label. Returning the same endpoint does not imply an idle execution: invoking the stock normalizer at that joint endpoint makes 40 verified primitive edits before returning to exactly the same holdings in each of the 1,440 presentations.

## Reproduction

Use CPython with assertions enabled and the parent experiment's dependencies from this directory.

```sh
python -B cut_precedence.py | cmp - cut_precedence_expected.json
python -B packet_admission.py | cmp - packet_admission_expected.json
```

The parent fixture, previously known receiver readout, and erasure on remeasurement were already public. This follow-up tests frozen vs remeasured targets, source-dependent precedence, and the complete local packet-pair test. No fundamental clock, autonomous first operation, or physical interpretation is assumed.
