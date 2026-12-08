# What the running parent reads before the two copies

All three advance predictions in CONTRACT.md held on the fixed #259 tree. Two one-bit changes at leaf 9 gave different outcomes although both copies were legal throughout. The inherited function require_exact_parent measures the cover of the current children and compares it with a target supplied to the normalizer. Here “cover” is the minimum number of labels whose combined presence reaches every child of the root. Five arms completed the whole normalizer. The sixth rejected its input before its first write.

| Leaf 9 mask | Singly represented maximal sites | Measured root cover | Supplied root target | First two writes or termination |
| --- | --- | ---: | ---: | --- |
| 23 | 7 | 1 | 1 (frozen and live) | 6 gains a, 10 gains b |
| 21 | 7, 8 | 1 | 1 (frozen and live) | 6 gains a, 10 gains b |
| 22 | 7, 8 | 2 | 1 (frozen) | Exact-parent error before any write |
| 22 | 7, 8 | 2 | 2 (live) | 6 gains a, 10 gains b |

In masks 23 and 21, bit 1 reaches all four root children. Removing it from leaf 9 (23 to 22) leaves no common label. Bits 1 and 2 together cover the four children. The rest of the coordinate vector is identical. Mask 21 removes bit 2 instead and abolishes the unique maximal-site classification without changing the measured cover. Restoring either bit to its respective altered preparation gives the shared baseline. The program never receives this classification. On this tree it executes the same copy prefix with two singly represented maximal sites as with one.

On identical mask-22 memberships, changing only the supplied first coordinate from 1 to 2 switches the inherited check from rejection to passage and restores both writes. The rejection raises a construction error. The model has no successful idle outcome in this panel. The signed menu still permits both target gains in every arm, and permits the second after the first. The program is invoked from outside with a tree and a traversal in every arm. This identifies a conditional reader in the running normalizer. What initiates a gain-capable operation, or causes a valid state to stay idle without an external call, remains open.

The six-arm JSON records the complete run status separately from the two-write endpoint. The observer records the first invocation of the original parent check and its exception, if any. The checked writer is the unmodified v16.53 implementation pinned in the review workflow. For local replay run study.py with the directories containing native_preparation_entry/test_entry.py, matched_protector_gain_loss/check.py, the historical holdings_only_causal_pair sources, and the v16.53 producer in that order.
