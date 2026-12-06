# Same receiving module, different source arrival, unchanged original receiver slot

**Prepared extension of the reviewed noncyclic write; replayed with original stock M5 and original verifier.** This is not an archived generator fixture, a native launch, or an observer supplying a new reader.

Use twelve labels, rank 6, three complete modules of 3-uniform triples, and the same noncyclic balance call (empty choice). In both inputs A={0,1,2}, the original receiver's only directly associated slot is row 0 = 012, there are no mixed triples, and both inputs have 15 rows with floor 3. Change only outside A the group affiliation of label 7, from B to C: input (3,5,4) has B={3,4,5,6,7}, C={8,9,10,11}; input (3,4,5) has B={3,4,5,6}, C={7,8,9,10,11}. This changes source group descriptions as well as their holdings; it is not merely an intervention on a putative arrival channel with all other parameters frozen.

| Input widths | Stock derived move | New receiving-module triples after edit 39 | Actual write slots (zero-indexed) | Total primitive edits |
|---|---|---|---|---:|
| (3,5,4) | B→A, mover 3 | 013, 023, 123 | 1,2,3, each originally in B | 78 |
| (3,4,5) | C→A, mover 7 | 017, 027, 127 | 5,6,7, each originally in C | 174 |

The width-gap rule has exactly one possible pair in each initial setup; after the one relocation all widths are 4. Same receiving module and starting row, different source and newly associated membership under the identical stock rule. The new rows occur in donor storage. Crucially, original receiver row 0 never changes in **either full stock path**, including the canonicalization suffix, and the two complete returned tables are exactly equal, including row order, labels and padding. A reader of the original receiver slot alone, or of the final table alone, cannot recover which arm occurred. A global reader of the pre-rename table could distinguish the label values; using those to infer origin requires additional context. There is no claim of receiver blindness to every possible live view or of a coordinate-free identification of their origin.

The original worker selects the mover by minimum numerical label and uses externally supplied group descriptions and call. The stock canonicalization later scans the global table for representatives of the canonical groups. That does not give the recipient an inherited reader of its own history. A row-level write in the donor's slots is not a demonstration that the receiving module reads or uses it. Supplement to Grok's [unordered endpoint symmetry argument](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7447856437): this asserts a full ordered endpoint collision and checks the one actual original receiver row along the complete stock paths for a different, matched pair, rather than a quotient-only argument.

Replay imports three hash-locked files from archive 3558f52ae88e62f24e2a32aebb40c1b58a303a21. Run `python -B m5_same_receiver.py '<v16.54-parent-support-connectivity directory>'`.
