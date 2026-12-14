# Existing mixer reads the terminal distinction before the next resolved gate

The carrier-only repeat in receiver_gate_reuse is blind to the omitted terminal split. The two-system repeat in repeated_quiet_receiver/two_rounds.py actually applies native_closure_entry/calibration.py's calibrated coupling U to the retained loss pointer and old carrier before reading the old carrier again. We trace that code with its own four original input conditions, preserving both systems and their correlations. No new pointer state or sector selector is inserted. Here P1 is the second qutrit receiver projector, distinct from the Path-A retained-source law.

## Gate identity

Write P=P0, Q=I−P and H=P2 P1 P. The final two legs are QH and PH. The archived mixer is controlled in the three loss-pointer sectors. Its first two rotations carry n1 and n2, respectively, onto n0. Its third block is identity. The calibration correction fixes n0 in every sector. Consequently the actual next gate has the effect

U†(I⊗P0)U = |0><0|⊗P1 + |1><1|⊗P2 + |2><2|⊗P0.

Thus the same terminal carrier is interrogated in a sector-dependent basis before the resolved read destroys its phase. This is an exact identity of effects, not an equality of post-measurement maps. The control is the earlier three-dimensional loss pointer, distinct from the five stopped labels. The terminal occurrence supplies neither this pointer nor the decision to call U.

## Counterfactual on reached states

For each original input, first apply the actual U. Keep stopped branches 0 and 1 identical and terminate the first hit at 2. Compare leaving the terminal H branch coherent against the original pooled paths QH and PH. For each subsequent use, run the unmodified rounds(...,"repeat") and restore each surviving state's original mass. The original pooled counts reproduce the complete native run from its first input. The omitted split is a diagnostic modification to round one only.

On quiet_perp the terminal weight is 5/344, and the change in next passage lies in pointer sector 0. The conditional gate passage is 1 with coherence and 1/2 with pooling, a difference of 5/688 per original input. On opening_focus sector 0 also carries the difference, but the sign reverses: the coherent-minus-pooled passage difference is −1/330. On quiet_x terminal weight vanishes to numerical precision. On quiet_in_plane the change lies in sector 1, reading P2, with passage difference +0.0047892720 per input.

## Does the designated hit change?

The next K2 effect transported through U commutes with I⊗P0 (operator residual within 1e-10). Therefore coherent versus pooled terminal branches give identical K2 weights on that next call for any input. A later call can distinguish them. For quiet_in_plane the round-three first-hit probabilities are 0.04211847493916 (coherent) and 0.04102809706258 (pooled). Both include all surviving histories. This delayed K2 difference is mediated by the P2 sector. In the two sector-0 examples above the subsequent K2 differences were zero within numerical tolerance through six subsequent calls; we make no general indefinite claim from this finite control.

## Source and boundary

The source's rounds(...,"repeat") loops over a supplied depth and calls U unconditionally for every surviving history. Its "feedback" mode separately routes recorded classes via caller code and is not used here. In the actual pooled model the final split has a later measurable consequence relative to omission on one reached input. Nothing in this path derives the launch of U, changes the literal receiver ordering, or identifies receiver P1 with the retained P1 source. The contemporaneous coherent-record/Fourier diagnostic in shared thread entry 7683651104 requires access to a new five-label record. The present calculation requires only the already-retained loss-pointer/carrier pair in the scheduled repeat.

Run `OPENBLAS_NUM_THREADS=1 python check.py` in this directory, keeping the sibling sources on this commit. The replay evaluates matrix identities, exact rational controls and the original rounds function. Author replay, pending independent review.
