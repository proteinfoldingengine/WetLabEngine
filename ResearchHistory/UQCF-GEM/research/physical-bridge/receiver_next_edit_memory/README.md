# Reproduce the next-edit study

Use Python 3.11 or later with assertions enabled. Keep this directory beside the pinned `interrupted_receiver_normalization` and `one_loss_remote_receiver_geometry` directories from PR #188. The study uses the standard library.

```sh
sha256sum -c SHA256SUMS
python -B study.py reproduced
python -B native.py reproduced
python -B verify.py reproduced
diff -qr results reproduced
```

[RESULT.md](RESULT.md) gives the findings and scope. The two presentation JSON files list zero-based plan and position witnesses, all per-target counts, a graph digest, and the sole marked branching example. The plan dictionaries and physical palette mappings are in the sibling parent package. A packed state uses bit `7 * site_index + palette_index` for one membership. Each witness code is a toggle at that bit. Code 255 means STOP.

For each graph digest, iterate targets lexicographically and holdings in ascending packed integer order. Each row is compact UTF-8 JSON with a trailing newline: an array of target coordinates, hex holdings, integer distance, and a list of hex successor holdings sorted by integer value. Hex strings use lowercase, without a prefix or padding. Include goals and every outgoing recorded edge even if it increases distance. The verifier rebuilds these digests using backward relaxation on the original paths.

The [native certificate](results/native.json) lists all 29 candidate first changes, a complete path for each admissible first move, and paths beginning with the two original choices in both orders. Its endpoint is the first reunion of the recorded routes. The 11 common later edits can be appended to any witness to reach the original canonical endpoint.

The field `admissible_first_edits_without_endpoint` gives the complete one-step control over all 168 one-bit changes from the fork, with the retained target and without an endpoint constraint.
