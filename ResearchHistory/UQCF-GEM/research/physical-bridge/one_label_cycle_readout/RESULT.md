# One label recovers a directed cycle and detects completion of its two relocations

In the archived M5 balancing run, the triples containing label 0 identify the only eligible source and destination at each of two decisions. The triples reveal the second decision before the first relocation finishes. Counting full-palette rows containing that same label makes the completion itself observable. Every one of the eight labels detects both completions across 432 verified presentations of this preparation.

A second registered command reproduces **the entire global holdings history through the first completion** and returns there. The balancing command continues. The shared history therefore settles when a relocation finished and, under the balancing rule, where the next one goes. Selecting the balancing rule still requires information outside that history.

## What was already known

[PR #181 and its original record](../archived_generated_balance/FINDING.md) established that the first relocation enables the second inside a single historical call, that the second changes six rows untouched by the first, and that the complete table uniquely specifies the cycle at the three move boundaries. The new input for cycle recovery consists only of the distinct triple rows containing one specified label. For timing we also count full rows containing that label, retaining multiplicity. Both readouts discard storage coordinates. “Local” here means access to these incident holdings. The historical program uses mutable group metadata and a global loop.

Related work includes the [November 29 status report](https://github.com/proteinfoldingengine/WetLabEngine/pull/194), [activation of a packet rule](https://github.com/proteinfoldingengine/WetLabEngine/pull/195), and [the receiver-loss continuation or rollback](https://github.com/proteinfoldingengine/WetLabEngine/pull/196). The present replay uses the pinned #181 archive, whose operation and representation are specified below.

## 1. Which hidden cycles can one label recover?

Assume a known finite palette of k labels split into three nonempty groups in a directed cycle A → B → C → A. A core triple has three members of one group or two of one group and one of its successor. Fix a label z and name its group A. Build its link by placing an edge between u and v for every observed triple {z,u,v}. Include palette labels with no incident edges as isolated vertices.

**Theorem.** A link arising from this model has exactly one compatible directed partition when |B| ≥ 2 and either |A| ≥ 2 or |C| ≥ 2. In every remaining case it has exactly k−1 compatible directed partitions. Naming A by z removes cyclic rotation.

**Proof.** Write U = A minus {z}. Two members of C make a triple with z, so C is a clique disconnected from the rest. The rest consists of the clique U, an independent set B, and every edge between U and B. These exhaust the allowed triples. If U is nonempty and B has at least two members, their component is connected and noncomplete. Its universal vertices give exactly U, the remaining vertices give B, and the other component gives C. If U is empty and B and C each have at least two members, the sole nonsingleton clique gives C and all isolates give B. In the other cases the graph is either edgeless or consists of two clique components. In the edgeless case any one vertex can be the singleton C, and the rest are B. For two clique components, either can be C. In the other component, any one vertex can be the singleton B and its remaining vertices are U. The counts add to k−1. For two singleton components the same count holds. This exhausts the representations.

The inverse in `link.py` was tested against an independent implementation of the triple predicate that enumerates every labeled cyclic partition with z fixed in A. The counts below are for distinct input links. No random sampling enters the census.

| Palette size | Directed partitions | Distinct links | Unique recovery | Ambiguous links |
| ---: | ---: | ---: | ---: | ---: |
| 6 | 180 | 116 | 100 | 16 |
| 7 | 602 | 442 | 410 | 32 |
| 8 | 1,932 | 1,548 | 1,484 | 64 |
| 9 | 6,050 | 5,154 | 5,026 | 128 |

All 8,764 partitions agreed with the inverse and the predicted counts.

## 2. What a participant can read in the original run

The archive starts with A={0}, B={1,2,3,4}, C={5,6,7}. A group with at least two members more than its successor can donate to that successor. A spread of less than two stops balancing. The fallback in the stock guard is unused here. The original worker chooses the least encoded member of the selected donor.

| Move boundary | Pairs seen by label 0 | What the balancing rule selects | Anchors with unique recovery |
| --- | --- | --- | ---: |
| Initial, frame 0 | Triangle on 5,6,7 | C → A, label 5 moves in this encoding | 5 of 8 |
| First relocation complete, frame 36 | Star from 5 to 1,2,3,4 and separate edge 6–7 | B → C, label 1 moves in this encoding | 8 of 8 |
| Second relocation complete, frame 70 | Star from 5 to 2,3,4 and separate triangle on 1,6,7 | Balancing ends, then canonicalization begins | 8 of 8 |

At the initial boundary the other labels in the palette matter. Adding an unseen ninth label to B preserves label 0’s incident triangle and enables B → C alongside C → A. At frames 36 and 70, even without a supplied palette, label 0's two nontrivial components force every label to be visible under the exact three-block model. The noncomplete component forces U nonempty and |B| ≥ 2, and the separate nontrivial clique forces |C| ≥ 2. No additional isolated vertex can belong to any group.

Across all 4! × 3! = 144 within-block encodings, translation back to the common starting names gives identical initial ordered holdings. There are 12 ordered pairs of migrants, each realized 12 times. Anchor 0 has one possible initial link, three possible links at first completion, and twelve at second completion. Relative to the common starting groups, the second-completion link identifies both migrants. The canonical terminal table gives four links at this anchor. Each retains the second migrant's identity across the tested encodings and is compatible with all three first migrants. Without the fixed common preparation, exchanging the names 1 and 6 changes the second migrant and leaves the second-completion link unchanged. The readout identifies history only to the extent its preparation is known.

## 3. A local arrival test without a primitive clock

For widths s₀,s₁,s₂, the complete core has

**T = Σᵢ [binom(sᵢ,3) + binom(sᵢ,2) sᵢ₊₁]**, with cyclic subscripts.

Let F be the count of full-palette rows containing the observing label. Every full row contains every label. In the focal preparation the 26 storage rows start as distinct core triples. At completion of either relocation there is one row per core triple and every excess row is full. Hence T + F = 26. One may supply the capacity or infer 26 from anchor 0's initial link and zero full rows under this exact-preparation assumption. The code uses a known eight-label palette for this test.

The detector in `handoff.py` takes the distinct incident pairs and the count F, recovers the groups if unique, and tests the capacity equality. It signals the **first occurrence** for each of the two target width patterns. The focal widths, up to rotation, are (2,4,2) and (2,3,3), respectively. The target patterns describe the events being tested. Row indices, primitive step counts, group fields, command and move log are absent from the readout. The producer's move log is opened separately for scoring.

**Why the first occurrence is exact here.** The core sizes go 26 → 22 → 20, requiring 0 → 4 → 6 full rows. Each relocation first replaces triples by new triples, then fills the surplus slots to the full palette. A triple-to-triple replacement temporarily holds at most six of the eight labels. Earlier full rows persist through both relocations. Thus the full-row count rises to four on the last edit of the first relocation and to six on the last edit of the second. The completed link uniquely decodes at every anchor. This argument is independent of how storage rows are permuted. It uses the archived replacement order, both strict core-size decreases, and the prepared row contents. The published detector is an observer of the inherited program.

| Storage order | Verified runs | First completion, min–max frame | Second completion, min–max frame |
| --- | ---: | ---: | ---: |
| Original | 144 | 32–36 | 62–70 |
| Reversed | 144 | 34–40 | 62–76 |
| Seeded shuffle (181) | 144 | 32–38 | 58–74 |

All 432 presentations passed the stock verifier. All **6,912 first detections** (432 × 8 anchors × 2 events) agreed with the producer. The archive is one original run. The remaining presentations are controlled executions of the stock code and give dependent checks on the same mathematical construction.

**Timing control.** In the archive, anchor 0’s entire observed history of changes to its distinct triples is identical across frames 12–36 and again across 42–70 within each respective interval. The link was ready 24 edits early for the first completion and 28 early for the second. Counting full rows resolves first arrival. A marker can persist or recur afterward. For example, anchor 0's balanced marker reappears at frames 88–90 during canonicalization. Restarting observation at an arbitrary snapshot loses the first-arrival guarantee.

## 4. A matched history that stops at the handoff

The enumerated M5 cases include a standalone C → A relocation from exactly the same initial ordered holdings and the same group sizes. Its verified path has 37 frames. Each of the 37 global holdings states equals the corresponding state of the archived balancing path, including frame 36. The standalone path ends there. The balancing path continues with B → C and has 229 frames in total.

Consequently, even the complete history of all holdings up to that boundary cannot select continuation across these two registered commands. A participant can recognize a completed move and decode the uniquely enabled next route **conditional on balancing**. A derivation of initiation or continuation must identify an additional internally represented distinction, or specify a law that rules out one of these two executions. These tests derive neither physical access to all incident rows nor the selection of a caller from bare holdings.

## Reproduction

Run the following commands from this directory with Python 3 and the sibling archive and stock demo at the pinned [#181 revision](https://github.com/proteinfoldingengine/WetLabEngine/commit/93a474b7c67de21f80a7f6ca04ffc92ccb65a901). The three prospective plans were published before their respective tests. The timing and completion plans describe the observations already known when each was recorded.

```sh
set -e
for script in link replay timing handoff
do
    python3 -B "$script.py" > "/tmp/one-label-$script.json"
    diff -u "$script.json" "/tmp/one-label-$script.json"
done
```

The record loader checks the archived SHA-256 and the stock producer's full record equality, then invokes the stock verifier. `link.json`, `replay.json`, `timing.json` and `handoff.json` contain the inverse census, historical and label-presentation results, timing controls and first-arrival tests, respectively.
