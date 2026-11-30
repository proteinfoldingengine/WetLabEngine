# A completed delivery can generate a consistent successor at its receivers

Nine sites, each reading only holdings that contain its own label, construct an entire next triple relation from the output of a **standalone relocation that has already finished**. The original caller supplies one transfer. No second command, chosen destination, third-leg input, shared clock, or global table is supplied to the local update. Each site commits the change to its own register. A separate verifier checks that every triple has the same membership at all three sites. The result uses a newly implemented local continuation with explicit assumptions.

## The stopped caller

Take the stock M5 cyclic triple rule on groups A={0,1}, B={2,3,4,5}, C={6,7,8}. Three labels form a core triple if they all lie in one group, or if two lie in one group and the third lies in its cyclic successor. The initial table contains one row per core triple and no padding. The registered standalone caller relocates one member of B to C and returns. A separately registered balancing caller begins with the exact same primitive holdings history and continues. Both baseline identities were independently found in the inherited stock enumeration.

In the original row order, the standalone caller sends label 2. Its 39 indexed holdings states agree exactly with the first 39 of the balancing path. At return, all nine local registers independently select the next group A and the incoming label 2 for onward transfer. The 32 distinct core triples at return become 30 in the locally constructed successor. In particular, sites 0, 1 and 2 all restore the triple {0,1,2}, absent at return. Label 2's former and new relations change consistently at the other participating sites. The baseline successor exactly matches the continuing worker's distinct triple holdings.

| Test on standalone input | Result |
| --- | ---: |
| Stock-verified presentations, three cyclic encodings × three row orders | 9 |
| All nine sites commit precisely at return | 9 of 9 |
| Withhold the last primitive edit, then repeat the previous view five times | Zero commits in all 9 |
| Generated relation matches the balancing caller's concrete successor | 6 of 9 |
| Generated relation differs from that caller and has a verified admissible primitive realization from the identical indexed handoff | 3 of 9 |

Only after the registers have committed does the program execute the balancing caller for comparison. The local continuation gives the same physically named successor in all nine presentations. The stopped historical program ends at the same point as before. Installing the local rule selects an extension of its output. [Standalone receipts](standalone.json)

## Why one observation suffices to finish the handoff

For sizes (a,b,c), the number of distinct core triples is the cyclic sum of binom(a,3) + binom(a,2)b. The sizes (2,4,3) → (2,3,4) give 33 → 32 triples. Stock replaces the affected triples, then fills the one surplus row to the entire palette. During triple-to-triple replacement a row contains at most six labels. No row contains the whole nine-label palette until the last primitive addition. That addition completes a full row incident to every label, including the last label added. Every participant observes the full-row count change from zero to one without a timestamp.

Each site can recover the groups at both boundaries. In a complete triple core its incident pairs form two components. The predecessor group is a clique. In the other component the site's group-mates form a clique joined to all members of the successor, which form an independent set. At these boundaries all three groups have at least two members. The second component is connected and noncomplete, and its universal vertices are precisely the group-mates. Every label is visible, and an unseen isolate cannot fit either component. The complete initial table thus gives each site the same inferred capacity of 33. This uses the exact-core/no-initial-padding preparation.

The detector retains a uniquely decoded partition when its core size plus the observed full-row count equals capacity. After this first acceptance, replacement also requires a strictly increased full-row count. For the standalone preparation the initial view is uniquely decodable at every site, no increase is possible before the last addition, and at return the second view is uniquely decodable and has count one. This proves exact detection for this standalone leg under arbitrary initial storage permutations and within-block encodings that use the stock replacement rule. The nine executed presentations check particular instances. Primitive schedules that pad early and transfers with no increase in full rows require a different argument.

## How the next move is determined

Before B delivers, the gap |C|−|A| is 1. After receipt it is 2. The inherited strict rule allows a group to send to its successor when it exceeds that successor by at least two. At (2,3,4), C→A is the only strict arc. Each site compares its two decoded cyclic partitions, aligning their rotations even if its own label moved. The sole changed membership identifies the incoming label y. The earlier and later gaps and the unique new outgoing arc follow from those local observations. The rule to act when that threshold is crossed is explicitly installed in the receivers.

**Which label can move onward?** Demand one concrete choice from C, agreement independent of which site observes, and equivariance under renaming of the two completed, unordered cores. Every permutation of the old members of C fixes both cores as relations. It fixes the new member y and acts transitively on the old members. When at least two old members remain, none of them is fixed under the whole symmetry group. The only possible deterministic single choice is y. Conversely, the member that entered is recovered by taking the group difference and hence is equivariant. This does not force the decision *to* act. A pointed observer can name itself, and an ordered execution history may supply additional distinctions.

Each local register now re-evaluates only triples containing both its own label and y, using the inherited occupancy rule after the inferred move. All other incidences retain their prior value. For a member z of target A this has a direct description. Remove the triples {z,y,v} for v among the old residents of C, and add the triples {z,y,v} for v among the other members of A or the surviving members of B. These are exactly the group-occupancy changes for such triples. Since every site reconstructs the same groups and y, the three local results for a triple agree. The union is the core of the new (3,3,3) partition. No strict arc is left. The program stores only incident triples at each site and forms the union afterward for verification.

