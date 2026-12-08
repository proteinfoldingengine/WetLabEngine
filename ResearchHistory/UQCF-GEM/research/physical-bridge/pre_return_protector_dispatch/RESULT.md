# An archived loss worker can reach the receiver during the pre-return window

At the #249 source-detour frame the archived unique-loss worker stops with two candidate losses. The matched site-8 frame has four, so it stops there too. The bounded worker's unique-tree precondition also fails: the inputs have 7,313 and 2,648 bounded completions. The positive execution is downstream of this initial choice.

## Reproduction of a complete two-loss execution

From the source-detour frame, let site 6 drop x and site 10 gain b. These are legal full-signed edits. Invoking the original unique-loss loop on the resulting holdings makes it select site 2 (the protector) to lose x, then site 1 (the receiver) to lose x. It stops when no losses remain. At both steps the original loop computes the whole menu, filters to losses and requires exactly one. It is given current holdings; it receives no target site or specified next edit. The source still holds only z. There are six full-signed options before the first loss, five before the second, and three gains after the two losses. The direction restriction is part of this archived worker. The worker did not choose the two preparatory edits or launch itself from the initial frame. The run uses the original non-diagnostic while loop with supplied rows, not the outer fixture sweep.

An exhaustive breadth-first search reached 256 pre-protector-loss states inside the registered window (source retains z, lacks x, and cannot drop z). At 28 states the protector loss is the only legal loss. At none is it the only signed move. The worker selects the protector in all 28; in six it also releases the receiver in the same invocation, and in 22 it stops without that receiver loss. Two preparatory edits are shortest for reaching one of the six. One edit suffices for a protector-only witness. Counts describe reachable states, not the likelihood of trajectories.

The system can instead restore source x in one edit, return to its initial window state by a two-edit cycle, or reach a quiet state in five edits with the protector and receiver retaining x. The search counted 457 ordinary closure edges and 30 boundary edges, counted as edges rather than distinct exits. Beyond the first full nonroot row the signed archive supplies no continuation.

## Two-site control

| Source has x | Site 8 has x | Can both preparation edits occur? | Subsequent unique-loss loop |
|---|---|---|---|
| No | No | Yes | Stops without acting |
| No | Yes | Yes | Protector loses x; receiver loses x |
| Yes | No | No: first edit blocked | Preparation not reached by these edits |
| Yes | Yes | No: first edit blocked | Preparation not reached by these edits |

When the source has x it is the sole lower row blocking site 6's loss of x in both controls. Removing source x permits that loss. Holding site 8 fixed across the source toggle leaves the indexed receiver guard unchanged. Holding the source free of x and toggling site 8 changes whether a unique loss exists after these preparation edits. Two conditions thus play different roles in this construction. The mixed inputs in the table are diagnostic configurations. No inference about every possible preparation follows.

## Sensitivity to allowing gains

A separately registered mathematical comparison allows any loss when several are legal and always progresses until losses run out. The strictly decreasing membership count guarantees termination. All eight loss-only paths from the source-detour frame reach one endpoint, with protector loss by step two and receiver loss by step four. In the paired control, 1,148 of 1,295 maximal loss-only paths release the receiver and 147 retain x. The actual worker stops immediately at both starting menus because multiple losses exist. The all-orders result does not give it a tie-breaking operation. Under the full signed law an in-window quiet-retention path already supplies an avoiding execution.

## Reproduce

Run `python -B check_window.py ../matched_protector_gain_loss /path/to/pinned/holdings_only_causal_pair` and compare standard output with result.json. The program pins both historical modules and the #242 signed checker by SHA-256, compares their legal menus, and replays the archived advance on witness paths. The input and role indices match #249. Bit masks are a=1, x=2, b=4, z=8 and w=16. Source, protector and receiver indices are used for scoring. No new rule is added to the archived worker.
