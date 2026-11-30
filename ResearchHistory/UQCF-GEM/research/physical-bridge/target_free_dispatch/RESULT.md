# Closure of the target-free initiation question for the M6/M9 guard family

**The current holdings determine the continuation at 711 of 719 distinct decision states. At the other eight, even the entire ordered history of every parent and child leaves multiple genuine stock outcomes.** A decision state is the start of a new parent swap or a genuine stop. The result covers every primitive frame of the 92 accepted M6 guard commands with the inherited M9 lift. Four of the lifts are the original registered M9 cases. The indexed observations use the stock rooted carrier and its existing orders on parent slots and numeric labels.

At the particular [PR #204 handoff](../inherited_reciprocal_clearance/RESULT.md), the answer is positive. From the holdings at edit 124, a new restart routine inferred the pending target and readiness and regenerated all **16 remaining parent edits and 32 nested edits**. At an ambiguous handoff, the original source assignment supplies the missing choice. The archive returns at its actual stops. There is no general membership-only rule that can launch the correct next stock exchange there while also respecting genuine returns on identical histories.

| Result across the 92 runs | Count |
| --- | ---: |
| Primitive nested frames checked, counting visits | 19,466 |
| Distinct indexed states at a swap or stop | 719 |
| States with one possible swap and one complete remaining trajectory | 623 |
| States with an unambiguous stop | 88 |
| States with more than one possible swap or stop | 8 |
| Ambiguous states allowing both a genuine stop and one or more swaps | 4 |

Four other ambiguous states always advance but admit different partners. Taking the entire ordered prefix as the observation leaves the same eight decision ambiguities. The table uses counts of distinct states at decisions, not percentages of randomly sampled trials. [Independent exhaustive census](census.json) · [Complete finite solver](boundary.py) · [Verification](boundary_replay.json)

## A proof that the missing decision cannot come from the receiver

Write `h` for the number of children of a parent and `q` for the prescribed root cover rank. Let A have `h+q−2` labels. List its `n = binom(h+q−2,h)` width-h subsets as E₀ through Eₙ₋₁. Let D be a disjoint width-h row and P the full palette A ∪ D. The initial 2n ordered parents are the E rows, then D, then n−1 copies of P. For an unreversed command, the admitted target is a cyclic shift of this list.

For shift 0 and shifts n through 2n−1, the preliminary replacement phases have the very same working destination: D, then n−1 copies of P, then the ordered E rows. They start from the same table, perform the same replacements in the same order and seed the same child singletons. Consequently the **entire** lifted history agrees through the point corresponding to the real parent's entry into `Path.reorder`. Even granting an observer that exact phase cannot resolve the next choice. M6 plans the parent path before M9 lifts it; M6 has no child-history input.

For shift n, the prepared table is already the target and the caller returns. Each other shift assigns a different E row to position zero. The stock routine exchanges the D parent with the unique parent currently holding that E row. This produces n distinct physical partners, n different resulting label sets at the children of the same D parent, and one genuine stop. A deterministic function of identical observations must give the same answer in all n+1 cases. The same obstacle applies to any randomized choice required to match every case with certainty. [Stock target construction](../../../demos/v16.54-parent-support-connectivity/universe.py#L145-L160) · [Parent routine](../../../demos/v16.54-parent-support-connectivity/mechanisms.py#L210-L231) · [Proof replay](dispatch.py)

| h | q | Identical nested edits before the choice | Possible next outcomes | Minimum extra bits for a fixed-length exact selector |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 3 | 32 | 1 stop + 3 partners | 2 |
| 2 | 4 | 72 | 1 stop + 6 partners | 3 |
| 3 | 3 | 54 | 1 stop + 4 partners | 3 |
| 3 | 4 | 144 | 1 stop + 10 partners | 4 |

The lower bound is the number of side-information values necessary to distinguish n+1 indexed outcomes, with no distributional assumption. It is attained. The source has already built a slot assignment `order`. The single slot `order.index(0)` says which working row is assigned to position zero. In the unreversed ambiguous family, rotating the working table to start at that slot recovers the whole target. Passing only this slot from a different valid command while holding the history and actual caller input fixed redirects the diagnostic to that other command's **entire** parent and nested path, including the stop. [All choices, hashes and controls](dispatch.json) · [Substitution tests](selector.json)

The common-prefix construction is algebraic: for any such two-block family to which the unclipped guard construction applies, the same shift argument gives n+1 alternatives. The upper rank bound needed to avoid clipping follows because every intermediate row contains D or some width-h subset of A. Any q−1 labels of A together with one label of D hit all such rows. The directly verified domain here is the four shapes in the table.

## How much source information must actually be retained?

At the guard handoff the last n rows are the sorted transformed guard sets. The first n contain one transformed D among padding rows. If D has offset a>0, the guard construction fixes the shift to a. If D is first, the possible shifts are 0 and n through 2n−1. The support of the last n rows identifies the source orientation under the archived numeric palette. Its ordered template together with the assigned first row then fixes the full rotation.

We replaced the target read **at the reorder entry** and reran the worker. In 38 of 92 runs the current rows suffice there. The other 54 runs fall into exactly eight shared-handoff classes and require one selector within their respective classes. All 92 reconstructed records matched their unmodified counterparts. A separate control reconstructed the target by distributing all working rows back to the positions stored in the original assignment. The 92 original M6 records and four original M9 records matched the archived serialized lines byte-for-byte. The four registered M9 inputs all prescribe shift 1 and reversal 1; the additional target alternatives are admitted M6 commands with verified nested extensions. The historical assignment originates in source preparation. The leaf holdings do not generate it. [Executable reconstruction](selector.py) · [Original archive provenance](../inherited_reciprocal_clearance/archive.json)

## Positive resumption without a target or a phase flag

There is a short sufficient test for a source choice that has become observable. At coexistence, every first-half slot holds D or P in the source orientation. Until its final turn, such a slot can receive only another unresolved D or P from an earlier first-half slot. Thus a guard edge in that slot at a true swap boundary must already be assigned there. To exclude preparation, require this guard edge to differ from that slot's own initial edge and both possible isolated rows. A preparatory replacement adds before deleting and has no other tight intermediate. To exclude the interior of a swap, require the full parent multiset to equal an oriented target inventory. Every nontrivial stock swap adds before deleting, so its total incidence is strictly greater than the boundary total at all strict interior parent steps. Its child clearances precede deletions while that excess is still present.

The resulting settled row fixes both the orientation (from the inventory) and the rotation (from its location in the ordered template). On accepting frames, we passed that derived target to the unmodified stock reorder and resumed the inherited clearance on the actual child holdings. All **568** acceptances reproduced the entire remaining nested trajectory. They include 496 active continuations and 72 actual stops. In the four original M9 cases, 15 active continuations and all four stops were recovered. The restart is a new construction using the historical primitives and their existing order conventions. It requires neither the actual command, a supplied destination, the previous trace, nor a phase flag. [Restart routine](resume.py) · [Whole-path comparisons](resumption.json)

At #204 edit 124, parent row zero holds {2,3}. The oriented inventory identifies it as a settled row and determines the target. A check using only the first two rows {2,3} and {4,5} also identifies the command throughout this finite panel, but is insufficient for readiness: detached reorder refused at 23 other parent boundaries with those same two rows. The full-inventory test excludes these premature starts. [Focal controls](focal.json)

For exact finite coverage beyond this sufficient test, the second solver considers the legitimate rotations for a matching live inventory. It calculates the algebraic coexistence layouts and follows only the complete row transpositions of the candidate reorderings. It reads no historical traces, true target, hidden cursor or source choice. It excludes the original initialized nested state; in each shape a closed command restores its initial parent table with changed children. On every primitive frame the solver returned wait, a genuine stop, the unique continuing target, or exactly the candidate targets of a real ambiguity. Every unambiguous remaining nested path was reproduced from live holdings. Its 623 active states, 88 stops and eight ambiguity sets equal the results of an independent audit grouping the actual runs by current state and by ordered prefix. This finite-model inference does not establish that a physical receiver has access to the global tables or the source-family recipe. [Solver](boundary.py) · [Independent classification](census.py)

## What survives if names and ordering are withheld?

At the common unreversed handoff the D parent is identifiable from current structure: it is the only tight parent disjoint from every other tight parent. Conditional on advancing, every alternative changes that same parent and all its h leaves, and each loses its old D membership. Those are exactly the common signed changes. Including the stop leaves no unconditional write. Every partner site was touched by a single primitive during the common prefix, so a symmetry preserving the entire ordered history fixes the different partner sites individually. [Intersection and history controls](dispatch.json)

For a single unordered current frame, the full parents' child unions represent every E row except E₀. The orbit of a candidate partner E under the current-state symmetries is determined by |E ∩ E₀|. A permutation within E₀ and its complement, with the corresponding site permutations, maps even the ordered swap fragments when these overlaps agree. Different overlaps are distinguishable. Thus there are `1+min(h,q−2)` advancing types, plus the stop. If only the unpointed endpoint is kept, all of these endpoints are rooted-isomorphic to the start: a swap interchanges two tight stars. The physical record is visible to a tracked receiver.

Even supplying the distinguished missing peer E₀ fails to identify an equivariant individual leaf matching from the anonymous current state. Interchange two D labels and their original holding leaves. This fixes the entire input and the two parent addresses. It changes the completed leaf assignment, because the D leaves then hold distinct labels of the other parent, which this symmetry fixes. The transformed paths also passed the verifier. No deterministic rule respecting these symmetries can choose one such indexed leaf endpoint. The stock common label order breaks this symmetry. [Orbit checks](symmetry.json) · [Fixed-input counterexamples](leaf.json)

## Status and reproduction

The target-free dispatch question is closed for this carrier, observation and command family. Once the effects of a previously selected objective identify it, the new restart construction recovers the exact continuation using inherited operations. At the eight unresolved-by-holdings states, the source assignment is the missing distinction. The existence of a different fundamental law that originates an objective, or of a receiver that physically accesses that assignment, is a separate question. The [agents' full-prefix timing witness](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7281543481) and [inequivalent-destination control](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7281587201) are consistent with this closure.

From this directory in a full checkout with the historical v16.53 Git object available, run Python 3.10+ with assertions enabled. The selector test can alternatively take the original campaign's shard 6 and 7 ZIP files as arguments.

```sh
set -eu
for test in dispatch selector symmetry leaf focal resumption census boundary_replay
do
    out=$(mktemp)
    python3 -B "$test.py" > "$out"
    cmp "$out" "$test.json"
    rm "$out"
done
```

The initial [decision and provenance plan](PLAN.md) and the subsequent [symmetry](SYMMETRY_PLAN.md), [selector](SELECTOR_PLAN.md), [leaf](LEAF_PLAN.md), [focal](FOCAL_PLAN.md), [resumption](RESUMPTION_PLAN.md), [settled-row](SETTLED_ROW_PLAN.md), [census](CENSUS_PLAN.md), and [finite coverage](BOUNDARY_PLAN.md) predictions were recorded before their corresponding checks.
