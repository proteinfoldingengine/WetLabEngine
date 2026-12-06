# M7: a source-row change selects a real receiver write, without a list of edits

## Stock replay at fixed receiver

Run unmodified v16.54 `splitting` in `split_path` mode with **empty** choice data, palette 0…5, width floors (2,2,1,1), parent cover target 4. Do not use `split_local`, which explicitly takes an edit. Use this indexed arrangement:

| Row | Arm A | Arm B |
|---|---|---|
| Receiver R | {0,1} | {0,1} |
| Source row S | {0,2} | {2,3} |
| Exterior E | {3} | {3} |
| Exterior F | {4} | {4} |

Both starts have the same active set {0,1,2,3,4}, one repeated label, a unique spare 5, cover 3, and identical fixed receiver. Changing the source membership 0→3 moves the only overlap from R–S to S–E. In A, the stock first split writes 5 into R and removes 0 from R; S keeps 0. In B, the first split writes 5 into S and removes 3 from S; R stays {0,1}. Both sequences are the first two primitive edits of the **returned complete stock path**, not just an auxiliary split record: no clipping was needed, and parent covers are 3,3,4 in both. Both complete runs pass the unchanged original verifier. These fixtures were prepared, not claimed to come from the original canonical group generator.

The rule reads the occupied membership counts and selects a repeated role, chooses the first row holding it, and reads the unused palette for a replacement. An external caller did not choose either of these two split commands or supply an M6 path/target. The full M7 return endpoint follows the original mandated palette reflection; no endpoint was varied to choose the split independently of the input. The source row is still supplied as a preparation, and the operation family and invocation, slot order, palette, and guards remain given. A spare is a fresh label, **not an original information unit delivered from S**.

## Controls and sharp limit

- All 24 row orders for each input pass the full verifier. A rewrites R exactly when R precedes S (12 of 24), B never rewrites R in its first split. Swapping R and S erases the observed write/no-write contrast for R while leaving a split in both. This establishes real use of membership data without deriving a preferred receiving slot.
- All 720 simultaneous label permutations of each input at fixed row order also pass. After relabeling choices follow the unique duplicate and spare, so numeric label ranking is not needed in **this** witness. This is a claim about the first split only, not the reflected end-to-end path's label equivariance.
- General left-split prefix theorem: as long as declared widths equal initial row sizes and k is at least their sum, the whole split prefix can already be calculated from the initial table. For each initial repeated label in ascending order, split its original holding rows in index order except the last. Use initially unused labels in ascending order, once per split. Proof: each split leaves at least one old occurrence, so no old label disappears globally and no old label's holding set increases. The new spare occurs in precisely one row, never becomes a competing duplicate and is never reused as a spare. The total number of splits is the sum of occurrence counts minus the size of the global union. The replay checks this formula on 216 separate small input tables under the original split-route routine, not a claim that all such preliminary prefixes survive clipping.
 
This establishes a **membership-driven event producer at program level**, unlike the M9 lifting rule that only processes an already specified path. In this fixed-receiver case a remote row changes where an actual first write occurs. It is not a native source-provenance result or feedback that discovers a new priority after execution: the given presentation still chooses between co-holders, and the left split prefix is already computable at the start.
