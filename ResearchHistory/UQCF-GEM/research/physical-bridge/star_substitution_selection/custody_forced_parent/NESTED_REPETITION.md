# One supplied source cut is inherited by two nested receiving branches

A legal cut on one source leaf determines which original role the unmodified v16.52 recursion removes at every designated terminal tip of a prepared branching tree. One outer call suffices. At depth four, sixteen distinct original units cross into eight parents. The dependence persists under changes of physical presentation for the **set of first terminal cuts**. The final local record can disappear during subsequent normalization. These are propagation results on a supplied tree. The initial cut, call, hierarchy and possibility of further levels remain inputs.

## Where the distinction enters the worker

The outer ternary root has children A, B and C. B initially holds x,y; C holds only w. A holds x,y,z; its tips U and V both hold x,y and its third tip holds only z. Both ternary targets are two. Start either arm with the same membership and one original per occupied incidence. Cut x or y from B. Its remaining role is u. A and B now form the only overlapping outer child pair and u is their unique shared label.

At entry to A, line 107 of the original producer puts u first in A's ordered role list, because A is selected and its required width is less than the available palette size. Lines 109–111 pass the remapped columns to the child. U and V are the only overlapping inner pair. Their tie between x and y is resolved in favor of u. In the initial child-normalization sweep both tips retain u and lose the other role. Each sends the original of the released role to A. No second command supplies a tip, role or destination. The event at B identifies **which** role both tips release, and the two receiving cuts occur in the actual expanded outer path.

In the direct presentation the inner numeric masks are [7,7,9] in both arms. They evolve first to [7,5,9], then to [7,1,9]. The physical bindings are [y,x,z] after losing x at B and [x,y,z] after losing y there. Identical local numbers encode different physical labels because the parent passed a different binding. At the end of this sweep A holds its own original and the two arriving originals of the relevant role. Subsequent transport can carry them farther.

For this one fixture the stock producer and independent path verifier completed every combination of 24 palette orders, six outer child orders, six inner child orders and two source choices. All 1,728 runs produced the corresponding two original-bearing cuts. Each of the two possible temporal orders occurred 864 times. The unordered result can be specified without a presentation priority: keep the unique source-surviving peer role at both twins. The implementation realizes that rule by changing an ordered binding. The prior source cut remains supplied, and the worker's selector reads memberships rather than the moved grade. [Registered relay](NESTED_ANCHOR_RELAY_PLAN.md) · [Execution](nested_anchor_relay.py) · [Receipts](nested_anchor_relay.json)

## What repeats

Define G₀ to be a tip holding x,y. For j≥1, Gⱼ has two copies of Gⱼ₋₁ and a third leaf carrying a new role zⱼ. Its root holds the union of these roles. Replace A by Gₙ and retain the outer B,C and both source arms. Give each internal node target two. There is one source cut before entry and a single normalizer call.

**Claim.** For every finite depth n≥1, in the abstract stock recursion the first edit of each of the 2ⁿ designated G₀ tips removes the role released at B. The edits deliver 2ⁿ different terminal originals to 2ⁿ⁻¹ immediate parents. No new source cut or per-level invocation is required from outside. A particular time order or uniform final local readout is not part of the claim.

**Induction.** The outer call places the unique B survivor first on entry to Gₙ. At every Gⱼ the two rich children are the unique intersecting pair, since its separator is absent from both. Their intersection contains the inherited first role. The worker selects it independently of the relative order of the other roles. From leaf width d₀=1 the stock target-width rule gives

$$
d_j=\max\{d_{j-1},\lceil(2d_{j-1}+1)/2\rceil\}=d_{j-1}+1=j+1 .
$$

Each Gⱼ has j+2 available roles, and both rich children have width j. Thus the width guard on the reorder passes. Each rich child inherits the distinguished role first, regardless of the order in which siblings are visited. No earlier sibling edits its interior. At a G₀ tip the parent trims the two-role list to width one, so exactly the other role is lost, carrying the original at that tip. Applying this argument to both rich children at every level gives the count.

**Completion on this family.** A leaf returns immediately. Inductively a returning child has the canonical descendant masks in its assigned order; only the first required-width roles occur below its root. Trimming its surplus root incidences is legal. For the succeeding role transport, the required labels in each target list are distinct. Each child width is smaller than its parent's available palette, so a spare label exists whenever a target label is occupied by another slot. Nested holding sets imply that a role absent from a child root is absent throughout that subtree. The stock routine can therefore gain the replacement top down and lose the old role bottom up without failing its occupied-destination guard. This realizes the target relabeling and gives the canonical descendant masks for the parent's return. All internal nodes in this family use the middle-rank branch. The finite runs below also check the independent verifier's complete rank-excursion and endpoint contract.

This construction uses n+3 roles including exterior w. Even without naming the separators, the width recurrence already requires n+1 available slots at Gₙ. Arbitrary depth here entails a growing palette and carrier. The two-child recursion was supplied in the definition of Gⱼ; the mathematics derives which operations propagate through it. It does not derive the branching geometry or a scale-invariant limit from the initial information alone.

## What remains at the receiving tips

The prospective check follows both originals born at each designated terminal tip in each arm through the entire run. The canonical terminal membership table is identical across source choices for a fixed presentation. “Distinguishing tips” below counts sites whose **own final x or y original presence** differs between source choices. The reflected presentation reverses the palette and all child lists together.

| Depth | Original-bearing first terminal cuts per arm | Parent destinations | Distinguishing tips, direct | Distinguishing tips, reflected |
|---:|---:|---:|---:|---:|
| 1 | 2 | 1 | 1 | 0 |
| 2 | 4 | 2 | 2 | 0 |
| 3 | 8 | 4 | 4 | 0 |
| 4 | 16 | 8 | 8 | 0 |

At depth four the direct presentations run for 255 and 115 edits. The reflected runs take 259 each. In the direct presentation every one of the 16 terminal birth sites has a difference in the *final owner* of at least one of its two originals, even though only eight can distinguish the preparations locally. In the reflected presentation even the final owners of all those tracked originals agree across the two histories. These final counts were checked only at the listed depths and presentations. They distinguish real transmission during the run from persistent receiver-side information after cleanup. [Registered repetition](NESTED_REPETITION_PLAN.md) · [Independent path checks and owner replay](nested_repetition.py) · [Exact outputs](nested_repetition.json)

## Reproduce all three checks

From the repository root, with Python and SymPy available:

```bash
audit=ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/custody_forced_parent
set -o pipefail
for study in first_anchor_input nested_anchor_relay nested_repetition
do
    python -B "$audit/$study.py" "$PWD" | diff - "$audit/$study.json" || exit 1
done
```

[First-anchor locality proof and contrasting single-incidence control](FIRST_ANCHOR_INPUT.md)
