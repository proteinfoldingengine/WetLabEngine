# A receiver returns to its initial group and sends an original member elsewhere

In two complete archived M5 balance_route calls the named receiver B receives physical label 0, returns it to A, then immediately sends its own original minimum label 8 onward. B's membership is exactly its starting set 8–13. All 20 pure B triples also return in their original ordered slots, identical across arms. The next lookup uses the same ten slots 56–65. Its destination changes.

| Exterior affiliation of label 18 | Widths A through E after B returns 0 | Eligible next transfers | Selected transfer |
|---|---|---|---|
| D | 5,6,5,5,4 | B→E | B→E with 8 |
| C | 5,6,6,4,4 | B→D, B→E, C→D, C→E | B→D with 8 |

The two input partitions differ only in label 18's affiliation. Numeric label order and group order A,B,C,D,E are fixed. Each input uses its complete triple core in the archived ordering with full-palette padding to 88 rows. Thus the differing exterior affiliation also changes input triples and padding. Both calls produce the identical sequence A→B with 0, A→C with 1, A→D with 2, A→E with 3, B→A with 0. Primitive durations differ. B returns at edit 826 or 808. The claim of local equality covers B's members and its pure triples in storage. Full-palette rows include B labels too. The program selects using all groups' widths and resolves ties by presentation. The destination switch reads the present exterior configuration. This comparison does not establish a local history bit.

## Why a whole group return cannot occur during M5 balancing

At completed relocation boundaries define Q as the sum of squared group sizes. Moving one member from width a to width b changes Q by −2(a−b−1). Every eligible noncyclic move reduces Q by at least two. No subsequent completed relocation can restore a previous partition. This includes comparisons modulo group or label permutations.

For three cyclic groups a normally eligible move has the same strict decrease. If no forward edge has a drop of two but the range is at least two, the widths in forward order from the maximum must be m,m−1,m−2. The fallback moves from the maximum to its successor, preserving Q and changing widths to m−1,m,m−2. The next move has a drop of two. In the neutral step, the directed cross-triple count changes by −1: each group of width x with successor y contributes choose(x,2)y, and substitution of the two ordered width triples gives the difference. The within-group count is unchanged under their size permutation. Thus the ordered pair (Q, core size) strictly decreases even in this case. It excludes a return of the named partition, also up to cyclic rotation and label renaming. A reflection can change the directed core. This argument applies to completed relocations before terminal canonicalization. It does not exclude primitive row coincidences, returns at a single receiver, or retention by a different archived worker.

Run python m5_receiver_return_destination.py from the repository root to reproduce m5_receiver_return_destination.json. Initial groups, invocation, group and label order and row construction are supplied. The replay uses both full stock calls, with the compiled research comparison outside the worker.
