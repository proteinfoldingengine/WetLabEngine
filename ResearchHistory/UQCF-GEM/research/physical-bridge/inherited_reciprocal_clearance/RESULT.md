# The archived worker generates reciprocal leaf exchanges; one parent deletion can enable the next exchange

All four original v16.54 M9 records contain a reciprocal exchange between the children of two parents. Across the four records the worker pairs ten sets of two physical leaves. All ten pairs keep their exchanged labels through outer return. The parent routine discovers the partner row from the current table and its supplied target. The child routine finds the actual leaves by scanning their current holdings. Fourteen of the twenty participating leaf inputs were acquired earlier in the same run. In six of those fourteen cases the counterpart had never been edited before the exchange. [Archive receipts](archive.json) · [Leaf backtraces](receipt.json)

The result answers two questions raised by [PR #203](https://github.com/proteinfoldingengine/WetLabEngine/pull/203) and the [independent early-dispatch challenge](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7280765213). Reciprocal delivery already occurs inside the inherited program. Its terminal record consists of exchanged singletons. The proposed simultaneous additions in #203 have a different endpoint, and their initiation after outer return remains open.

## An original example with a causal control

In original record **2,393,447** (zero-based), leaf 18 begins with 1, gains 3 at edit 17 and loses 1 at edit 18. Leaf 5 still holds its original 0. Inside a later parent swap, leaf 5 gains 3 at edit 37 and loses 0 at edit 38. Leaf 18 gains 0 at edit 43 and loses 3 at edit 44. At outer return, edit 68, leaf 5 holds 3 and leaf 18 holds 0. The parent target contains parent rows only. It specifies neither receiving leaf. [Primitive histories](receipt.json)

We permuted the singleton holdings below one participating parent immediately before its exchange, holding all parent incidences, the target, the other subtree and the unmodified executing code fixed. In all 16 boundary permutations across the four runs, the physical recipients on the intervened side followed their live holdings. Every frame on the opposite side stayed identical. The intervention pertains to a verifier-accepted segment; the original four examples use uninterrupted historical traces. This establishes which cause the retained leaf controls. The leaf’s current label selects its own participation. The evidence for the label sent to the opposite branch comes from the parent swap and its incoming parent incidence. [Intervention code](receipt.py)

## Why the exchange is reciprocal

Let two parents at a stock swap have size `h` and `h` distinct singleton children each. Write `X = A − B` and `Y = B − A` for the exclusive parts of their parent holdings. These sets have the same size `m`. The stock join adds all incoming labels at both parents before it removes outgoing labels in sorted order. At the first parent, each departure removes the next sorted member of X. The inherited clearance takes the smallest currently unused member of Y, finds the leaf holding the departing label, adds the replacement there, and clears the old label before the parent drops it. The unused incoming set shrinks by one on each such step. The other parent applies the same construction with X and Y exchanged. Hence the j-th X holder acquires the j-th Y, and the j-th Y holder acquires the j-th X. The common labels keep their children throughout. [Stock swap and join](../../../demos/v16.54-parent-support-connectivity/model.py#L63-L91) · [Nested lift](../../../demos/v16.54-parent-support-connectivity/mechanisms.py#L296-L324)

A shared relabeling can change individual partners while preserving reciprocity. All 24 encodings of two exclusive labels per side produced both possible matchings. All 720 encodings of three per side produced all six. With independently reordered deletions, only 2/4 and 6/36 schedule pairs were reciprocal. In sorted coordinates the deletion permutations must be inverses for the two leaf maps to be inverses. A stop after both parent additions gave zero child edits in both diagnostic widths. These schedule controls use the stock clearance on explicitly supplied diagnostic parent paths. [Schedule results](schedule.json)

With one exclusive label on each side there is also a minimum-edit result. Each old exclusive holder must lose its label to permit the parent endpoint, and must gain a label to stay nonempty. At the minimum of two child edits per side all other leaves are fixed. Their labels are already occupied, and the endpoint requires distinct nonempty leaves, so the incoming exclusive label is forced at the old holder. With `m` exclusive labels the minimum allows `m!` assignments per side; the two sides need not be inverse under those endpoint constraints alone.

| Evidence set | Tight parent swaps | Reciprocal leaf pairs | Pairs unchanged from exchange to outer return |
| --- | ---: | ---: | ---: |
| Four archived M9 runs | 4 | 10 | 10 |
| M9 lift applied to all 92 admitted M6 commands, including those four | 255 | 493 | 270 |

The broader panel contains 97 single-label swaps, 78 two-label swaps and 80 three-label swaps. The single-label prediction held in the extended inputs. The four original M9 examples use disjoint tight parents with two or three exclusive labels per side. At every parent-step boundary M9’s child leaves are distinct singletons within each parent. During a clearance only one leaf temporarily holds two labels. Induction on the parent steps proves this for the M9 initializer and successful runs of this lift. The unmodified lift therefore cannot simultaneously realize #203’s rank-four terminal update, which leaves four or six different children with two labels. [Whole-slice checks](exchange.json)

## One membership change makes a previously impossible stock lookup succeed

In archived M6 record **2,064,310** the caller swaps rows 7 and 11, then rows 8 and 11. In the extended nested replay, leaf 36 first changes from 1 to 2. Row 8’s target is `{0,2}`. The unmodified reorder routine, freshly given the complete current parent table and the same original target, behaves as follows. No next row index is passed to the probe.

| Nested edit | Leaf 36 | Parent row 11 | Matching rows eligible for row 8 | Stock reorder from that table |
| ---: | --- | --- | --- | --- |
| 121 | {1} | {0,1,2} | None | Fails before writing |
| 122 | {1,2} | {0,1,2} | None | Fails before writing |
| 123 | {2} | {0,1,2} | None | Fails before writing |
| 124 | {2} | {0,2} | Row 11 only | Reproduces all 16 remaining parent edits |

The sole difference between frames 123 and 124 is the removal of 1 from parent row 11. Undoing that one edit restores a valid nested state and blocks the lookup again. Attempting the same removal while leaf 36 still holds 1 violates containment. In the actual continuation, leaf 27 receives 2 at edit 127 and keeps it through outer return at edit 156. Leaf 36 receives 3 and clears 2. The stock parent run issued the second swap in its ordinary loop. The M6 parent record is historical; this particular nested M9 realization extends the four registered M9 inputs. [Exact handoff](handoff.json) · [Bound parent-record digest](archive.json)

Across the 92 lifts, 21 showed a leaf acquiring a label in one swap and being rewritten while a third parent’s leaf acquired that same label in the very next swap. There were 79 such receipts. In 27 cases the third leaf had been untouched since initialization. Fifteen involved a second source row that had not been a candidate before the first swap. None of the four registered M9 inputs exhibited this consecutive-swap pattern. The earlier guard-to-exchange receipts in the original four runs are separate. The outer target and invocation remain supplied; a stationary target on the same table returns immediately. [Consecutive-swap census](relay.json)

## What a receiver can tell from its own history

We compared all 46 matched source-reversal pairs from #203. Out of 276 comparisons of the same receiving subtree, 138 had an identical whole local history of named parent and child holdings after suppressing consecutive repetitions. In **34 of those 138** the proposed post-return rule prescribed different local writes. At width two, rank four and shift two, parent node 1 expands from `{0,1}` to all six labels in exactly the same succession in both arms. Its leaves 2 and 3 stay at 0 and 1 throughout. One arm calls for no edit there; the other calls for adding 3 at leaf 2. This is an indistinguishability witness on stock-generated histories for a local observer without a clock or exterior inputs. [Matched histories](access.json)

The two closed rank-four examples also give a sharp access test. The full parents’ child unions are all h-subsets of A except E. Their unique minimum hitting pair is `A − E`. At any other full parent with union B, add a member of `A − B` to any one child. The additional pair `A − B` now hits every union, so #203 goes idle. No other original row changes and there is still no singleton hitting set. This follows by complementation: every h-row rules out its complementary pair, and enlarging B removes exactly that exclusion. Every tested intervention kept the parent table and all local cover ranks. We verified 20 distinct one-incidence interventions at width two and 54 at width three, giving 64 and 288 comparisons with a previously active, unchanged remote subtree. These adversarial states are admissible; we do not assert that an original command produces each one. [Intervention checks](access.py)

A smaller read works under a preparation promise. At any of the four identity-command closures, the tight parent rows overlapping at least one other distinct tight parent identify A by their union. Each full parent's own initial children held E. Thus first-level parent rows plus a local memory of E recover `A − E` without a scan of the other parents’ children. The remote one-incidence controls defeat this shortcut outside the promise. Across all 92 returns the tested shortcut was exact in 12, disagreed in 15, and lacked its subset premise in 65. No native memory of E or dispatch for that shortcut is assumed.

## Provenance and reproduction

The two original artifact ZIPs from [campaign run 37075311542](https://github.com/proteinfoldingengine/WetLabEngine/actions/runs/37075311542) matched the archive hashes and the published hashes of their compressed record members. Freshly serialized stock output matched the entire original record line byte-for-byte for all 92 accepted M6 cases, all 84 refused M6 cases and all four M9 cases. The four M9 records include their original nested paths. [Record indices and hashes](archive.json) · [Campaign manifest](../../../demos/v16.54-parent-support-connectivity/evidence/validated/run-37075311542-attempt-1/SCIENTIFIC_MANIFEST.json)

From this directory in a full checkout containing the historical v16.53 commit used by the stock binding, run the following with Python 3.10 or later and assertions enabled. The archive script reads the repository's published ZIP parts by default and can also take explicit shard 6 and shard 7 ZIP paths.

```sh
set -eu
for test in exchange archive schedule receipt relay handoff access
do
    out=$(mktemp)
    python3 -B "$test.py" > "$out"
    cmp "$out" "$test.json"
    rm "$out"
done
```

Predictions were frozen in the [original plan](PLAN.md), [wider exchange test](EXCHANGE_PLAN.md), [consecutive-swap test](RELAY_PLAN.md), [full-caller handoff control](HANDOFF_PLAN.md) and [archived receipt backtrace](ARCHIVED_RECEIPT_PLAN.md).
