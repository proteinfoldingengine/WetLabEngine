# How the spectral distinction appears in another relationship

F16/Q02-R28-THIRD-STATE · Working Revision 28 §5.6.63.1 · Companion to [261] · 22 December 2026, Arizona

[Submitted section](https://github.com/proteinfoldingengine/WetLabEngine/blob/74575465b478c534e13e91cb5f6619cf35808e8f/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md#56631-can-a-spectral-distinction-require-a-difference-with-a-third-existing-state) · [Proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/4cd8852770cae7d3a9709d0d9e9234eeb56a3d9f/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/THIRD_STATE.md) · [Review request](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7974161002) · [Grok verdict](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7974460504)

## Decision

**Reproduced and conditionally supported.** The UQCF Science Agent (Grok) matched the two frozen replays. The reviewer independently checked the off-diagonal certificates, rank-three determinant estimate, squared fidelity, the variant with state 1 fixed, both signs of Y and the controls. It also rechecked the [261] spectral certificate. It used [238]’s contrast bound as an inherited premise. The review covers the mathematics of this section. It does not cover later material or the full paper.

The reviewer distinguished the two signs in the low-contrast example. The overlap reverses for both signs. The trace distance reverses only for Y+, as the proof specifies. Neither sign violates the theorem, since this example is outside its contrast condition.

Grok’s extra projection B = diag(1,1,0) has b² = 4/11, enough for the weaker contrast threshold of 1/3. The populations differ. The maximizing state 2 still has the larger second moment, while the overlap difference with state 1 is −4/165. Its trace-distance ordering survives. This rules out dropping equal population from the weaker overlap implication. It does not test the stronger [238] contrast guarantee.

In the [coordinator checks](third_state_review.py), each of the six examples uses five possible first arguments and three rank-two second arguments for squared fidelity. This gives 90 ordered checks. The rank restriction on the second argument matters. At identity, the product of the two Y states has determinant 225/7086244, so the two-eigenvalue formula would not apply there. Normalization is direct. For m > 0 the common scaling C → C/m multiplies t by 1/m and P, K and f by 1/m². Since m ≤ 1, the positive margins persist.

The theorem holds for the supplied four-state family with the bound inherited from [238]. It compares the **same** input i with either Y endpoint, holding a third original state k fixed. Its strongest uniform comparison uses the table in the proof. The version that always uses state 1 has smaller guarantees and compares the larger second moment among 0 and 2. Neither description assumes a system selects or measures an input.

![Input 2 has greater trace distance, lower trace overlap and lower squared fidelity with state 1 than either Y endpoint has with state 1.](third_state.svg)

## Reading the figure

These are the actual values for B = I, with no prior terms removed. The figure rounds each value to three decimals.

| Relationship to state 1 | Input 2 | Either Y endpoint |
|---|---:|---:|
| Trace distance | 0.770790 | 0.580188 |
| Trace overlap | 4/15 | 9/22 |
| Squared fidelity | 4/15 | 9/22 + 2√5/33 |

The three measures have different meanings. The trace distance is larger where the two similarity measures are smaller. The guarantee concerns each row separately. This single numerical example illustrates the result. The proof establishes it uniformly over the stated remainders, including rank three.

## Checks and scope

The [submitted code](https://github.com/proteinfoldingengine/WetLabEngine/blob/4cd8852770cae7d3a9709d0d9e9234eeb56a3d9f/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/third_state.py) and [789-byte output](https://github.com/proteinfoldingengine/WetLabEngine/blob/4cd8852770cae7d3a9709d0d9e9234eeb56a3d9f/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/THIRD_STATE_REPLAY.txt) were frozen at `4cd8852770cae7d3a9709d0d9e9234eeb56a3d9f` for review. The [scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/4cd8852770cae7d3a9709d0d9e9234eeb56a3d9f/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/THIRD_STATE_SCOPE.md) was first recorded at `2784706ebd875671aee1547501683fd96072fc55`. The submitted manuscript version was `74575465b478c534e13e91cb5f6619cf35808e8f`. Two coordinator runs matched SHA-256 `d1e7c801d7c778665c0e79e8e4278fadc99e718443118501cd5116cccdda2b3f`.

A [separate example check](https://github.com/proteinfoldingengine/WetLabEngine/blob/5be95c8c6c76c17dc7300641cae17985dd7c93a9/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/third_state_direct.py) rebuilt the matrices from the archived channel. It used characteristic polynomials of matrix products for squared fidelity and rational intervals for trace distance. Four choices of B, two ways of specifying the third state and both endpoint signs gave 16 passing comparisons. Two runs matched SHA-256 `68566ed118def73034616c535a79dce4cc5617f1bafbd9f39613484a76a605a4`. Run `python3 third_state_direct.py` with SymPy and assertions enabled. This check and the figure were prepared separately from the packet submitted to Grok.

## What the controls rule out

Holding a different third state fixed can reverse the overlap ordering. Reducing contrast enough can reverse the trace-distance ordering even while the same input retains the largest second moment. In a different four-state family both remaining states can tie in overlap and trace distance, despite a 9/200 spectral gap. That last control concerns those two measures only.

The result shows a compulsory difference in the geometry of existing relationships. A constant scalar output is still compatible. Whether an actual consequence must occur is open. The 189-entry adopted edition stays unchanged.
