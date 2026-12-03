# Which failed comparisons identify the source cut?

On the seven-site relay, two histories have the same named holdings, rooted tree, rank profile and legal edit menu. Their unique one-edit repairs cut opposite roles at the same source leaf B. Before trying any edit, the outcomes of the archived pairwise gluing checks identify both the role and the site. The ordinary normalizer runs identical membership paths in the two histories under fixed presentation. This distinguishes an operative mathematical discriminator from an actual launch.

## Preparation and what the earlier loss contributes

Use R with children A,B,C; A has children U,V,Z. A holds x,y,z, U and V each hold x,y, Z holds z, C holds w. R holds the full palette. Begin all roles at all sites with the same unit source on the seven-site tree. Prune to this preparation with B holding x,y,w. First lose w at B. Together with the preceding membership table this gives the [rank-free identification of the relay carrier](RELAY_CARRIER.md) under the inherited arity restrictions. Restore w at B with zero grade. In one arm lose and restore x at B; in the other lose and restore y there. All these source preparations are supplied and independently verified as legal. The newly gained incidences are empty.

The three roles at B now have local original counts (0,1,0) or (1,0,0) in the order x,y,w. Every role still has total mass seven. Unequal totals cannot account for any failures.

| Previously emptied color | Failing role pairs | Unique compatible single edit | Resulting original transfer |
|---|---|---|---|
| x | x/y, y/w | Lose y at B | The y original born at B goes to R |
| y | x/y, x/w | Lose x at B | The x original born at B goes to R |

## How to infer the cut from live comparisons

Call two roles incompatible when their current grades cannot be projections of one nonnegative source on their union. Run the unchanged positive gluing procedure on each pair. The failed edges form a two-edge star. Its center is the **only** role whose edit could repair both failures: an edit to any other role leaves one failing pair untouched. The three roles implicated by the edges share just R and B. R cannot be cut. At B the common subtree total would have to agree across its holders, but one role reports one and two report zero. No edit elsewhere changes those three leaf totals or their holders. Dropping the positive role at B removes both disagreements, and the archived whole-family operation returns a nonnegative source. Deleting either empty role alone leaves the other empty role in conflict with the positive role. A zero gain cannot remove the disagreement. All 16 legal single edits in each four-role arm were checked directly.

This gives a calculation with no supplied candidate address and no ordering between the two possible colors. The failed pairs' **role identities** are essential to that calculation. The bare whole-family verdict is failure in both arms, and even the reconstructed common source after the successful edit is identical: in site order R,A,U,V,Z,B,C it is (2,1,1,1,1,0,1). Either compressed output loses the bit distinguishing the source role. The current labeled grades themselves retain it. The comparison circuit here is an external composition of archived mathematical operations; the stock normalizer takes no such pair-indexed results as operands.

The uniqueness is conditional on repair in one edit. Removing the two empty incidences at B in either order also restores compatibility, sends zero originals, and gives the unit common source on all seven sites. Coverage and the exact two internal ranks (2,2) persist throughout this two-loss route. Thus even forbidding gains and rank excursions does not force the single positive transfer. Alternatively, if the previously emptied reference role has to hold B at a later compatible read, its subtree total remains zero and the positive original has to leave B by then, by the [compatible-reuse argument](RETURN_FLUX.md). No such future use is imposed by the recorded worker.

## Does the distinction propagate?

For each source arm we ran the same original v16.52 program before any repair, after the single positive cut, and after the two silent losses. Each control uses all six outer-child orders and the direct and reversed palette, with inner tip order fixed. Each complete path was checked with the separate v16.52 verifier. Before repair, the two histories gave identical paths for each fixed presentation.

In the four-role setup the restored w at B also overlaps C. After the unique positive cut, the twins released the same role as B in 9 of the 12 presentations per arm and the other role in 3. These are presentation counts, not probabilities. Thus recording the source distinction with the earlier w role has a measurable cost for this downstream selector.

A five-role control dedicates a role s to the zero reference at B and reserves w for C. To prepare it, B first holds x,y,w,s, loses w and empties and restores s. As before, empty and restore either x or y. The extra role is an explicit resource. The same failed-pair argument now uses s in place of w; all 19 legal neighbors per arm were checked. After the single positive cut B retains only the empty color and s. A,B are the unique overlapping outer pair, with that color their sole shared role. The actual nested worker protects it and removes the positive-cut color at both twins, delivering their originals to A. After the two silent losses B instead retains only the positive color; the worker removes the opposite color at both twins. Both predictions passed in every tested presentation. Unique outer overlap and promotion of that label at the inner tips explain why the unordered twin result is independent of child and palette order in this fixture. The code invokes the normalizer after preparing the respective post-repair states. It does not execute a native comparison-to-repair dispatch.

The remaining physical question has a sharper interface. A candidate producer must preserve which role participates in both failed comparisons, bind that identity to B before commitment, and explain why the positive loss is taken while the two silent losses remain legal. Passing a global failure flag alone cannot implement both matched decisions.

[Prospective test](SINGLE_SOURCE_RELAY_PLAN.md) · [Code](single_source_relay.py) · [Exact receipts](single_source_relay.json)

Run from the repository root with Python and SymPy:

```bash
audit=ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/custody_forced_parent
set -o pipefail
python -B "$audit/single_source_relay.py" "$PWD" | diff - "$audit/single_source_relay.json"
```
