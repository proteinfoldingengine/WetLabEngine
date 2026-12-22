# A unique first edit can force a return

The [archived binary proof](README.md#source-register) supplies an order for constructing a repair. Here the order is withheld from a deterministic choice rule. We distinguish a path that exists from a path that such a rule can follow.

## Model and quantifiers

Use a finite rooted full binary tree with n ≥ 2 leaves, n labels and a nonempty label set at each vertex. The root carries all labels. A child set is contained in its parent. A primitive edit toggles one membership at one nonroot vertex while preserving these rules. An internal value q is 1 for intersecting child sets, 2 for disjoint sets. A packed state has q = 2 everywhere inside. When a unit bound is imposed, at most one internal value may depart from 2 in any state.

A deterministic rule can stop or output one edit. It receives the current tree and may remember the entire history, starting with the packed state. It has no target, prescribed order of siblings or labels, random seed, clock or external record distinguishing otherwise equivalent vertices. Relabeling and tree isomorphism must transport its output in the same way. We call this **equivariance**. This assumption and the primitive operation are supplied. No assertion forces the rule to act.

We count labeled states on the same underlying tree, even if related by an isomorphism. A fixed leaf is one fixed individually by every rooted automorphism of the *unlabeled*, unordered tree. Let f be the number of such leaves.

## Five vertices

Take a direct leaf {a} and a center {b,c} with two leaves {b} and {c}. The only legal openings are the following additions.

| Edit | Image when b and c are interchanged and the two lower leaves are exchanged |
| --- | --- |
| Add a at the center | Itself |
| Add b at the direct leaf | Add c there |
| Add c at the direct leaf | Add b there |
| Add c at the b leaf | Add b at the c leaf |
| Add b at the c leaf | Add c at the b leaf |

The symmetry fixes the entire starting state. Thus a rule required to output exactly one edit can only add a at the center. Now the only fixed nonroot vertices are the direct leaf and the center. The only fixed label is a. The direct leaf cannot lose its sole label. The center can delete a. Consequently any second output must undo the first, even without a bound on q. Keeping a memory of the first step leaves this symmetry intact.

In contrast, in ordinary path search all five first edits succeed for all five other packed targets, under the unit bound. [The finite check](symmetry34.py) even forbids passing back through the start. The apparent unique choice comes entirely from the demand for a single symmetry-respecting output.

## Counting openings on any full binary tree

Distinct leaves have disjoint sets by separation at their lowest common ancestor. Thus they carry a bijection of the n labels. Every vertex carries exactly its descendant labels. An outside label there would violate disjointness at a higher split.

No deletion is possible. A legal addition is specified uniquely by a source leaf x and a strict ancestor u. Put the label of x on the child of u opposite the branch containing x. Conversely every available label at the parent that is missing from a child arises this way. Only q at u drops. Hence the number of legal openings is the sum of the depths of all leaves, counting edges from the root.

In fact, each such opening admits a unit route to **any** packed target if subsequent choices are unrestricted. Changing q only at u from 2 to 1 strictly lowers the sum-based width of this packed tree. By [exact connectivity with slack](CONNECTIVITY.md#one-spare-label), the resulting state connects at that modified profile to the state reached by making any corresponding addition at u from the desired target. Undo the latter addition. This is an existence proof and uses a given target.

Every tree automorphism induces exactly one label permutation preserving the packed assignment. Together these exhaust its symmetries. A fixed edit therefore requires a fixed source leaf. Conversely a fixed source fixes its ancestors and the opposite children, so every such edit is fixed. For this starting isomorphism class the possible deterministic equivariant first outputs, excluding stop, number exactly

**the sum of the depths of the individually fixed leaves.**

A fixed choice extends over the class by transport. There is precisely one when there is one fixed leaf and it is directly attached to the root.

## Exact number of reachable packed assignments

Across all deterministic equivariant rules with history as above, the number of packed assignments attainable from a fixed packed start, including the start, is **f!**. The same count holds with or without the unit bound.

**Necessity.** Each symmetry of the initial state fixes the first chosen edit and hence the next state. Induction on the history shows that it always fixes the chosen vertex and the chosen label. Any leaf moved by some starting symmetry is therefore frozen. Only labels of individually fixed leaves can be permuted at a later packed endpoint. The packed characterization forces every internal set from the leaves. This gives at most f!, including 0! = 1.

**Sufficiency.** Transpose any two fixed leaves. From their lowest common ancestor, add each leaf's label down the opposite path in parent-first order. Remove each original label up its old path in child-first order. All affected vertices and labels are individually fixed. Prefix containment is maintained and only the two branches at the lowest common ancestor overlap temporarily. This is the partition exchange of [v16.41, row 3598](../batch33/README.md#source-register). Compose such exchanges. To realize a particular sequence as a rule on histories, prescribe the next edit on each prefix and transport to isomorphic histories. This is well-defined because the stabilizer of a prefix is contained in that of the initial state, and every listed edit is fixed by that initial stabilizer. Stop at completion or on any history outside these classes.

The count ranges over rules. It supplies neither a preferred permutation nor a single policy reaching every endpoint. A particular memoryless policy may have fewer options. In particular, a unique non-stop opening implies f = 1 and thus **no different packed endpoint**, even though every opening can begin an unrestricted repair.

## How long before a return?

A mandatory immediate reversal is specific to certain shapes. Under the unique-opening condition let x carry a, with other root child V. Only a can be toggled, and only at vertices fixed by every starting symmetry. The other leaves stay frozen and x must keep a. In the V subtree, extra occurrences of a must be closed toward V. Under the unit bound any nonempty extra set already lowers the root value. Branching would lower another q. Thus the extra occurrences form exactly one path from V to an individually fixed vertex, or the set is empty. Conversely all those states are reachable by adding a down that path. Adjacency consists of extending or retracting the end. These are paths available across rules with history.

If V has isomorphic children they can be exchanged, leaving only reversal after the first gain. If the children differ, both are fixed and can each accept a. A seven-leaf example takes x opposite a subtree whose children are a two-leaf fork and a balanced four-leaf tree. Neither child subtree has an individually fixed leaf. There is one opening but three next edits including reversal. A second forward choice can therefore exist without enabling a different packed assignment.

## Changing the primitive

For the five-vertex example, allow a single operation to change two memberships simultaneously. Both lower leaves can gain their missing labels together. With a record of the old labels, both can then drop their originals together. The exchange respects the symmetry and only the lower q ever falls. This control changes the allowed operation. It supplies simultaneous updates and memory, and establishes no physical trigger or native scheduling principle.
