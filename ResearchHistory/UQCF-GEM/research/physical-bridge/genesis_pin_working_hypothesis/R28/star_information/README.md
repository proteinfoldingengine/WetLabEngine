# STAR-INFORMATION · Does global information force all 96 links?

**No, if preservation means retaining every distinction among possible configurations.** We use no physical operation as a premise. A bijection is a logical countermodel to a proposed implication. Identity already permits absence. The stronger countermodel below pairs the complete graph of admissible edits with the graph missing all 96 partner links, without an external memory of which links were present.

## Domain and proof

Use the [previous result](../star_completion/README.md). G denotes the original restricted star edit graph, H the same vertices after removing the matching M of 96 links. The domain consists of X(A) = H plus A for every subset A of M, including the extremes, and their vertex relabelings. Treat A as variable data, not as 96 independent physical degrees of freedom.

1. In H exactly 192 vertices have 21 vertices at shortest distance two. The same set W occurs in every X(A). Only distances between chosen partners change, from three to one. Neither value is two. Equivalently the radius-two shell is unchanged for each vertex by the previous matching theorem.
2. H has no edges inside W. Therefore the edges of X(A) inside W give exactly A. Temporarily removing them recovers H. From H alone recover M by the local distance test of §4.19.21. This is a mathematical definition, not a prescribed restoration process.
3. Complement membership in M, leaving all other edges untouched. The resulting graph X(M minus A) yields the same W, H, M. Applying the rule again recovers X(A). Every step commutes with arbitrary vertex renamings. No ordering, hidden copy of A, clock, or flag is required. The rule also induces an involution on isomorphism classes, where the number of distinguishable inputs may be smaller. In particular G and H remain distinct because their edge counts differ.
4. For fixed labelled H all 2^96 patterns are distinct. Complement preserves their pairwise Hamming distances and transports any probability law without changing Shannon entropy. Erasing every occupied link unconditionally instead maps all patterns to H, losing 96 bits for a uniform labelled input. Complement is different: H as output uniquely identifies G as input under this bijection. A bare graph alone need not identify which rule was applied.
5. Optional quantum check: on a Hilbert space with orthonormal basis indexed by labelled patterns the same permutation extends linearly to a unitary. It preserves inner products, including coherent superpositions, and tensoring it with identity preserves joint distinguishability with a reference. This is an encoding example only. No basis or physical interaction is derived.

## Boundaries

The countermodel preserves configuration information, not the internal graph metric. If one separately requires all original G distances to remain literally identical, unit distance is adjacency, so every link is required. Preserving the known full edge count also selects G within this family. Preserving only the distances outside M permits every subset. Even demanding symmetry under every automorphism of H allows both extremes. Insisting on the original rule that all legal toggles appear fixes G by definition. These structural premises exceed lossless encoding. No argument requires an actual change. The fixed graph H with no event remains consistent with its own data.

Run python verify.py (Python 3.10+) and compare REPLAY.txt. The finite inputs H, G and W are checked directly. The program tests a nested chain of 97 patterns, including both extremes, and one anonymous vertex relabeling. The proof covers every subset and every relabeling. It does not claim 2^96 separate simulations.
