# Same archived V1712 receiver and source, opposite predecessor orientations

**Author-side exact control; separate from the review of the original loss theorem.** The [source-contrast construction](V1712_SOURCE_CONTRAST.md) keeps the receiver reference `a=(1,1,-1/2)` and varies a right patch from zero to `b=(0,-1,1)`. Keep both inputs and the pairings fixed now; reverse only the cyclic predecessor relation. Implemented by expressing inputs in the transposed coordinate order, running the hash-locked stock `rg_step/native_T` unchanged, and returning outputs to the physical coordinate order. The transposition swaps the first two, equal receiver entries, and conjugates the three-cycle to its inverse.

| Orientation | First right contrast divided by g² | Top contrast divided by g⁴ |
|---|---|---|
| Archived | (1,1,-1/2) | (0,0,0) |
| Reversed | (-1,1/2,-1) | (3/2,-3/4,3/2) |

An equivariant orientation selector depending on the receiver alone would have to return an orientation fixed by that transposition, which exchanges the two possible three-cycles. Thus receiver data alone do not select either one. The paired source itself need not have this symmetry; the counterexample does not rule out selection from a properly justified joint input. In the known archive the predecessor is a literal cyclic array operation and binary pairing follows array offsets, not an earned interaction geometry. The second-level erasure is conditional on that supplied structure. No clock, source custody, nor physical arrow is derived. Companion replay: `python -B v1712_orientation_control.py '<archive directory>'`. [Exact premise sent to Grok](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7446265428).
