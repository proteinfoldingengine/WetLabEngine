# When a pair is necessary, and when it is the only smallest opening

An ordered repair algorithm can choose one leaf before another. A rule that must respect every symmetry of the starting tree may have to change two memberships together to reach a different finished arrangement. This requirement is conditional on reaching a different arrangement. The rule can always stop.

## Rules and conventions

Take a finite unordered rooted tree with two or three children at each internal vertex. There are n leaves and n labels. The root carries all labels. Every other vertex carries a nonempty subset of its parent's labels. At each internal vertex v, q(v) is the minimum number of labels meeting every child set. The loss is the sum over internal vertices of degree minus q, where degree counts children. A packed state has loss zero, equivalently pairwise disjoint child sets at every split. In such a state every leaf holds one distinct label and each vertex holds exactly the labels of its descendant leaves. Indeed the leaves are disjoint, and an outside label at any vertex would create overlap at an ancestor.

Start packed. The rule is deterministic, may remember its entire history, and may stop. It receives no prescribed goal, order, random seed or record distinguishing equivalent branches. Transporting a history by a tree isomorphism and a relabeling must transport the output by the same maps. A step adds a nonempty set of absent memberships or deletes a nonempty set of present memberships. All toggles in the step have the same sign. Only the resulting state must satisfy the nesting, nonemptiness and total loss bound of one. The root is fixed. We separately consider steps that mix signs below.

Count labeled packed assignments on this same tree, including the start, attainable **across** such rules. This convention asks what a rule of this kind can do. It supplies no single rule that must visit every attainable assignment.

**One orbit at a time.** Every permitted same-sign step invariant under the starting symmetries can be split into whole orbits of memberships under those symmetries. Every orbit has a common vertex depth. Add in increasing depth or delete in decreasing depth, taking one orbit at a time and choosing any order of orbits tied in depth. This preserves nesting and nonemptiness, since added parents are available first and deletions retain the final sets. Every local q can only decrease during additions and can only increase during deletions. Hence all intermediate losses are bounded by the larger endpoint loss. This establishes a possible serialization into invariant groups. It need not preserve a specific rule’s decisions on longer histories, and it does not permit breaking a single orbit into individual edits.

## Count

Let G be the rooted automorphism group of the unlabeled tree. Identify each leaf with its starting label. Every g in G together with its induced relabeling fixes the start. A vertex is fixed if every g leaves it in place. Let f count the fixed leaves.

At each **fixed** parent p with exactly two mutually isomorphic children B and B′, include one factor. The parent can have a third child of a different shape. Let t be the number of leaves in B that are individually fixed under every rooted automorphism **of B alone**. Each such leaf has a unique corresponding leaf in B′ because any two isomorphisms differ by an automorphism. A triple of identical children supplies no factor.

The number of attainable packed assignments is

**f! × ∏ (2ᵗ t!)**, with the product over the indicated parents.

The count holds even when every step is limited to one toggle or a pair of corresponding toggles. With only one toggle per step it becomes **f!**. The empty product and 0! are both one.

## Why the other leaves are frozen

Every starting symmetry preserves the full subsequent history, by induction using the rule's transport property. A vertex with a deficit must therefore be fixed. Otherwise its entire orbit would have the same positive integer deficit, exceeding the total bound. Below any moved vertex all vertices are moved by at least one symmetry. Every internal split there remains disjoint.

Consider a group of r identical child subtrees, r equal to two or three, each with m leaves. Local permutations of these copies are tree automorphisms acting trivially on all leaves outside the group.

1. **Parent not fixed.** Its child sets must be disjoint. An outside label at any copy root would appear at all r copy roots by local symmetry. Thus only the original rm labels are available. Each copy needs at least m by disjointness of its leaves. This fills every root exactly and fixes its size at m. No step of one sign can change its membership without changing its size. The copy's own m labels are then exhausted by its m disjoint leaves. Their singleton assignments cannot change in a step of one sign.
2. **Three identical children at a fixed parent.** An outside label in all three would cost two. A first change to the child roots cannot delete from a copy of size m. A gain of a label from another copy would give that same label to both rivals, since the rivals can be exchanged while keeping the source still. The source still carries it during an addition. This also costs two. Thus these copies remain frozen.
3. **Two identical children at a fixed parent.** At any packed endpoint, outside labels cannot occur at these two copy roots, because local exchange would put each in both copies. Their disjoint leaves therefore use precisely the original 2m labels. Inside each copy, a leaf moved by an internal symmetry lies below a repeated child group. To find it, follow the leaf's path to the first child movable under a symmetry of the copy. The parent of this group is itself moved by the global exchange of B and B′. Case 1 freezes that leaf. This leaves exactly t corresponding pairs to rearrange. The global exchange requires that pairs map to pairs, allowing at most t! permutations of the pairs and two orientations of each.

