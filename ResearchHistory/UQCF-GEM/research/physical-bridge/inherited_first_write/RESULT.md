# A remote singleton determines the first receiver loss

Start with four sites holding {a}, {b}, {a,c}, and {a,b,c}. The archived normalizer's first edit removes c from the third site. Replace only the first site's holding with {c}, and the first edit removes a from the same third site. Both predictions passed every one of the 36 presentations of each preparation. Immediately after the edit, the receiver alone identifies the prepared source alternative. At the worker's terminal endpoint its possible holdings are {a}, {b}, and {c}, each in 12 presentations for either input. Equal counts describe enumeration, not a probability law.

## Why the receiver is forced

With four sites and internal arities restricted to 2, 3 or 4, the only possible shape is a three-leaf star. Only the full row can be its root. Two labels suffice to hit all three leaves, and no single label does. In this branch the archived worker selects a pair of children with an overlapping label. Exactly one pair overlaps, and the overlap is the singleton at the changed source. Every leaf has canonical width one. Normalizing the two singleton leaves makes no edit. At the doubleton leaf the worker keeps the overlap first and removes its other label. This proves independence of all site and palette presentations. Changing a single site's preparation changes which loss the unchanged receiver undergoes. Choosing to run this inherited normalization law, including its width convention, is an assumption. The program generates the receiver edit; it does not generate the paired source intervention.

## Exhaustive checks

The census counted 1,316 indexed holdings assignments and 52,560 compatible presentations across 3 or 4 sites and 2 or 3 labels. The unchanged verifier checked every distinct native path against its independently constructed canonical endpoint. Reindexing cached paths preserves the physical identities of sites and labels. There were 179 states with a unanimous signed first edit. The 35 single-deficit states each gained their sole missing membership. The other 144 are the full orbit of the four-site forced-loss example under renaming. The size follows from 24 site orders and 6 label orders, with trivial stabilizer. No state with a forced first edit had a forced second edit on restarting the worker from the resulting raw holdings.

For a single missing membership, at least one label is held by every leaf. The archive expands all children at cover one, so the unique deficit is the unique first write. All single-deficit precursors of fixed dimensions coalesce at exactly the same all-full holdings after one write. The action cannot be recovered from those holdings alone. At five sites, other shapes are admissible. With two labels, 96 of the 480 presentations of a representative one-deficit state begin with a loss; with three labels, 288 of 1,440 do. The simple forced-gain conclusion depends on the geometry allowed by the holdings and arity constraints.

## Replay

Run from this directory with Python 3.10+ and its sibling one_loss_remote_receiver_geometry/normalizer as committed in the parent. Both commands should produce empty diffs.

    python replay.py | diff - results.json
    python paired.py | diff - paired.json

The first public plan predates the census. The second records the paired prediction after discovery of the 144 losses and before the paired replay. This establishes a bounded within-model interaction and an immediate receiver record. A unique continuing sequence based on current holdings alone remains open.
