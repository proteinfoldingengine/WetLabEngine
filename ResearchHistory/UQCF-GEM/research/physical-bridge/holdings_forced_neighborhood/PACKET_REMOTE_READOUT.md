# Equal cover numbers, different permission for the same receiver write

Two earlier histories can give a receiver identical holdings, identical footprints of both queried labels across the entire tree, and identical current cover numbers at every internal site. Even under these matched conditions, the same M1 request passes the original fixed nested verifier in one history and fails at its first proposed edit in the other.

## A worked example

The initial four root children A, B, C and D hold label pairs {0,1}, {2,3}, {4,5} and {6,7}. Each label has two singleton tips. Use the verified [packet followed by withdrawals](PACKET_LOSS_ESCAPE.md) to reach either of these histories:

| History | Earlier replacement | Root children already sharing label 0 | Current root cover |
|---|---|---|---:|
| Overlap | 2 becomes 0 in B | A and B | 3 |
| Disjoint | 4 becomes 0 in C | A and C | 3 |

All four group covers remain two. The root still holds all eight labels. In both histories propose copying label 3 into every row holding label 6. The footprints of 3 and 6 are identical across the two preparations. Each flat worker proposes exactly the same three local edits in D, first at its head and then at its two 6 tips. The entire receiver group starts in the same state in both.

The first proposed edit gives B and D a shared label, 3. In the overlap history the two shared pairs A–B and B–D both use B. They cannot cover four children with two labels, so the root still needs three. The entire path passes. In the disjoint history A–C and B–D cover all four children with two labels. This is two below the original target of four, so the fixed verifier rejects the first edit. With the current cover of three used as the reference instead, both complete paths pass. The four group covers stay constant throughout both paths.

## Why the arrangement matters

For any node with n nonempty children, suppose each label reaches at most two of them. Link two children when they share a label. Let m be the largest number of links with disjoint endpoints. Then the minimum number of labels covering all children is exactly n − m.

For the upper bound, choose one shared label for each of m disjoint pairs, then a label for each remaining child. For the lower bound, assign each child to one selected label covering it. Every used label receives one or two children. Those receiving two give disjoint pairs, so at most m labels can cover a second child. This proves the identity, an instance of the matching and edge-cover relation. In the example the first edit changes the maximum number of disjoint pairs from one to either one or two. No child gains or loses a second local cover requirement.

The [replay](packet_remote_readout.py) checks all 24 assignments of the four group roles and 16 choices of the four relevant label orientations, giving 384 paired constructions. These are permutations of the construction. The script independently checks the cover identity against the archived cover routine on all 809 covering families of distinct singleton and pair supports on four children. For a boundary control, one label on three children plus a different label on the fourth needs only two labels. The pair graph predicts three. The support-size hypothesis is essential. [Counts](packet_remote_readout_expected.json)

## What can the receiver observe?

Without a probe, any readout from D's own holdings has the same value in both histories. Even adding the queried labels' complete footprints and the entire current cover profile does not distinguish them. With the supplied probe and a system that commits a packet exactly when the fixed nested verifier accepts it, a designated 6 tip can read one bit from its own final holdings: it holds 3 after acceptance, and retains {6} after rejection. No refusal flag enters this local readout. The known attempt and an opportunity to inspect after its resolution are supplied. An unchanged tip alone cannot identify a rejected attempt without that context.

The flat worker by itself produces the same candidate record in D in both histories. More generally the elementary M1 row update adds the target exactly when that row holds the donor. For any common sequence of completed M1 requests, identical starting rows remain identical by induction. This also applies to requests chosen deterministically from matching local endpoint histories while completion stays common. Thus the differentiating operation here is whole-tree admission. The verifier evaluates a proposed complete path; execution gated by its verdict is an explicit interpretation, not a historical autonomous dispatcher. Deriving a native trigger or a local implementation of that gate remains open.

[Prospective scope](PACKET_REMOTE_READOUT_SCOPE.md). Run `python packet_remote_readout.py` from this directory. The exhaustive independent support-family panel, width-three boundary control, and refreshed-reference check extend the planned comparison.
