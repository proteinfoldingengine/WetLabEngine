# What an original can deliver at a single cut

The identity of each original unit gives a precise obstruction in the fixed-tree Path A model. When two histories start with the same originals of a label and reach the same legal cut, equality of the original identities held by the receiving parent fixes the entire set of originals delivered by that cut. Equality of every numerical grade at the parent is weaker. An explicit three-site example has identical holdings, identical parent grades, and unequal delivery. Both preparations and the decision to cut are supplied in that example.

The archived normalizer also admits shorter local implementations of every same-owner swap that it actually uses. This gives a control for an apparent receiver record in case 3297 and a way to distinguish a forced first edit from a forced first loss.

## A conservation theorem for one cut

Assume a fixed rooted tree, ancestor-closed support for each label, and one identifiable unit per initial incidence of that label. Gains introduce no original units. A legal primitive loss sends all original units at that site to its parent. These assumptions describe the original-unit part of the inherited P1 accounting. A complete holdings table lists current incidences. It can include sites that lost and reacquired a label.

Fix a label and a legal primitive loss at child $u$ into parent $p$. Write $T_u$ for the subtree at $u$, $I_u$ for the original identities initially in $T_u$, and $B_p$ for the set of identities at $p$ immediately before the loss. Denote the identities about to move by $D$.

* If $B_p$ is empty, $D$ is empty. An original still below $p$ would require continuous presence of the label at $p$ from the initial state, so its own original would still be there.
* If $B_p$ is nonempty, $p$ has held the label continuously. A vacancy at $p$ requires an empty labelled subtree there. Any later reinstatement starts with zero originals, and originals never move down. Consequently an original from $T_u$ that has left that subtree is still at $p$. Immediately before a legal primitive loss of the label at $u$, nesting excludes that label from every strict descendant of $u$. Hence
  $$D=I_u\setminus B_p.$$

It follows that at equal $I_u$ and equal $B_p$, divergent delivery at the same cut is impossible for arbitrary legal histories of these kinds. No assumption about a scheduler, scan, normalizer or path length enters the proof. This statement concerns original identities. Its hypotheses do not confer access to those identities on a native worker.

**If only grades are observable.** Consider identical initial labelled support throughout $T_p$. Different amounts sent at equal parent grade require positive parent grade in both histories. Thus $p$ retained continuously in both, and the same total original mass is accounted for at $p$ and its descendant sites in each history. Since $u$ is about to lose the label, all remaining mass in $T_u$ sits at $u$. A difference there must be balanced in at least one other child subtree of $p$. This identifies the necessary sibling contribution in a search for a positive equal-grade control.

**A three-site control.** Start with two labels at every site of a root and its two leaves. Call the leaves 1 and 2. In one history remove the first label at 1 and restore it. In the other do the same at 2. Then perform the same cut of the first label at 1 in both. The second label keeps the cover number exactly one throughout. Immediately before the last cut the holdings are identical and the parent's two grades are $(2,1)$ in both. The parent holds first-label originals from sites $\{0,1\}$ and $\{0,2\}$ respectively. The cut delivers zero versus one original, leaving parent grades two versus three for that label. The original typed pruning aggregator reproduces these two results. The terminal cut and preceding choices are supplied. This is an admissibility and observability control.

An identity-by-identity replay checked the formula at all **148,906** legal losses in the **7,236** archived executions. The parent had positive prior grade at 126,667 losses and zero at 22,239. This check and the three-site example were added after the registered searches. [Verifier](cut_identity.py) · [Output](cut_identity.json) · [Inherited P1 implementation](../../../../foundational-closure-verification/lineage.py)

## What case 3297 actually reads

The archived run and the previously registered completed-slot intervention start on the same table. Across every pair of visits to the same complete holdings table, exactly one pair has different original ownership. It is the return state in both arms, after 109 and 87 primitive edits. All 33 original units were traced. The three differences concern the label-0 originals from sites 1, 2 and 3. The ordinary run leaves them at root 0. The intervention leaves them at sites 1, 2 and 3 respectively.

