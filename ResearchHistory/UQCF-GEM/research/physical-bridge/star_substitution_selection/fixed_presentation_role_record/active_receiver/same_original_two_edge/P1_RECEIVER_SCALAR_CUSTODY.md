# One disappearing amount suffices for joint recovery

At an actual one-site loss, suppose the holders of the site receive its address and the amount the losing chart is about to erase. Each surviving holder can then update its grade from its own current record alone. No donor ancestor totals, retained donor chart, receiver history or source label are needed for this update. The original nonnegative grade remains exactly recoverable from the current charts after every edit. This is a proposed grade-bearing law at an existing support event. The stock membership worker still has no instructions to read and deliver the amount.

[Initial test](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7465472234) · [Scalar update prediction](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7465488331) · [Multiple-holder control](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7465517212) · [Executable](p1_receiver_scalar_custody.py) · [Exact results](p1_receiver_scalar_custody.json)

## Receiver-local update at a loss

Use a finite rooted tree, ancestor-closed charts covering it, one nonnegative initial source g, and initialization by its original P1 projections. Every primitive edit adds or removes one site in one chart and preserves the union. A gain places zero at the new site. A loss projects the donor by P1. The removed site v is a leaf of the donor chart, so its pre-cut coefficient a is its full subtree amount there. The [reviewed cut residual](P1_CUT_RESIDUAL_PORT.md) identifies that operand. The new question is what the receiving chart must know once it has a.

For every surviving holder B of v, compute its own subtree sum b at v. If b is below a, credit a−b to its coefficient at v. Pay the same amount from its own ancestor coefficients, taking what is available at the parent, then the grandparent, and continuing toward the root only while needed. The receiver can already hold descendants of v. Their coefficients stay unchanged. When b is at least a, leave B alone. This definition requires the address of the actual loss and delivery to incidence-matched holders. It introduces no choice between equally qualified holders.

## Why the source stays recoverable

Write G(u) for the true source sum in the subtree of u. The inductive invariant is that every chart holding u reports a subtree sum between zero and G(u), and at least one reports exactly G(u). Initially every holder is exact. Suppose the invariant holds before a loss. The receiver's new sum at v is max(a,b), at most G(v). For each successive ancestor u, its new sum is the larger of its old sum and the sum of its new immediate retained-child sums. This is precisely what the nearest-ancestor debit implements: exhaust the local coefficient before drawing mass from higher up. The new child sums lie in disjoint subtrees and total at most G(u), so the bound propagates. At the root the old sum is already the full total, so there is always enough to pay. All coefficients remain nonnegative. No surviving receiver subtree sum decreases.

The donor's ordinary projection preserves its sums at all retained sites. At v, if the donor was the only exact holder, the proposed write makes all remaining holders exact. If an exact holder already remains, its sum is preserved. A gain leaves every old sum alone. These statements prove the invariant for any sequence of permitted edits and any finite number of roles. Taking a maximum across holders recovers every true subtree sum. Subtracting the sums of the children gives every original coefficient. This is joint recoverability; a single receiving chart can still have partial or stale ancestor entries. Compatible gluing on every frame is a stronger requirement.

## Same stock cuts, different local grades

On the original 95/47 relay the 210 quarter-grid unit sources gave 2,730 checked transitions, including 1,680 cuts. The new rule made 420 nonzero receiving updates. In 213 source/frame comparisons the exact chart arrays differed from the [previous full-chain rule](P1_LAST_WITNESS_CUT.md); both recovered the same original source at every frame. The previous rule restores the donor's true chain sums. It can therefore require more information with the donor's retained chart withheld. At losses 10, 11 and 12, identical current receiver grades plus identical lost amounts allowed up to four different full-chain outputs on this grid. In this particular relay including the full receiver grade history separated them.

A different set of verified stock runs rules out relying on that history in general. Build a binary tree down a first-child spine; each internal vertex also has a side leaf. Give role 1 the full tree, role 0 just the root, all rank targets one, and keep the original role order. For the tested depths the worker expands the receiver down the tree before the first donor loss. That loss removes the deepest spine leaf. Across the compared runs the complete receiver grade history is identical, the support path is identical, and the actual lost amount is always 1/4. Distribute the remaining three quarter-units across the root and the spine ancestors. The full-chain rule writes each distinct preparation into the receiver. The new rule always leaves 3/4 at the root and 1/4 at the leaf. The retained donor grade supplies the other distinctions for joint reconstruction.

| Spine depth | First loss at edit | Distinct full-chain receiver outputs | Distinct scalar-rule receiver outputs |
|---:|---:|---:|---:|
| 1 | 3 | 1 | 1 |
| 2 | 5 | 4 | 1 |
| 4 | 9 | 20 | 1 |
| 8 | 17 | 120 | 1 |

There are d locations for the three indistinguishable remaining quarter-units, giving (d+2 choose 3) full-chain outputs at depth d. At depth eight a receiver required to reproduce that earlier write needs at least seven additional fixed-length binary bits on this family, even with its entire history and the scalar. The new rule passed every remaining stock edit on all these preparations. Keeping the earlier rule's extra per-chart information is a different objective.

## Why the scalar and its binding matter

On a five-site tree, prepare (1−a) at the parent and a at its leaf, with a taking all 65 multiples of 1/64 from zero to one. The receiver histories through the first pre-loss state are the same across all source values. Ordinary projection with no handoff produces exactly one joint post-cut state. With the proposed scalar update the 65 post-cut states are distinct and each recovers the source. An exact side record on this family needs at least 65 distinguishable values. A yes/no notice of the cut is insufficient.

The same test ran with two, three, four and five roles. At the first donor loss every surviving holder has identical current memberships and grades. If the receiver update must be equivariant under swapping these presently indistinguishable roles and must leave some holder with the exact positive subtree sum, all members of that class must receive the full sum. The stock palette order could break that symmetry; the claim uses the unordered current chart data. The tested update acts on all current co-holders without using a slot ordering. The original worker supplies the membership edit. A mechanism binding its scalar to that edit and making it available to each eligible holder is still missing.

Run `python p1_receiver_scalar_custody.py` from this directory. The harness pins the earlier full-chain code by Git blob and uses the archived P1 push, stock normalizer and membership verifier. The executable observes support paths and applies both grade laws externally. Independent scientific review requested.
