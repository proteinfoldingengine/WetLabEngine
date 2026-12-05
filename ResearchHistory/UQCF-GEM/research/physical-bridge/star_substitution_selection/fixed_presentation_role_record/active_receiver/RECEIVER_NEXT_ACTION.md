# Which arriving information changes the receiver's next action?

With its entire local branch held fixed, the existing v16.52 receiver changes its first write when its parent sends a different leading role and the first leaf can accept either role. The same worker follows an identical path when an upward cut carries a different number or identity of original units at fixed memberships. A four-condition experiment separates these effects on the same tree and at the same physical source cut.

## One cut, two quantities varied independently

The root R has two binary branches, A and B, and a leaf C. A is the downstream receiver. Its initial state in every arm is A={0,1,2}, X={2}, Y={0,2}. B is the source of the common final role-4 loss into R. C holds 3. The whole tree, role palette, rank vector, expected endpoint, invocation, and order within each matched comparison are fixed. Every initially occupied site-role has one original. A role loss pushes its originals to its parent, as in the previously specified P1 lift.

Two interventions define the four preparations.

1. B holds roles 4 and 5 and one further role, either 0 or 1. Its two children hold 5. In the heavier preparation, its child U also starts with 4 and undergoes a legal role-4 loss into B. At the final B-minus-4 cut, the receiving root still holds exactly its own six originals in all four arms. For either surviving role, the complete membership tables immediately before and after that final cut are identical between weights. The heavy history delivers B's and U's role-4 originals to R. The light history delivers B's alone.
2. At either fixed weight, changing B's surviving role leaves the exact incoming role-4 packet and the root's post-cut custody identical. The resulting membership table changes at B. The unchanged caller finds a unique shared role between A and B and places it first in the role order it sends to A. The receiver starts with the same physical holdings and birth identities through its entry in every arm.

| Surviving role at B | Role-4 originals received at R | A's first write when X is first | Shared roles of X and Y after that write | A's first write when Y is first |
| --- | --- | --- | ---: | --- |
| 0 | B | X gains 0 | 2 | Y gains 1 |
| 0 | B, U | X gains 0 | 2 | Y gains 1 |
| 1 | B | X gains 1 | 1 | Y gains 1 |
| 1 | B, U | X gains 1 | 1 | Y gains 1 |

All **576 packet-size comparisons** produced identical complete worker paths. At fixed packet, all **288 X-first comparisons** changed both the first write and the inter-leaf overlap. All **288 Y-first comparisons** produced the same first write. Each denominator counts paired computations. They come from 288 four-cell blocks, or 1,152 verified outer calls. Each block used a common palette and branch presentation. We ran all sibling orders and all six relative orders of A's three roles, with the three exterior roles placed before or after them as specified in the registration. [Four-condition replay and exact counts](receiver_factorial.json)

## Why the next edit switches

Rank-one expansion in the original child call visits the first presented child with a missing role, then adds the first missing role in the received order. At X both 0 and 1 are missing. Whichever is placed first gets written. At Y only 1 is missing, so either order gives the same write. This argument also covers interleavings of the exterior roles outside the tested palette schedules, since the parent restricts the delivered list to A's actual roles.

The overlap starts at one in both arms. After the first X write, its intersection with Y has size two if the new role is 0, and size one if it is 1. Renaming any roles or exchanging the two leaves preserves this count. The difference is an intermediate relation on an already supplied tree. The full calls pass the original verifier and reach the same canonical endpoint in each matched comparison.

The simpler registered control used B as a leaf. It starts from identical whole-tree holdings with B={0,1} and executes one of two legal source deletions to leave 0 or 1. Both cuts have the same hitting rank and a false v16.26 threshold trigger. All 288 presentations of an A branch with identical singleton leaves switched the first physical role written. With the asymmetric A branch above, 144 of 144 X-first presentations changed the overlap and zero of 144 Y-first presentations did. In the X-first cases that first overlap difference disappeared on the very next child edit. A read-only call hook captured the inherited local arguments. An isolated replay of the original child on those arguments reproduced every first write. Restoring the source condition reproduced the whole outer path. [Direct observations and controls](receiver_next_action.json)

## Direct upward test with an identical full table at the cut

We also reran the earlier eight-site preparations where an A-to-root role-1 loss carries either A's original alone, A's plus its left grandchild's, or A's plus its right grandchild's. This is a single ordinary v16.52 invocation per preparation. At the loss all three arms match on the root's complete starting and immediate pre-cut custody, the ranks, the edge, the role, and the **entire worker table on both sides of the cut**. We checked transport with the archived exact P1 map.

In every one of the 576 orderings, all three arms gave the same first subsequent global edit, the same first subsequent edit on a direct child of the root, and the same **entire remaining global sequence**. Thus even changing which grandchild's original arrived, at fixed amount, had no effect on this worker's later edits. There were eight different first root actions across orderings. In the identity ordering each arm next added role 1 at B. [Paired continuation counts](receiver_next_action.json) · [Prior delivery construction](FORCED_SOURCE_DELIVERY.md)

## Scope and reproduction

The positive result identifies an actual parent-to-child input in the original recursive call. The source membership selects the leading role, and the receiver's own holdings determine whether that role changes its next write. The upward P1 grade can be changed without changing any subsequent decision in these tests. v16.52 takes memberships and ordered roles as inputs. It has no argument for transported grade or birth identity. Passing grade to a separate response routine would add a new connection. The physical availability of that grade, the initiation of the source event, and the origin of the carrier remain open.

The factorial and common-source controls explicitly run the archived v16.26 cut and supply its resulting holdings to the v16.52 call. That handoff and the preparation of the source are experimental premises. Inside v16.52 the original code selects the shared role, constructs the child call, and executes the resulting first edit. The experiments have author-side verification. Independent review is pending.

Run `python -B receiver_next_action.py` and `python -B receiver_factorial.py` from this directory. Compare stdout with the two same-named JSON files. The original [worker](../../../../../demos/v16.52-recursive-ternary-composition/producer.py), [verifier](../../../../../demos/v16.52-recursive-ternary-composition/verifier.py), [atomic cut](../../../../../demos/v16.26-consistency-increment-law/engine.py), and [exact P1 push](../../../../../demos/v16.25-pruning-refinement-closure/engine.py) are unmodified. The three staged registrations specify the [paired action test](RECEIVER_NEXT_ACTION_PLAN.md), [common-source and overlap controls](RECEIVER_NEXT_ACTION_CONTROLS.md), and [four-condition comparison](RECEIVER_NEXT_ACTION_FACTORIAL.md).
