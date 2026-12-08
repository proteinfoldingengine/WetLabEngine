# Same current state and same palette; different archived leaf repair

This is a stronger separation than the [nested saturation result](V1653_NESTED_RANK_RESTORATION.md). In its five-role control, the outer rank could not uniquely select a leaf repair. The original program can select different repairs even when the **entire current incidence state and the externally supplied palette order are identical**. We locate the actual operand from the earlier event rather than infer a receiver record from the outputs.

At archive family E, target (2,3), k=5, starting preparation is stock identity compact versus identity inflated. Use the same original `normalize` and the same supplied palette (0,1,3,4,2) in both. This common order is an experimental presentation, not the archived campaign's default call. In both preparations the receiver leaf site 6 starts with role 3 only and is unchanged up to its first cross repair. The preceding cross replaces an incidence column at the four-child sibling Q. The two cases reach the same 5 raw role bitmasks before the first leaf write. No relabeling or logical equivalence is used.

| | Compact | Inflated |
|---|---|---|
| Full state before stock Q replacement | (15,19,35,65,1) | (15,19,1,65,35) |
| Stock Q replacement | 2→3 | 4→3 |
| Full state after Q and before any leaf write | (15,19,1,99,1) | (15,19,1,99,1) |
| First actual leaf gain | 2 | 4 |
| Full canonical final state | (15,19,1,35,65) | (15,19,1,35,65) |

All masks and steps are checked in the [stock replay](v1653_nested_repair_erasure.py). Exact outer rank is one at the common pre-leaf state. Q's rank is three. Its root holds {0,1,3}; the possible nonempty exact leaf completions with Q fixed are {2}, {4}, {2,4}. Thus neither the complete current incidence table nor its derived geometry identifies which role was lost. Equal final states are not evidence that the first writes were equal.

## Earliest surviving choice

The stock `cross(i,j)` binds both previous role identities `x,y=flat[i],flat[j]` before its first call `replace(i,y)`. After that call, the old x column in Q has been erased. The second call `replace(j,x)` still has the old x in this stack frame. It uses x as the new label in the leaf, copies the leaf's *own* old support, and then drops the old leaf role. The earlier role choice is therefore retained and used by the caller even though the current state has forgotten it. With access to just the pre-Q and post-Q root rows, the lost role is the sole element of their set difference; with neither pre-Q row nor caller arguments in the common post-Q holdings, a deterministic repair depending on those holdings, tree, q and palette order alone cannot reproduce both continuations. One bit of prior distinction suffices in this matched pair; it is not a derived physical record. Starting a fresh stock normalize from the common state rejects with `recursive call requires exact parent`, rather than activating this repair. This restricts the conclusion to the stock operation, not all possible ways of constructing a receiver.

Out of 792 stock five-role crosses from 720 calls across the six preparations and all palette permutations, there are 150 distinct pre-leaf raw states, all with both possible stock gain labels somewhere across presentations. Fixing the whole palette order in the key gives 428 distinct (order,state) keys; 87 have more than one actual next leaf gain. These are key counts, not counts of paths or independent physical trials. The unwrapped stock calls and wrapped read-only logging agree on each full state path, and the original verifier checks all endpoints.

Derived: non-identifiability of the original repair even given exact current joint state and fixed presentation, plus the precise caller-held operand that breaks it. Supplied: initial preparations, original control flow and common palette. Not derived: multiple competing native physical channels, receiver-owned original record, a native trigger, or pre-time dynamics.