The ordinary worker does make an earlier concrete read. After 83 edits its replacement reads the occupied label-0 sites 1, 2 and 3. At 93 it reads label 7 there. At 103 it verifies absence of label 0 before restoring it. These are reads of current incidence. At the matched final table neither arm makes another receiver edit. [Trace](reader.json) · [Replay](reader.py) · [Earlier completed-slot control](../completed_role_read/)

## Local transposition at optimal edit distance

Fix two distinct labels held at a subtree root. Let $A$ and $B$ denote their supported sites there. A primitive edit changes one label at one site. A cover number at an internal vertex is the minimum number of labels hitting all its child rows. The prescribed endpoint interchanges the two columns in the subtree. All other labels and all exterior rows must stay fixed.

There is a path of exactly $2|A\mathbin{\triangle}B|$ primitive edits. At every step the sum of absolute changes in cover number over all vertices is at most one. If $E_j$ is the set of sites that have continuously held label $j$ up to entry, the surviving set at exit is exactly $E_j\cap H'_j$, where $H'_j$ is the terminal support. This bound is pointwise optimal for any route to that endpoint.

**Construction and proof.** The common support $A\cap B$ is rooted and connected. Every connected component of the exclusive support attaches to one common vertex and carries only one of the two labels. At one attachment, copy the destination label down every exclusive component, parent before child. Then erase each old label, child before parent. Finish this attachment before starting another. Common sites keep both labels. Sites holding neither keep their other labels. This preserves nesting and keeps every site nonempty.

Inside an exclusive component, the two label columns on the children are nested throughout, and their union is always the original column. The larger column alone has the same covering power as the pair, so the minimum cover there is exact. At the active attachment, additions retain all original incidences and erasures retain all target incidences. Its minimum cover can therefore only decrease. At maximal overlap the two columns have merged covering power. Any cover using the merged column lifts to a cover using both original columns, at a cost of at most one extra label. Intermediate states have no more covering power than maximal overlap. Thus the attachment's decrease is at most one. Other attachments keep their exact rank. Each differing site changes precisely its two differing membership bits, proving the matching lower bound on length. No incidence common to the endpoints is erased, which proves retention. The argument applies to finite trees of any arity under these definitions. It assumes a specified transposition and gives no physical principle selecting a shortest path or launching the operation.

In a separate row-set check, all 6,241 nested three-label tables on a fixed seven-site balanced binary tree produced 18,723 unordered label-pair tests. Both child presentations were checked for each, totaling 37,446 executions. Peak excursion was zero for 15,009 pairs and one for 3,714. Five deliberate failures exercised the endpoint-preserving retention, primitive-step, nesting, fixed-root and rank checks. [Construction](local_swap.py) · [Finite checks](finite.json)

**Archive substitution.** The unchanged producer reproduced all 7,236 paths. There were 1,123 same-owner swap intervals in 618 runs. Each was replaced separately, preserving its complete return table and the entire physical suffix of the original worker. Every replacement strictly shortened the interval. Summed across intervals, 35,582 edits became 5,408. Strictly more original incidences survived at 823 swap returns and at 588 outer returns. Each replacement attained excursion one. The comparison was also rerun by modifying only the selected swap invocation and updating its two role slots. [Interval results](archive.json) · [Worker reruns](suffix.py)

**Case 3297 with the exterior fixed.** Its final swap at receiver 12 interchanges the labels 6 and 7. The ordinary interval takes 30 edits, borrowing an outside role. An excursion-one route takes four edits solely at leaves 13 and 14, attains the very same final table, and preserves the same final ownership as the earlier 87-edit intervention for all 33 units. The complete four-edit-substitution run takes 83 edits.

If every cover number must remain exact, the two leaves must remain nonempty and disjoint. Receiver 12 must remain disjoint from both other root children. Of all nine ambient labels, this allows only 6, 7 and 8 at receiver 12. There are 18 exact local tables. From the starting table there is a **unique legal first edit**, gaining 8 at receiver 12. The two shortest paths take eight edits. Their first losses differ, either 7 at 13 or 6 at 14. In addition to the four endpoint bit changes, the spare must enter and leave both receiver 12 and at least one leaf, proving the eight-edit lower bound. With 8 excluded the two exact endpoints are disconnected. With excursion one there are six shortest four-edit paths, including both possible first leaf gains. The exact result is conditional on the displayed state, a fixed exterior and taking a primitive step. It does not explain why any step occurs. [Complete local search](exact.json) · [Search code](exact.py)

