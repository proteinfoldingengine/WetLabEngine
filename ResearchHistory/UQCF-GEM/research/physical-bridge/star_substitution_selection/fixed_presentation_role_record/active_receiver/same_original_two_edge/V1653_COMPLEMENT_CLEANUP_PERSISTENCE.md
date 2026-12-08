# The extra cleanup write survives every order as an event, but not as an interior receiver action

This is a continuation of the independently reviewed [rank-three root write](V1653_COMPLEMENT_CLEANUP_SOURCE_REVIEW.md), using the same two prepared inputs and unchanged original planner. [Shared-thread challenge](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7467081453) · [Replay](v1653_complement_cleanup_persistence.py).

## An exact one-write law, and its limit

In the arm where the source holds role x, let M be the set of roots missing x immediately before complement cleanup. Let s be the source, and let m be the first root in the nonempty M under the given child order. In the arm where the source lacks x, the missing set is M∪{s}. The stock cleanup adds x at each missing root except the first. Hence, for **every** common child and palette order, the source-absent arm has exactly one extra role-x write:
- At s itself if m precedes s. At cleanup return the entire membership tables agree. Every complement bin is then the same, including the role-x owner; the remaining stock algorithm uses these current bins and its fixed target and priorities, so the remaining structural suffix is identical.
- At m if s precedes m. At cleanup return role x is absent at s in one arm and at m in the other; all other memberships agree. The location of the extra write is order-dependent.

This law removes order from the **existence and count** of the extra local edit, not from its destination. An outside comparison of the histories can count it. The original program does not supply a count or provenance-bearing record to the receiver; the remaining code does not consult the already returned prefix as input.

## Is anything used after the write?

All 576 pairs (24 child presentations by 24 palettes; 1,152 independently verified stock paths) have the one-extra-write law. In 432 pairs the full boundary and the remaining structural path are identical. The other 144 have the predicted relocated role-x absence; 48 of those show a later contrast in the designated receiver's root membership history. In **all 576** pairs, the complete sequence of proper receiver-leaf memberships, after removing repeated unchanged local frames, is identical even over the whole run. The unchanged clearance call signatures (site, donor, destination, copied leaves) also agree. This does not say timing relative to unrelated exterior work is identical, or that every other branch is blind.

## Same memberships do not imply same P1 custody

As a separate overlay, start with the same one-unit source at s in the two arms, use the unchanged exact P1 push on losses, and add a blank coordinate on gains. At initialization the source-absent arm places that unit at the outer root for role x, whereas the source-present arm places it at s. Since s is a direct leaf, later one-way ancestral transport can only leave the unit at s or move it to the outer root; an empty receiver gain cannot move that unit to a sibling branch. In 144 pairs the source-present unit remains at s at the end even though the membership tables are identical; in the other 432 it ends at the outer root in both arms. In this fixture retention is equivalent to the final target placing role x at s; this is an exact enumerated observation, not a general claim that endpoint membership guarantees custody. No source unit enters the designated receiver in any run. The overlay is not read by the stock structural code.

**Scope:** We have an order-robust event count, a conditional receiver location, and an exact negative downstream control on the same construction. This does not derive an order-free destination, a native memory of the event, a transfer of the source grade, or any physical claim.
