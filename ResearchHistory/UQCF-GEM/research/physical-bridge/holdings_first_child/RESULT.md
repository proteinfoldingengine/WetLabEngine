# Can the memberships choose the first child?

A child can be recognized from the rows: site 7 is the only forced direct child of root 11 across all 7,313 bounded completions. The worker has no instruction giving that child precedence. It accepts an ordered tree; layout recursively reads the children as passed, and normalization loops over the resulting child list. The data identify all sites individually except 8 and 9, which can exchange while leaving the identical holdings fixed. Exhausting the 120 label renamings gives only the identity label symmetry. Thus there is no symmetry exchanging sites 10 and 6 that by itself makes a choice between them impossible. Their distinguishability supplies no direction of priority.

## Locate the order that matters

The original #251 witness has 576 ordered presentations from independent sibling permutations. With the default palette the producer starts with site 10 gaining b and site 6 gaining a in 96 cases. Each of the four possible first root children (5, 7, 8, 9) succeeds in exactly 24 of its 144 presentations. The order at site 7 completely separates the results: all 96 presentations with children 10,6,1 succeed; none of the 480 presentations with another order there succeed. The first child at the root and the first site receiving an edit are different quantities.

## An explicit local criterion with no site names

On that witness, each child of site 7 lacks one label of its parent's set. For each candidate gain, first check whether the signed rule permits it. Among permitted candidates give priority to the one that adds the fewest compatible bounded trees. This criterion was tested alongside its opposite after identifying the critical child group. It is an extra hypothesis about priority.

There are initially 7,313 trees. Site 10 gaining b adds 32,277 trees (39,590 total); site 6 gaining a adds 35,649 (42,962 total); the gain of z at site 1 is illegal. Smaller increase first therefore ranks site 10 ahead of 6 and both ahead of 1. The opposite criterion chooses 6 first. After the gain at site 10, the only remaining legal candidate in that child group is site 6 gaining a (122,670 resulting trees). Both a subset-count recurrence and direct parent-map enumeration give the counts. The archive's resource limit on stored completions was raised from 100,000 to 150,000 for the independent enumeration; the mathematical compatibility conditions are unchanged. These counts are for all compatible trees at each edited state, not just refinements of the witness.

This gives a way to compute the exact successful local order from the memberships **given the witness child group and an explicit objective**. No id or label-name tiebreak is needed for those children. The scan of the other sibling orders supplies the witness-level execution check for the default palette. The original producer does not count compatible trees when it orders children. Both the held tree and the new local ranking assumption are substantive inputs.

## Broader controls

A separately registered ranking assigns each site a key by canonicalizing the entire anonymous membership table over every relabeling. Ties are permuted exhaustively rather than broken by site number. Smaller key first is sufficient on 388 supplied trees under the default palette, or 412 when the forced child gets priority. Larger key first yields zero in both versions. Each smaller-key policy has a positive tree where all residual tie resolutions and all 120 top-level label orders succeed. None of these four policies succeeds on the original witness. Checking a reversed site indexing together with every label renaming recovers the same per-site keys. These are diagnostic order policies, not native calls.

There is also a decisive counterexample to any traversal-only guarantee for the given memberships. A compatible tree has root children 7,8,9, with site 10 below site 7. All three root children share labels, giving root rank one. In the pinned producer's ternary rank-one branch, the worker fills the missing labels of immediate root children before recursing. Every child of this root has a missing label. Whichever child is visited first, the first edit is at 7, 8 or 9. Site 10 cannot receive the first gain under any sibling or palette order on this tree. No reordering policy alone guarantees the two gains across the admissible geometry. The counterexample concerns this normalizer, not all possible membership laws.

## Replay

Run first_child.py and local_scores.py with the four directories used in #252: native_preparation_entry, matched_protector_gain_loss, historical holdings_only_causal_pair, and the pinned v16.53-four-child-boundary. Compare stdout with result.json and local.json. The first script reports the complete contingency tables, canonical ordering controls and counterexample parent map. The local scripts use masks a=1,x=2,b=4,z=8,w=16.
