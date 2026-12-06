# M7: a global guard forces a new connection if both old overlaps are removed

## Exact stock counterfactual and realized connectivity

Take four width-two rows R,S,U,V under a cover cap of 3 and palette {0,…,7}; call the original M7 `split_path` with empty choice data. The initial tables are

| Slot | Arm A | Arm B |
|---|---|---|
| R | {2,3} | {2,3} |
| S | {2,4} | {2,4} |
| U | {0,6} | {0,6} |
| V | {0,5} | {5,6} |

There is one changed affiliation, 0→6, in V, initially disconnected from R's entire overlap component. Both starts have exactly the same weighted overlap matrix (entries are intersection cardinalities including row widths), active label set, cover number two, and same complete receiver component {R,S}, including all its labels. The two initial links are R–S and U–V, each with one shared label. In A the first actual split is at U, replacing 0 by 1; in B it is at R, replacing 2 by 1. Both first edits appear in the final returned stock path before clipping makes any change to that prefix. Thus R's entire overlap component and the global unlabeled overlap graph do not determine whether stock writes R first. The routine can see the remote labeled incidences and its numeric priority chooses between the duplicates. This is global arbitration, not a signal propagated between disconnected components.

The raw left-split phase removes both original links and reaches cover 4, which violates the cap. The actual inherited clipping does something stronger than avoid that illegal state: it reaches a state where both original links are absent but a new cross-component link has formed. In A the first such state is at frame 9, with new link S–U through label 0. In B it is at frame 5, with new link **R–U** through the same label. At each such frame **exactly one** overlap remains. Removing just its new row membership, without changing anything else, makes the cover 4 and violates the cap. The two complete original verifier traces pass, including their exact clipping; we add no link, observer, cap, postprocessing mutation or read rule. These are prepared, verifier-admitted fixtures, not claimed to be original generator inputs. The deletion is an analytical negative control, not a stock operation.

Adding zero through four fixed isolated singleton spectators with new labels and adding their count to the cap reproduces the same first split and new-link destination; all ten original full verifiers pass. Spectators remain isolated at the claimed bridge frame; they need not remain isolated throughout each complete path.

## What is forced, and what is still chosen

For r nonempty rows and realized membership incidence excess E = total occurrences minus distinct labels, every transversal cover `C` satisfies `r ≤ Σ(x in C) occurrences(x) ≤ |C|+E`. Consequently if the cover cap is q then **E ≥ r−q**. In this first-transition example q=r−1. Once both original pair overlaps are removed and spectator rows are still internally distinct singleton parts, at least one cross-block overlap is mathematically necessary; four independent rows plus the spectators would exceed the cap. This does **not** force a process to remove both original links, does not uniquely select the new link, and does not rule out another admissible route keeping one original link. Conditional on their observed removal, it is the cross-block connection, not its endpoints, that is necessary. The exact algorithm chooses different concrete endpoints depending on the remote label affiliation and supplied numeric/row presentation.

This is an executable geometry change at the level of a finite overlap graph. A preexisting global label becomes shared; its old row retains it. It is not evidence of native source-unit transport, local feedback, a physical field or choice of the cover cap. It isolates how a global consistency condition and labeled information can force reorganization of a particular witnessed topology inside the given model.
