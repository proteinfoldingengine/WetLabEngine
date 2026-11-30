# Replay the holdings-only causal-pair study

Use Python 3.11 or later with assertions enabled. On this branch, run these commands from this directory. Keep the sibling directories `intrinsic_pruning_frontier` and `one_loss_remote_receiver_geometry`. The programs use the standard library and the pinned historical atomic worker and receipt checker.

```sh
sha256sum -c SHA256SUMS
python -B study.py replayed
python -B unbounded.py replayed
python -B cover.py replayed
python -B audit.py replayed
diff -qr results replayed
```

[RESULT.md](RESULT.md) gives the proofs and scope. A tree in the JSON maps every non-root site to its parent. A signed event is [site, label, gain]; false denotes loss. The fields `carried`, `exists` and `every` in the bidirectional evidence give all new events at other sites after the indicated first edit. They respectively use the original tree, the union, and the intersection over freshly inferred trees. The values in the no-degree-limit report are recomputed from the changed rows. No event is inferred from a traversal order.
