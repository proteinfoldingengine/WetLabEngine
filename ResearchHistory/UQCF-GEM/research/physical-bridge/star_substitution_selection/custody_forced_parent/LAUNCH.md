# Which operation launched the loss in case 4599?

The v16.52 worker executed step 14 while sorting a child's role assignment into palette order. Its local role list was [0,2,3,1] and the target order was [0,1,2,3]. Slot 1 needed role 1, found in slot 3. Those slots belonged to different children (local sites 1 and 5), so line 143 called cross, then replace, then replace_role. The first replacement installed role 1 and removed role 2 in reverse order of the occupied sites. The deletion at global site 2 moved the two originals previously identified by the [custody audit](campaign.json). It also restored positive compatibility. The decision to swap read the palette, ordered roles and child owners. It did not consult the transported sources.

## Scoped impossibility result

Fix the tree, membership masks, prescribed ranks and palette order at entry to this unmodified normalizer, with ordinary integer/list inputs and passive tracing. Its entire sequence of membership edits, up to termination or construction failure, is independent of any auxiliary assignment of original units to occupied sites. The function initializes its state from those arguments. Every branch, child input, bit write, role replacement and loop order thereafter is determined by those values and earlier computations. Induction over execution steps gives identical successive instructions and membership masks for two runs that differ only in custody. An interior comparison additionally needs identical execution continuations; equal tables alone at two different program points do not suffice.

The two prepared histories in the [fixed-tree experiment](RESULT.md) require opposite edits for immediate repair. No function of the normalizer's entry arguments can implement that prescription on both under fixed presentation. For these two histories, any deterministic mechanism that does implement it needs at least two distinguishable input states at its decision point. This is a one-bit lower bound on discrimination, not a proposed physical source or trigger. Even a reader that distinguishes the histories needs an independently justified reason to act immediately.

## Verification

The [passive trace](launch_trace.py) observes primitive calls, resolves recursive site and label coordinates, and checks every observed loss against the archived physical masks. It verifies that every pre-read loss is accounted for and that both complete replay paths equal their certificates. Case 4599 has 12 such losses through frame 23. Negative control 4521 has 22 through frame 31 and reaches the read with the previously reported unresolved pair. The result concerns this deterministic worker. The broader search for a native grade-sensitive producer remains open.

Run `python -B path/to/launch_trace.py "$PWD"` from the repository root and compare stdout with [the receipt](launch_trace.json).
