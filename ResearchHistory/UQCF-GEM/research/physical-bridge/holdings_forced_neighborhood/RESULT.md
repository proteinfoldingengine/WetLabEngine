# A tree-free single write determines the parent of an unchanged site

The historical v16.54 clone operation takes rows of label holdings. It has no tree, neighbor list, donor address, or destination address as an input. In a new 13-site preparation its single primitive write reduces three compatible v16.53 trees to **one**. Before the write, site X can have parent A or B. Afterward, every compatible realization agrees on X's parent. A change at a distinct source Z reverses that answer. The unchanged v16.23 P1 pushforward consequently sends the grade of a specified X deletion to a different retained coordinate.

This is a conditional identification result for an existing finite model class. The clone operates on a shared collection of rows. We supply its command, an admissible class of rooted trees and the calls between versions. The historical programs did not run this combined experiment in their original campaigns.

## What goes into the experiment

The inherited v16.53 topology checker allows 0, 2, 3 or 4 children. Its admissible holdings are ancestor-closed for every label: a parent must hold every label held by its child. We reconstruct from these conditions *before* ordering branches for numerical replay. No distance, parent array, root identity or designated recipient enters the reconstruction. The names below let the reader compare the same sites. All supports within each preparation are distinct.

| Site | Initial holdings in the cover-preserving construction |
|---|---|
| R | 0 through 9 |
| A, B | {0,1,2,3,4,8,9}, {0,1,5,6,7,8,9} |
| C, D | {2,4,5,7}, {3,6} |
| E, F | {1,2}, {2,3} |
| H, I | {1,5}, {5,6} |
| X, W, Y | {0,1}, {8,9}, {8} |
| Z | {9,2}, {9,5}, or {9} |

The same ordered clone command (8,9) and uniform floors of one apply to every arm. The cover parameter is measured from the initial rows. The unchanged M4 dispatcher finds each row that holds 8 without 9 and each row that holds 9 without 8. Y is the only slot and Z supplies the only demand. The producer replaces 9 with 8 in that demand, then writes the result into Y. In the active arms the entire transition is one addition at Y. This argument is invariant under every permutation of the rows and every bijective renaming of labels that carries the command with it. The single write needs no index-based tie-break. The command and the ability to compare holdings across the whole input are genuine premises.

| Source Z | Actual write | Possible parents of X before | Possible parents after | Admitted trees before → after |
|---|---|---|---|---:|
| {9,2} | Y gains 2 | A, B | B | 3 → 1 |
| {9,5} | Y gains 5 | A, B | A | 3 → 1 |
| {9} | No edit | A, B | A, B | 10 → 10 |

The active arms differ by a label substitution at Z. Each differs from the neutral arm by exactly one added incidence. The active arms already constrain Z's own placement differently before the write; a common hidden initial tree across those arms is not an assumption of this experiment. X, A and B have identical holdings across all three arms. In the two active cases, the minimum number of labels required to hit every row stays at four. The historical M4 verifier accepts the paths and its “safe” and “exact” predicates are both true.

## Why X's neighborhood is forced

R is the sole site containing all labels. The four maximal proper supports A, B, C and D are mutually incomparable. Each must attach directly to R, exhausting its four available child positions. E and F can then attach only to A, and H and I only to B. In the 2 arm, both Z and the updated Y can attach only to A. Those four children fill A. Neither C nor D contains the holdings of X or W; both X and W must attach to B. The corresponding 5-arm argument exchanges A and B. This determines every edge. Before the write, all three assignments respecting the remaining capacities were enumerated in each active arm.

The first enumerator assigns one strict-superset parent per nonroot site and checks the degree constraints. Strict inclusion precludes cycles. The second independently builds allowed child blocks and finds disjoint covers of all nonroot sites. Both return the identical named edge sets. Input names never determine an edge. Equal-support sites would require separate cycle and root handling; this checker deliberately rejects them.

**Controls.** Skipping the clone preserves the three original choices in each active arm. Reversing the command to (9,8) on those same rows also passes the historical verifier. It removes the distinguishing label at Z and yields ten compatible trees, with X still free to attach to A or B. If nodes may have up to five children, the original active output even admits R as X's parent alongside A and B. The four-child bound is essential. These tests identify the assumptions which select the relation.

## What existing operations actually do with the decoded relation

* **Withdrawal.** In the decoded 2 arm the v16.26 atomic rule allows A to withdraw 0 and rejects B's withdrawal, since its descendant X holds 0. In the 5 arm the outcomes reverse. Both allowed deletions pass the original independent receipt verifier. These are legality probes on the decoded state.
* **Retained grade.** As a post hoc mathematical consequence, specify deletion of the same leaf X from the full retained set. Evaluate the historical v16.23 pushforward on all coordinate basis inputs, along with the identity contraction as a control, on every compatible tree before and after the write. With one unit initially at every site the active 2 arm gives B two units; the 5 arm gives A two. Every other surviving coordinate keeps one. In the neutral arm both destinations remain admissible. This computes an output coordinate of the inherited map. No participant-local reader or physical ownership of that coordinate is established.
* **Full normalization.** Pass each unique output tree and its measured rank profile to the unchanged v16.53 normalizer. For the cover-preserving arms, 96 paired presentations (all 24 root orders × forward/reversed child order below the root × forward/reversed label order) yield different X edit sequences in 48 pairs. The X endpoints agree within all 96 pairs. In the reference presentation, X first gains 5 or 2, respectively, and finishes holding 2 in both. The original independent verifier accepted all 192 full paths.

## Chronology and boundaries

1. The [first frozen test](PROTOCOL.md) used a 13-site family with Y prepared directly. At arity four, the two main arms have one compatible tree apiece and the ambiguous arm has two. At arity five those counts are 17, 17 and 32. The same input sets admit 219, 219 and 343 trees respectively when the four-child cap is removed while unary nodes remain disallowed. The full native paths differ at X in all 96 paired presentations, with the same final X holding within every pair. The measured internal rank vectors for the reference pair both equal (2,2,2).
2. The [first tree-free writer test](WRITE_PROTOCOL.md) then achieved three trees to one with 12 sites. Its cover number fell from four to three; its historical safe and exact flags were false. Its two forward reference X edit sequences agreed.
3. The [cover-preserving control](COVER_CONTROL.md) added W and the neutral comparison before execution. The extended order panel, reversed-command control and P1 calculation are follow-up diagnostics.

The unrestricted endpoints in the first writer test were preserved. Supplying a target tree chosen by hand would bypass the main test. In this construction the uniqueness checker supplies only the uniquely forced unordered result to downstream code. A pre-existing read that automatically performs this reconstruction, an access law that determines which holdings can be compared, and autonomous selection of the clone command remain open. A write that narrows the set of compatible trees does not establish that a physical system created an edge or switched between two actual topologies. No novelty or scientific certification verdict is assigned.

## Reproduce

From this directory, with CPython, SymPy and assertions enabled:

```bash
set -eo pipefail
python -B replay.py | cmp - <(gzip -dc direct.json.gz)
python -B write.py | cmp - <(gzip -dc writer.json.gz)
python -B grade.py | cmp - grade.json
```

[Historical clone](../../../demos/v16.54-parent-support-connectivity/mechanisms.py) · [Independent M4 record verifier](../../../demos/v16.54-parent-support-connectivity/verifier.py) · [v16.53 input and path checks](../../../demos/v16.53-four-child-boundary/verifier.py) · [v16.26 atomic rule](../../../demos/v16.26-consistency-increment-law/engine.py) · [v16.23 pushforward](../../../demos/v16.23-overlap-descent/engine.py)
