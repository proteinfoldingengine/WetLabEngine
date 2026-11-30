# Reproduce the reversible tree-identification experiment

Use Python 3.11 or later with assertions enabled. Keep the sibling directories `holdings_only_causal_pair` and `one_loss_remote_receiver_geometry` from the pinned parent. No external Python packages are needed for the scientific experiment.

```sh
sha256sum -c SHA256SUMS
python -B run.py replayed
python -B topology.py replayed
python -B neighbors.py replayed
python -B readout.py replayed
python -B check.py replayed
diff -qr results replayed
```

[RESULT.md](RESULT.md) states the model assumptions, proofs and count conventions. In the compressed paths JSON, trees are maps from non-root sites to parents. States contain rows in the published site order and all compatible tree indices. The four frames are the start, first edit, second edit and undo of the first. The topology certificate uses pairs [frame index, tree index]. A step in one frame changes the topology; a step to the next frame uses the same tree for the membership edit. In the neighbourhood certificate, the two lists of named trees per word witness the second and third membership edits.