These cases cover every nonfixed leaf by taking the first moved child on its path from the root. Thus only f fixed leaves and the indicated corresponding pairs can change. With singleton steps a moved leaf can never be edited at all, since its edit has a distinct symmetry image.

## How to attain the count

Two globally fixed leaves can exchange labels by singleton edits. From their lowest common ancestor add each label down the other path, starting at the top. Then remove each original up its old path, starting at the leaf. Only the split at the common ancestor can lose one. In the ternary case the third child stays disjoint. All affected vertices and labels are fixed.

For corresponding pairs at p, write x and x′ for the two labels currently held in one such pair. In B replace x by x′ throughout its entire role, while doing the mirror replacement in B′. Add the new label down the path from the copy root through the leaf. Then delete the old label up the path from the leaf through the copy root. Each step toggles two memberships at corresponding vertices with corresponding labels. The path is fixed within each copy. Nesting and nonemptiness persist, and throughout each copy the extra label appears only on a single path. At p only B and B′ can overlap, costing at most one. Each completed replacement restores packing. This realizes an individual pair flip.

To exchange two positions inside each copy, let x,y be at the two positions in B, with counterparts x′,y′ in B′. Lend x′ to the root of B and x to the root of B′ in one paired addition. Keep both expanded copy roots unchanged through the next three replacements. In the proper descendants of B perform the replacements in the table, always mirroring in B′. Each replacement adds the new label down to the indicated leaf before withdrawing the old label up to, but excluding, the copy root.

| Replacement in B | Replacement in B′ | Labels at the two positions in B after completion |
| --- | --- | --- |
| x to x′ | x′ to x | x′, y |
| y to x | y′ to x′ | x′, x |
| x′ to y | x to y′ | y, x |

At each replacement the incoming label is present at the copy root and absent throughout its proper descendants. After all three replacements remove x′ from the root of B and x from the root of B′ together. No descendant needs these loans now. Throughout, the only deficit is at p, where the same two copies overlap. Packing is restored after the loans are withdrawn. The mirror at each step is determined by the *starting* symmetry, so the paired edits are invariant sets. These transpositions and individual flips generate the entire factor 2ᵗ t!. The factors can be executed in succession.

For a particular sequence, define the next step on each history prefix and transport it to isomorphic histories. This is well-defined since every listed output is invariant under the initial stabilizer and the stabilizer of a prefix is contained in it. Stop elsewhere. This proves existence across rules with memory. It does not derive the sequence or its initiation from the starting data alone.

## A necessary pair versus a unique first pair

If f is zero or one and some t is positive, **every route to a different packed assignment must include a simultaneous edit**. If f ≥ 2 a singleton route exists. If f ≤ 1 and every t vanishes there is no different attainable packed assignment under these rules.

For f = 0 there is no singleton opening. The following counts all two-toggle openings. At each contributing p let s count the fixed children off the two copies at p, plus all fixed children off the path to p at each strict ancestor of p. The number is **Σ t(1 + s)**.

There is no initial deletion, since every nonroot membership supports a nonempty leaf or is a leaf's only label. With no fixed label, two invariant additions must use a two-element label orbit, each exactly once. Such an orbit is precisely a corresponding pair counted by t. A first moved child has at least two possible images, and any further internal motion would multiply the orbit size. Each addition therefore has to be attached to a parent already holding its label. That parent lies on its source path.

Inside one moved copy an addition into a sibling of the source path would create a deficit at a moved vertex. At p the two labels can cross to the opposite copy roots, or both enter a fixed third child. Above p both can enter the same fixed off-path child. A moved alternative off that path can be exchanged with a sibling independently of both source labels, precluding a single destination for each. These are all possibilities. Each listed opening lowers only the indicated split by one. The two labels collectively still link only two children there.

