# Reproduce the intrinsic pruning and symmetry tests

Use Python 3.11 or later with assertions enabled. Keep the sibling directories `receiver_next_edit_memory` and `one_loss_remote_receiver_geometry` from the pinned PR #189 checkout. The four commands use the Python standard library.

```sh
sha256sum -c SHA256SUMS
python -B experiment.py replayed
python -B causal.py replayed
python -B depth.py replayed
python -B audit.py replayed
diff -qr results replayed
```

[RESULT.md](RESULT.md) contains the findings and proofs. Rows in the fork data are bit masks in the archived palette. A numeric edit code equals seven times the site index plus its palette slot. The signed response records use (site index, palette slot, gain). Use the `names` and `palette` arrays in [fork.json](results/fork.json) to recover the physical identifiers. The pruning graph stores the full starting rows and after-state per edge, and all trigger and cover measurements; the archived input and atomic worker reproduce the complete v16.26 receipt. A depth-edge row gives the before and after site masks for b, the site that loses b, the native trigger, and global cover change. Label a is retained at every site.

The tiny-universe digests use compact JSON followed by a newline for each record, in order of sites, palette size, parent tuple and row masks. The deletion record is [parents, palette size, initial rows, sorted (terminal rows, count) pairs]. The causal record has the same first three fields followed by every signed event and its sorted new different-site responses. Independent enumeration regenerates both digests.
