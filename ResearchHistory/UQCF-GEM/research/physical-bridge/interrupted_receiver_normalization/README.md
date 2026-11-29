# Reproduce the interrupted receiver experiment

Use the branch containing this directory and its sibling `one_loss_remote_receiver_geometry` from draft PR #187. Python 3.11 or later is sufficient. Run in this directory with assertions enabled.

```sh
sha256sum -c SHA256SUMS
python3 -B run.py reproduced
python3 -B audit.py reproduced
diff -qr results reproduced
```

[RESULT.md](RESULT.md) explains the experiment and its scope. The three plan files preserve the primary and supplemental questions in the order they were frozen. The auditor checks their Git blob identities and the parent package's pinned checksum manifest.

Each presentation file contains the full indexed frame census and a dictionary of verified stock plans. A plan stores the starting and ending holdings, measured target, overlap, named source event indices, and its elementary edit word. Decode that word from base64. Each byte equals seven times the tree site index plus the presentation's palette index. XOR the site's bit in that label view to replay the edit. Case IDs retain the presentation-specific site and label indices; `names` and `palette` translate them to the physical names. Duplicate raw states share plan storage and keep their distinct frame identities.

The collision files include both complete physical paths. `*_collision.json.gz` contains a shortest pair for equality of full endpoints. `*_exterior.json.gz` contains a shortest pair for exterior edits and, when present, another for matching absolute indices and duration. A path is a sequence of seven label view masks, one bit per site. `audit.json` contains the full cross-tables and control outcomes.
