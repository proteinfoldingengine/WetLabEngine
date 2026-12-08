# How much history is missing at an exact return?

A single uninterrupted call of the archived v16.53 normalizer can revisit exactly the same complete membership and original-unit custody tables arbitrarily many times, then act at different physical sites. For the family below, reproducing its entire finite continuation, including when to stop, requires exactly d bits of extra persistent state at nesting depth d. This counts the information a deterministic replay must carry beyond the fixed input and current decorated tables. It does not count bits retained by a receiver in those tables.

[Prospective test](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7450186542). The exact bound, counter decoder and recent-history control were obtained after registration. The earlier single-phase result reconstructs one root plan with one saturation bit. The present result covers enclosing recursion from original entry through return.

## Family and proof

Start with a binary node of rank two whose two leaves hold disjoint singleton roles 0 and 1. At each level wrap the previous tree as the first child of a rank-one node with three additional leaf children. Use two roles, fixed preorder and the archived canonical initial memberships. The binary node needs width two, and each wrapper also has width two. Its spine child holds both roles and its three side leaves each hold only role 0. The canonical binary call makes no edits.

Let W(d) denote the global edit word of the depth-d subtree, using the same physical site names when that subtree is invoked again. The four-child worker first normalizes its children, performs its root expansion and contraction, then normalizes its children again. Only the spine child can make recursive edits. At level d the root adds role 1 to each of its three side leaves in order and removes it from the same three leaves in order. Write this six-edit block as B(d). Every gain opens an empty custody slot, every loss closes an empty slot, and every original remains at its initial site. The block restores the whole table at its end and at no interior position. Consequently W(0) is empty and

    W(d) = W(d−1) B(d) W(d−1).

The stock call has 2^d−1 blocks, hence 6(2^d−1) primitive edits and exactly 2^d visits to the initial decorated table, including entry and completion. Each of the d levels acts first after some visit; the last visit halts. The rank profile stays exact because 0 remains common to every wrapper's children and the binary leaves keep disjoint roles. The original verifier also admits the single-frame path at this canonical input. Admissibility alone permits completion at entry.

## Lower and upper bounds

Fix the tree, roles, targets and presentation. At the 2^d equal visits the remaining primitive words have different lengths. A deterministic autonomous replay which merged any two of those visits into the same full internal state would produce identical subsequent edits and stopping behavior. It therefore needs at least 2^d distinguishable extra states, or d bits. All persistent control counts, including a program counter, recursion stack, external index or stored trace if one is supplied. The bound is on reproducing this specified word, not on finding any valid path to the endpoint. Choosing only the very next edit at a canonical visit distinguishes d possible edits plus stopping, a weaker bound.

A d-bit counter suffices for this family. Start at zero and increment whenever a primitive edit restores the canonical table. Stop at 2^d−1. For any smaller count n, number the levels from the innermost starting at one. The next block level is one plus the exponent of 2 dividing n+1, by the displayed recurrence. Within the block its three side-leaf role-1 memberships have six distinct pre-edit patterns, so the current table determines the next primitive edit. This decoder was checked against every emitted edit and stop. It is an analytical reconstruction executed after the stock run.

## Matching recent history

At two nonterminal visits, immediately after the initial W(d−2) and after the initial W(d−1), the next actions occur at different levels. Both visits end with the identical physical W(d−2), including every global membership and custody frame. This follows from the recurrence for d at least three. Thus no fixed-length window of recent edits and frames suffices for this family at arbitrary depth. A running observer with persistent memory could distinguish those visits.

| Depth | Sites | Primitive edits | Identical visits | Distinct immediate edits, excluding stop | Proven identical preceding edits at two nonterminal visits |
|---:|---:|---:|---:|---:|---:|
| 3 | 15 | 42 | 8 | 3 | 6 |
| 7 | 31 | 762 | 128 | 7 | 186 |
| 10 | 43 | 6,138 | 1,024 | 10 | 1,530 |

Run python v1653_recursive_return_memory.py to reproduce v1653_recursive_return_memory.json. The replay checks ten full archived calls at depths 1–10, all primitive edits and ranks, full original custody at every return, zero originals on every loss, and the counter predictions. The proof extends the recurrence to arbitrary finite depth mathematically. Implementation resources limit executable depths.

The named tree, palette, rank targets, presentation and initial invocation are supplied. Repeated visits are aligned after execution. The inherited custody calculation follows each stock edit; the normalizer operates on membership. An original transported through a return can persist in other fixtures. Here no original moves. The missing history belongs to the execution's recursive control, and a choice of the next site cannot be recovered from the returned tables alone.
