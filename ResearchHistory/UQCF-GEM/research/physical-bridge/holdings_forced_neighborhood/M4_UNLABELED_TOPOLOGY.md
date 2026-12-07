# One archived membership write distinguishes two unlabeled rooted shapes

[PR #186](https://github.com/proteinfoldingengine/WetLabEngine/blob/f0ed374287abb3bc34b173ec108a37dd5862eab4/ResearchHistory/UQCF-GEM/research/physical-bridge/holdings_forced_neighborhood/RESULT.md) recovered a different **named** parent for site X after one M4 write. Its two final 13-site trees are isomorphic as bare rooted trees. This extension asks whether a corresponding difference survives removal of **every** site and role name. It does, in one finite prepared example under the inherited topology class. The write is from the original [v16.54 M4](../../../demos/v16.54-parent-support-connectivity/mechanisms.py); the tree is inferred after the write, not passed to that operation.

## Construction

Start with the 13-site cover-preserving rows of PR #186. Add four sites with singleton roles U={10}, V={11}, J={12}, K={13}. Add roles 10 and 11 to R, A, B and X; add 12 and 13 to R, A and F. Everything else stays fixed. The two active preparations differ only in Z holding {9,2} or {9,5}; in the neutral control Z holds {9}. X starts with the same holdings in every arm. A row is not a vertex position; alphabets merely identify entries so the two tests are auditable.

Run the same supplied `clone(8,9)` command in each arm, with floors one and the initial measured cover number as in PR #186. This operation takes the holdings, not a tree, parent array, or externally chosen target site. The unique slot is Y, the unique demand is from Z, and the original M4 record is checked by the original independent verifier. The active arms each perform exactly one primitive addition at Y (2 or 5); the neutral arm does nothing. Both active covers remain 8; neutral remains 9. The 56 presentations per arm combine all cyclic and reflected presentations of the fourteen roles with original and reversed row orders; the supplied command is relabeled along with those roles.

## Shape without site or role names

For each table, infer the exhaustive compatible rooted trees using strict support inclusion along child-to-parent edges, distinct supports, and allowed outdegrees {0,2,3,4}. All trees with these properties are enumerated, not just selected examples. A rooted canonical encoding recursively sorts the children's encodings before enclosing them in parentheses. It contains no site or role names or child ordering.

| Z held before write | Named trees before → after | Distinct bare shapes before → after | Signature of the unique after-tree |
|---|---:|---:|---|
| {9,2} | 3 → 1 | 2 → 1 | [1,1] |
| {9,5} | 3 → 1 | 2 → 1 | [0,2] |
| {9} | 17 → 17 | 5 → 5 | No unique tree |

The two active arms admit **the same set** of two bare shapes before the write (not the same named trees or the same multiplicity of each shape). Afterward the arms determine **different** shapes. A simple distinguishing signature is: among the root's four-child branches, count the nonleaf children of each, then sort the list. One result has a branching child in each of its two four-child branches; the other puts both branching children in the same branch. This signature is intrinsic to the bare rooted tree, not to the supplied names.

Why: R is the unique full support. A, B, C and D are incomparable maximal proper supports, so they fill R. E and F must be under A, H and I under B. In the role-2 arm, Z and the updated Y fill A's last two slots, so X and W go to B; the role-5 arm reverses this capacity argument. The new singleton sites cannot go to the already-full ancestors A, B or R, so U,V must join X, and J,K must join F. Thus F contributes a branching child to A in both cases, while X contributes one to B or A according to the source arm. The two outputs cannot be made equal by relabeling vertices, relabeling roles, or reordering siblings.

## Controls and boundaries

A direct parent assignment search and a disjoint child-block exact cover agree on every edge set in the [replay](m4_unlabeled_topology.py). A simultaneous example renaming all sites and reversing all roles preserves the canonical counts and shapes. With no command, both bare shapes remain. Reversing the command on the same initial rows removes the source distinction and restores the neutral ambiguous table; the verified reverse active runs increase cover 8→9 and are not exact-cover controls. Raising the child cap to five gives 105 or 129 named trees after the active writes, with ten shared bare shapes, so the arity bound is a substantive premise. Restoring the original 13-site construction yields identical final bare shape codes.

This is a constructive **identification** result: a stock incidence write removes one of two previously possible unlabeled shapes under a supplied admissible class. It is not a demonstration that a physical network changed its actual edges, that a native receiver constructed or accessed the inferred tree, or that the command launched without a caller. The supplied topology axiom and global comparison of holdings remain explicit. No physical clock is used in the inference; no claim about the physics of time, gravity or quantum information follows.
