# v16.53: a remote input bit controls an actual receiver operation at recursive re-entry

## Fixed-receiver construction

Use untouched v16.53 `normalize`, tree (leaf,binary,binary,leaf), target profile (3,2,2), and palette 0<1<2<3. The source is the second root subtree (node 2 and descendants 3,4), the receiver is the third (node 5 and descendants 6,7). In complement coordinates let the four starts be ({0,2,3}, Z, {1,2}, {0,1,3}), with Z any two-element subset. Initial descendants are compact in the original palette order within their root. In all six starts the receiver's entire prior is parent {0,3} with leaves {0},{3}; the first original receiver recursive call is identical and takes no primitive action.

The paired arms Z={1,2} and Z={0,2} have full labelled masks [109,3,257,181] and [97,15,257,181]. They differ only in the source subtree: role 0 versus 1 in the source's positive holdings, while the other role and every site outside that subtree are unchanged. The bit used below is **presence of 1 in the source complement** (equivalently absence of positive role 1 from the source parent).

## From the bit to live receiver holdings

The canonically generated complement targets are ({1,2,3},{2,3},{0,3},{0,1,2}). First-owner goals are bin 2 for 0 and bin 0 for 1,2,3. Initially bin 0 owns 0,2,3; 1's owner is the source bin 1 if 1 is in Z, otherwise the receiving bin 2.

- The stock duplicate loop always removes omission 2 from receiver bin 2 (positive parent gain of 2). It removes omission 1 from that bin then, giving early gain of 1, precisely when the earlier source bin 1 owns it.
- Next main transfer 0 adds omission 0 to receiver bin 2, corresponding to the same positive cut of 0 at the receiver. Original primary leaf 6 holds 0. Its available spares are {1,2} if 1 has arrived, otherwise {2}; the inherited least-spare rule makes the local clear write 0→1 or 0→2.
- Then main transfer 1 sends the omission to bin 0. If it was still owned by the receiving bin, that deletion yields the late gain of positive 1 at the receiver. Other labels are already at their goal owners. Final restoration of omission 3 at receiver bin 2 cuts positive role 3 at the second leaf. The only spare in the receiver parent is the remaining one of {1,2}, so the ordered leaves become (1,2) or (2,1). Both receiver parent supports are now {1,2}.

This is a difference derived from a **remote preparation**, unlike the previous double-clearance witness whose local sequence was preparation-blind throughout its family. The parent path is still computed before the leaf lift and the leaf does not control that schedule. An omission transfer is not a copy-before-loss argument about positive physical source records.

## Actual later read with a perfectly matched outside state

At the receiver's second original recursive call, all other holdings, the receiver's parent support, the local label list [1,2] and the target are identical. The two full indexed states are [15,117,161,257] and [15,181,97,257]. They differ only at receiver leaves 6 and 7. The original caller constructs the recursive input from these live leaves and passes [3,5] or [5,3] in the local two-role coordinates. In the first case it performs **zero** local primitive edits. In the second it returns [5,3]→[7,3]→[7,1]→[7,5]→[3,5]. The stock wrapper maps and executes all four primitive edits on those leaves. Thus a remote bit predicts whether a **subsequent native component of the program** performs a genuine permutation repair, not just whether one repeat write is skipped. Four edits are necessary for that indexed assignment change (Hamming distance four), and the stock endpoint is identical.

All six source preparations are admitted and checked, with exact stock verifier and traced/untraced equality. The three containing 1 give zero receiver re-entry writes, the three omitting it give four, as the analytic owner calculation predicts. Raw traces and mapping into the global returned path are checked at the actual original recursive call. Falsifier: an admissible preparation in this family where bit 1 does not predict the recursive input and replay, or a difference in any external holding at that original receiver boundary.

## Symmetry and limits

Swapping sibling nodes 6↔7 maps the **entire** one pre-call state to the other, fixing the rest of the tree and all label identities. Thus if the two siblings have no independently justified identity/order, these two states are the same on the anonymous quotient. The nonzero repair exists because the inherited code distinguishes indexed siblings and fixes a canonical ordering. This is a real source-dependent receiver effect at indexed program level, including a causal local read with the entire outside matched, not evidence of an invariant shape change or an enduring state. Supplied: source alternatives, tree, profile, numeric label and sibling order. No native physical source, autonomous ancestor scheduler, physical clock, or quantum coherence is derived.