- **Unique smallest opening.** Put two identical branches at the root. Each branch has one direct leaf and a three-leaf tripod as its other child. There are eight leaves, f = 0, t = 1 and s = 0. The only two-toggle opening crosses the direct leaves' labels into the opposite branch roots. The mirrored replacement finishes the swap in four paired steps including that opening. Only the start and this swap are attainable packed assignments.
- **Two smallest openings.** Put two leaf children and a three-leaf tripod at one root. There are five leaves, f = 0, t = 1 and s = 1 at the outer pair. The two leaf labels can cross, or both can enter the tripod root. A necessary pair need not be uniquely located. The first draft used a binary fork in place of the tripod. Enumeration caught a third opening there, since the fork's own two leaves can also cross. The checker preserves both cases.
- **Why t! matters.** Give the root two identical four-leaf branches, each a direct leaf opposite a three-leaf branch made of a leaf and a fork. Each four-leaf branch has two individually fixed leaves. The eight-leaf tree admits eight packed assignments, including exchanges of the two corresponding pairs.

“Smallest” compares nonempty edits by number of memberships. This comparison is an extra criterion if larger steps are allowed. Even a uniquely smallest opening does not exclude stopping or reversing.

## A unique opening without a size preference

If all nonempty same-sign steps are allowed, **exactly one invariant opening exists if and only if the root has two identical child trees B whose own automorphisms act transitively on the leaves of B**. Transitive means that any leaf can be carried to any other. For m leaves per copy, the unique opening has 2m gains. It gives each copy root all the labels from the other.

To see necessity, a tree with no children has no move. Three identical root children are frozen by the preceding argument. If at least two root children are fixed, the entire palette of either can be copied into the other, giving two openings. If exactly two of three children are identical, their two palettes may be copied across to each other, or both may be copied into the third child. Each choice lowers the root minimum from three to two. This leaves only a binary root with identical children. For every orbit of leaves of B, the corresponding labels can cross to the opposite copy roots in both directions as one opening. Two or more such orbits would give at least two choices.

For sufficiency, a first gain must change a copy root. Otherwise the original tight palettes still suffice only for their original packed copies, since all their internal splits must remain disjoint. Transitivity and exchange of the copies require every label to cross. For m > 1 no imported label can descend farther. The receiving copy’s automorphisms fix the imported label and act transitively on its immediate children, by leaf transitivity. The label would have to enter every such child, creating another deficit. Original memberships within the copy already exhaust its original labels under disjointness, so no other gains are possible. For m = 1 there are no descendants to edit.

This distinction persists after the opening. If m > 1 the copies have no individually fixed leaves and the sole nonempty next step is reversal. No imported label can descend, the original memberships must remain to support the singleton leaves, and all imports form one orbit. Thus even an arbitrarily large unique first group can lead only back, for example when each B is a complete binary tree of increasing depth. If m = 1 the two leaves can instead drop their original labels together, using the initial record to distinguish them. **The bare two-leaf fork is the only tree with both a unique nonempty opening of unrestricted size and a different attainable packed assignment.** No rule is required to take the opening.

## What changes if simultaneous additions and deletions can mix?

With unrestricted batch size and both signs in a step, any packed assignment invariant under the starting symmetries can be reached in one step by toggling its symmetric difference from the start. The permissible assignments are exactly permutations of the leaves commuting with all g in G. Necessity follows from history invariance and sufficiency from this single step. No intermediate loss is needed.

For example, on a balanced four-leaf tree with two identical forks, f = t = 0. Same-sign steps cannot change the packed assignment. Mixed toggles can exchange both pairs of sibling leaves in one step, changing eight memberships. That exchange commutes with all the tree symmetries.

On a bare ternary tripod, the full permutation symmetry permits only two nonempty invariant incidence orbits, the three original diagonal memberships and the six off-diagonal memberships. No new packed state is invariant. Adding all six off-diagonal memberships would lower the root minimum from three to one. A mixed step toggling all nine memberships instead gives every leaf the two labels it lacked, lowering the minimum only to two. This allows a temporary change under unit loss, while still providing no different packed destination.

All conclusions depend on the supplied operation, symmetry, history and loss conventions. No physical interaction, clock, schedule or obligation to act follows.
