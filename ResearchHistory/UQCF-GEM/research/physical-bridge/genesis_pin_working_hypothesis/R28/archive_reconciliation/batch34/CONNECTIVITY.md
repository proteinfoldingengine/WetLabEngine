# Exact connectivity and allowed repair locations

This extends the binary construction in [v16.50](README.md#source-register). The original result establishes a repair of cost at most one. Here we ask when no cost is required and which locations may be used. These are graph statements under supplied edits and endpoint constraints.

## Setup

Take a fixed finite full binary tree. Its root carries a palette P of size k ≥ 1. Every set is nonempty and contained in its parent's set. One primitive move toggles a single label at a nonroot vertex. The target profile assigns 1 at overlapping child sets and 2 at disjoint child sets, with leaves fixed at 0. Exact endpoints have this same profile. Given a set D of internal vertices, a path may temporarily depart from the profile at **at most one** vertex at a time, and only inside D. Editing a vertex is different from changing q there. D empty gives exact paths.

Width w is 1 at a leaf, the maximum of the child widths for root value 1, and their sum for root value 2. This is the v16.50 feasibility test. Sizes must accommodate both children, disjointly for value 2. Conversely, choose overlapping initial segments or disjoint blocks of the required sizes and recurse. A child that is a leaf takes its assigned set. A tree consisting only of the root holds all of P. Thus k ≥ w is necessary and sufficient.

## One spare label

**If k > w, all endpoints connect with every q exact.** Prove this by induction. The leaf case is immediate. At an overlap root expand both child supports to P, retaining the common label. Expansion does not affect the values within the two subtrees. Each subtree has slack and can be joined exactly to the same full-palette representative as at the other endpoint. Reverse the second expansion.

At a disjoint root with child widths a,b, the two supports can be reduced to sizes a,b exactly. A child larger than its width has slack internally. By induction on that child it can reach a configuration with all proper descendants using only a chosen width-sized subset of its support. This configuration exists by feasibility applied on that subset, followed by root expansion within its block. Remove the unused labels from the child root one by one. For a leaf just trim directly. A child already at width requires no trimming. There is now at least one globally unused label outside both child sets, available from the parent.

Use the spare to replace an occupied label in one child subtree. Add the spare wherever the old label occurs, top down including the child root. Remove the old label everywhere bottom up. During additions the children covered by the spare at every vertex are a subset of those covered by the old label. During deletions this domination reverses. Thus the inner minima stay exact. The parent still has disjoint sets. This is the archived complete-role substitution argument. A direct replacement introduces any desired free label. Three replacements through a spare exchange colors in opposite blocks. This connects all ordered block assignments of sizes a,b. Finally lend the spare to each block separately. Use induction at width plus one to reach any desired compact arrangement on that block, then withdraw the spare. This connects both endpoints through a common representative and proves the slack claim.

## Recursive test at any allowed set

Apply the following rules to each subtree using its current fixed root palette. Use only the allowed locations in that subtree.

1. A leaf or a subtree with slack has a single class.
2. At equality k = w, if any allowed vertex with target 2 would **lower the subtree width** when its value alone becomes 1, there is one class.
3. Otherwise at an overlap root, expand both child sets to P. Compare the child classes independently on this full palette. Both must agree.
4. Otherwise at a disjoint root, the two ordered child palettes must agree between endpoints. Compare child classes recursively with these palettes fixed.

For a count instead of an endpoint test, take the product of the child counts in rule 3. In rule 4 multiply that product by the number of choices of the left palette, the binomial coefficient k choose a. The right palette is then fixed. The class counts depend only on sizes, by relabeling.

**Why rule 2 works.** At the indicated split add a label of one child to the other child root. Its parent contains it. Only the q at the split changes. The modified profile has slack, so the two modified endpoints connect exactly by the preceding theorem. Reverse the final auxiliary addition. The indicated vertex alone suffices.

**Why rule 3 is exact.** Expand both children to P while preserving overlap. Connect the subtrees in succession and undo the target expansions. Conversely project any allowed path to the descendants of each child with that child's root reset to P throughout. Its own support has no effect on its inner q values. Ignore repeated projected states. This gives valid restricted child paths. Each child's possible classes can be combined freely because the expanded supports overlap.

**Why rule 4 is exact.** A disjoint tight root is itself width-lowering, hence it is forbidden in this case. At every state both child widths stay at least their targets. An increase cannot reduce width. A permitted decrease that reduced either child width would reduce their sum, contrary to rule 2 being inapplicable. Therefore the child sets must still be disjoint of sizes a and b exhausting k. A single membership edit cannot change this partition. Inside each block the restricted path criterion is necessary by projection and sufficient by serial concatenation.

The recursive classification uses the unit bound. It does not cover simultaneous multiple departures. For example on the balanced four-leaf tree at k = 2 and profile (1,2,2), four exact classes become two if either one center may deviate, and one if both may deviate serially. At k = 3 there is one exact class without using any deviation.

[Finite checker](binary34.py) · [Results](binary34.json) · [A consequence for selecting edits](SYMMETRY.md).