## Tests on unchanged cuts

At a matched cut the entire pre-edit holdings table, source site, lost label and hence receiving parent agree. A receiver-grade match here requires equality of the amount of that label already owned by the receiving parent. Every stronger full-grade match would pass this test as well. An amount is counted per original unit under the P1 rule. The physical normalizer reads holdings and its own working data. It does not receive the computed original-unit tally as an operand.

| Comparison | Domain | Matched cuts with unequal amount delivered | Of those, equal prior amount at parent |
|---|---:|---:|---:|
| Ordinary path versus one local swap, common physical suffix | 823 divergent swap returns | 387 across 260 controls | 0 |
| Two different single-swap interventions in one run | 787 pairs | 242 across 110 pairs | 0 |
| Unchanged runs under one sibling interchange preserving the whole starting table and ranks | 391,701 matched loss visits across 24,462 case symmetries | 0 | 0 |
| Unchanged archived runs, one initial cell different on another label | 4,387 matched losses across 305 candidate pairs | 58 across 58 pairs | 0 |
| Unchanged runs, exhaustive three-label shape A with root cover number two, same one-cell test | 109,933 matched losses across 22,290 candidate pairs | 778 across 693 pairs | 0 |

The two one-cell cohorts are reported separately. Labels on the tested cut have identical initial support in each pair. In archived cases 89 and 88, the unchanged suffix removes label 1 at site 2 into parent 1. The source sends zero versus one, the parent already holds three versus two, and both end with three. In prepared cases 148 and 147 the parent grades across all labels are $(0,3,0)$ versus $(0,2,0)$. The same typed P1 operation checks the two different amounts and the common resulting grade. In case 429, a single local substitution produces a different posterior on the common suffix, zero versus two, but the parent already differed, zero versus one, before the loss. These finite zeros refer to the stated cohorts. The three-site example above gives the corresponding positive control outside the unchanged-producer cohorts. Omitted counter keys in the JSON mean zero. [Single substitutions](suffix.json) · [Paired substitutions](paired.json) · [Presentation symmetries](symmetry.json) · [One-cell preparations](input.json)

## Consequence for the next experiment

Identify which information an unchanged native receiver can access on its own object. If it holds only additive grades, a qualifying paired experiment with identical initial support must generate the compensating sibling difference internally, hold its accessible prior fixed, and trace the first source-dependent consumer read and subsequent edit. If it can already read original identities, the theorem excludes divergent delivery at this same fixed cut with the same original source inventory and parent identity record. A different inherited operation would have to change one of those premises. The current work leaves the internally launched cut before the original ternary anchor open. It establishes no physical choice of preparation, site, label, or firing rule.

## Reproduction and review

Use Python 3 with the repository checkout and its existing pinned producer, certificate and lineage module. From this directory run the following commands. They compare output bytes and return nonzero on any difference.

```bash
set -euo pipefail
src="$(git rev-parse --show-toplevel)/ResearchHistory/UQCF-GEM/demos/v16.52-recursive-ternary-composition"
for item in archive_test/archive exact/exact reader/reader finite_check/finite suffix/suffix paired/paired symmetry/symmetry input_controls/input cut_identity/cut_identity
do
  python3 "${item%/*}.py" "$src" ../completed_role_read ../equal_rank_record | cmp "${item#*/}.json" -
done
```

The six prospective test notes are [interval and reader](PLAN.md), [exact ranks](EXACT_PLAN.md), [same suffix](SUFFIX_PLAN.md), [paired substitutions](PAIRED_PLAN.md), [symmetries](SYMMETRY_PLAN.md) and [one-cell preparations](INPUT_PLAN.md). The identity theorem and three-site control are deductions following those tests. The archived certificate and original normalizer are [in the v16.52 demo](../../../../demos/v16.52-recursive-ternary-composition/). This draft is submitted for independent review.