**Why some stock runs differ.** The stock worker chooses the smallest encoded member of the donating group. Cyclically changing which block is encoded first preserves the physically named boundary cores but can put an old C resident ahead of y. In the three rotated standalone comparisons that send a resident, a separate path from the exact indexed return state realizes the locally selected alternative. The test exchanges the two codes, runs the stock relocation helper, translates its primitive path back, and independently checks one-label edits, floor three, cover five or six, and exact endpoint support. The local program requires no such encoding change. Its output specifies distinct holdings; the helper constructs one particular indexed implementation.

## Upstream transfer and controls

We also ran the longer branch beginning at widths (1,4,4). The first relocation enables the stock fallback B→C; its receipt then enables C→A as the unique **strict** move. These two mechanisms should be distinguished. In the baseline run the inherited worker executes the three legs through frames 52, 96 and 130. The newly enabled third leg uses no second command. Two rotations forward the just-arrived label 1. A third sends resident 6 from identical unindexed pre- and post-receipt cores. The physical label names and within-block order are held fixed in this comparison.

| Initial widths | Stock runs | Recipient's outgoing gap before → after receipt | Actual stock third leg |
| --- | ---: | --- | --- |
| (1,4,3), eight labels | 108 | 0 → 1 | None |
| (1,4,4), nine labels | 144 | 1 → 2 | 96 forward the arrival, 48 send a resident |
| (1,5,4), ten labels | 24 | 1 → 2 | 16 forward the arrival, 8 send a resident |

The nine-label baseline is a registered preparation reproduced with the stock producer and verifier. Only the eight-label original is also bound here to a recovered campaign record by SHA-256 and full replay. The ten-label extension is outside the original six-through-nine-label cyclic census. For nine labels every surviving receiving resident recognized the exact second completion in all 432 readings. At eight and ten labels the initial resident's incident pairs admit two different capacities, so the original resident-only timing test abstained. At ten labels post-receipt eligibility and the subsequent 49–57 primitive edits were verified separately. On both positive sizes the unmodified helper, supplied real indexed holdings and the reconstructed groups, reproduced every edit in all 168 tested third legs. [Eight-label results](eight.json) · [Nine-label results](nine.json) · [Ten-label results](ten.json)

In the longer nine-label suite, all 1,296 registers across 144 presentations committed on the exact second completion without consuming a single third-leg observation. The three incident copies agreed on every triple in all 144 successors. All 96 stock-forwarding outcomes matched the stock core, and the other 48 matched independently checked primitive lifts. Every local decoder read a balanced terminal partition. Removing one copy of one triple failed the agreement check in all 144 runs. In the separate destination-only assay precisely the two members of A wrote at the handoff on every presentation, with no additional writes during the subsequent stock trace. [Destination evidence](destination.json) · [All-site evidence](registers.json)

## Two failures that changed the construction

1. A transient seven-label picture at site 0 passed the graph-shape test at frame 5 of the longer baseline. A previously unseen label appeared at frame 6. A shape that identifies the palette on a completed core need not identify it mid-relocation. The revised detector keeps all directly seen labels, invalidates a contradicted palette, and discards its associated partition. Earlier emitted writes would still count as errors. [First failed implementation](https://github.com/proteinfoldingengine/WetLabEngine/commit/01b102adeb1410c991da9742aa9603df4b85acad)
2. A capacity-compatible temporary partition sometimes appeared with no new full row. Both destination members wrote correctly on all 144 presentations, but eight missed the migrant's own register. In the direct standalone test, that register missed two of nine. On one failing path its temporary view at frame 34 displaced its initial partition; return was at frame 44. Requiring a strict increase in the count before replacing the accepted partition fixed that particular ambiguity. [Partial result and failed test](https://github.com/proteinfoldingengine/WetLabEngine/commit/72005e63375b027e3cdd964e56c33fafeafd7d55)

## Scope and replay

This is a constructive one-step result inside a prepared discrete information model. Each site is supplied its own incident holdings stream and the local update rule, including the choice to advance on the unique strict crossing. The initial carrier, three-block core law, first relocation and delivery of local observations remain supplied. The two historical callers remain indistinguishable through the shared prefix. The local arrays provide an ordering of observations but no timestamps. Deriving the continuation principle itself, physical time, a metric or a physical interaction remains open. The calculated widths, threshold crossing, mover, destination and consistent successor are the outcomes of interest.

The five prospective additions and the original [plan](PLAN.md) precede their respective tests. The source and evidence include stock and alternative outcomes and the counterexamples. To reproduce at the published revision, run from this directory with Python 3:

```sh
set -e
for pair in "8 eight" "9 nine" "10 ten"; do
    set -- $pair
    python3 -B experiment.py "$1" > "/tmp/onward-$2.json"
    cmp "$2.json" "/tmp/onward-$2.json"
done
for suite in destination registers; do
    python3 -B "test_$suite.py" > "/tmp/onward-$suite.json"
    cmp "$suite.json" "/tmp/onward-$suite.json"
done
python3 -B standalone.py > /tmp/onward-standalone.json
cmp standalone.json /tmp/onward-standalone.json
```

[Destination test](DESTINATION_PLAN.md) · [Palette repair](PALETTE_REPAIR.md) · [Consistency test](CONSISTENCY_PLAN.md) · [Standalone test](STANDALONE_PLAN.md) · [Full-row repair](FULL_ROW_PLAN.md)
