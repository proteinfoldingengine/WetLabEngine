# Reading a hidden pairing on one evolving preparation

The distinction that matters in this experiment is which cover targets the history must preserve. With targets recomputed at each call, a count-only decoder recovers the hidden pairing on every balanced preparation in 15 directed M1 calls. With the initial nested cover targets fixed, no adaptive strategy using only individual M1 packets can guarantee recovery on the same family.

[Prospective scope](PACKET_STREAM_SCOPE.md) · [Archive replay](packet_stream.py) · [Counts](packet_stream_expected.json) · [Earlier independent-preparation inverse](PACKET_COUNT_INVERSE.md)

## Experiment

The known family has a full root, four group sites each holding a disjoint label pair, and two singleton tips of each of eight colors. The 105 perfect matchings of eight named colors are the hidden alternatives. Within each trial there is one evolving table. The decoder receives the palette, its own probe identities and the number of elementary writes per completed packet. The archive verifier separately receives the original parent map for the nested checks. The experimenter supplies the family and the probe protocol.

A packet indexed by target label u and donor label v updates the target footprint to its union with the donor footprint. Choose the smallest unresolved color v and query every other unresolved target using v as donor. Its mate gives two writes. Each other target gives three. Remove the pivot and its mate from the unresolved labels, leaving all edits in place. Repeat with seven, five and three targets, then infer the last pair by elimination.

To see why this survives accumulated changes, write each unresolved footprint as its original footprint union a common set P. Initially P is empty. After a sweep every remaining footprint shares the additional pivot footprint. P is thus the union of original footprints of earlier pivots. Those pivots occupy disjoint, already resolved groups. They can mask the root, which was shared anyway, but none of the new pivot's group site or tips. The two or three writes therefore persist at each sweep. This proof uses the promised balanced family. It does not infer the group sizes or tip multiplicities from an unknown starting topology.

The archived producer and flat verifier completed 1,575 calls across 105 histories. All 1,575 paths passed the nested verifier against the targets at the start of their respective calls. Under the fixed initial targets every protocol history encountered its first failure between calls two and seven. Counts following a fixed-target failure belong only to the per-call experiment.

## Fixed-target obstruction

The nested verifier bounds the sum of absolute cover-number deviations across all internal sites by one at every primitive step. Initially the root cover is four and each group cover is two. Consider any first nontrivial directed query. Relabel its colors 0 and 1. In 15 possible starting matchings they share a group. In those cases the first packet takes two writes, makes one color common to all four tips of that group, and drops its cover to one. This consumes the full allowable deviation.

* Another packet within this group preserves the common color. Only the reverse direction can add anything, and it can do so only once.
* A packet internal to any other group makes a color common to all its tips, producing a second cover drop.
* A packet across groups makes two root children share a color. The four root children can then be covered with at most three colors. Existing group-cover drops persist because M1 only adds memberships.

Thus every cross-group or other-group packet violates the fixed guard. This argument applies after any accepted continuation. After the two-write opening there are exactly two reachable holdings tables for each of the 15 matchings, distinguished by whether the reverse packet has run. The accepted counts and refusal flags are identical for all 15. Even an observer who sees atomic rejections with no state change cannot distinguish the 15 alternatives this way. Giving the observer discarded candidate paths or edit counts from refused requests would add a different measurement channel.

The replay checked every one of the 56 ordered requests at both reachable states for each of the 15 completions. The exhaustive check of the obstruction was added after the preregistered fixed-target comparison. By relabeling, any strategy's first distinct-label choice has such a branch. This is a worst-case impossibility for guaranteed identification. It does not say every first choice on every preparation traps the observer. It assumes M1-only operations, the fixed original hierarchy for verification, and no information beyond accepted counts and optional refusal flags.

Both experiments externally select the packet requests. The positive result removes the fresh-copy requirement for a specified family. The obstruction identifies a case in which holdings outside the affected group can remain permanently indistinguishable to this channel. Neither result derives an initial firing rule.
