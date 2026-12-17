# Preservation, correspondence and global identity

## Fixed endpoints

For k contexts use the local values A=0 and C=1 in all contexts and let B have any binary profile of length k. Each coordinate defines an equivalence by equal value and distinguishes A from C. All 2^k profiles work. Only the two constant profiles admit one exact common classification. Equality of complete profiles gives a common refinement for every profile, preserving positive distinctions while allowing extra distinctions. There is no requirement to replace the individual classifications by the refinement.

## Unordered local pairs

Without any cross-reference, even asking which appearances represent the same distinction needs an interpretation. Grant reversible pair correspondences as a strong test. The unordered pair is preserved along every correspondence. By choosing arbitrary local names, write s(ij)=0 for agreement and 1 for exchange. A global identification with a common pair exists precisely when local name changes b(i) can solve

    s(ij) = b(i) XOR b(j)

on all edges. Adding these equations modulo two around any cycle gives zero. Conversely, choose any spanning tree of a connected graph, any root bit, and propagate the equations along its edges. Every remaining edge is satisfied exactly when its fundamental cycle has even parity. The tree and root are proof devices. This is the standard [signed graph balance criterion](https://people.math.binghamton.edu/zaslav/Tpapers/vvs.pdf), Theorem 1.1.

For n vertices and m edges there are m−n+1 independent cycle checks because each fundamental cycle has a unique non-tree edge. Once tree signs are fixed, each other edge can freely change its own check. There are 2^(n−1) aligned assignments since the two choices of root bit give the same signs. Every tree permits alignment. One odd cycle suffices to obstruct it. Local renamings preserve every cycle parity, and all parity values together classify assignments up to such renamings on a fixed indexed graph. No sign is forced by bijectivity.

Independently, form a graph whose vertices are the individual local alternatives, with edges joining corresponding alternatives. A connected base gives at most two components, since each alternative is connected to one of the two root alternatives by tree edges. A closed loop that exchanges alternatives joins these components. Otherwise they stay separate and each defines a consistent choice. The code compares this component count to exhaustive global label assignments. In the connected lift every tag required to agree along all edges must be constant. Such a tag cannot also distinguish the local alternatives.

## Arbitrary finite numbers of alternatives

Give each edge a bijection and its reverse the inverse. An exact common naming is possible precisely when every closed composition is the identity permutation. Necessity follows by cancellation. For sufficiency, use any paths from a base context to identify the other contexts. Two paths agree because following one and reversing the other is closed. A single consistent choice only needs a base alternative fixed by every closed composition based there.

In a triangle of three-element contexts there are six choices per edge. Fixing any two edges, the remaining six choices realize each permutation once around the triangle. The identity fixes three alternatives, the three exchanges each fix one, and the two three-cycles fix none. Multiplication by 36 gives the three counts checked by direct enumeration. These are examples of static consistency, independent of any physical transport or time.

## Scope

A local bijection preserves distinctions even when the composed correspondence depends on the path. Demanding path independence adds a constraint. When that demand fails, the combined assumptions have no model. This fact does not choose a repair, introduce an ordering, or imply that any physical transformation occurs. No claim about empirical quantum dynamics or a new graph theorem is made.
