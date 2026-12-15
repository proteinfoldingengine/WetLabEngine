# The first guarded sender can identify its peer before the route is constructed

Let M be the set of upper branches initially lacking a label x in the original v16.53 complement planner. Suppose M consists of two sites S and W. If the first guarded release of x comes from S, its direct receiving site must be W, under every traversal and palette order for which that event occurs. This identifies a physical receiver from the starting incidences and the identity of the firing source. It does not assert that S must fire. In particular, S initially lacks x and must acquire it before it can release it.

## Proof and historical replay

The original planner initially assigns the absence of each label to its first nonholder in traversal order. Cleanup fills the other absences. Until the first guarded movement of x, the stored owner of its absence therefore belongs to M. A transfer first makes x physically absent at the releasing site and then physically present at that stored owner. The two sites are distinct by the transfer's addition guard. Given S as the first releasing site, the owner lies in M minus S. When that set has one element, this determines the receiver without knowing which traversal or target the program used. The argument also applies if the first movement of x is a capacity detour. A later guarded movement can have a different owner.

The frozen v16.53 campaign regenerated to Git blob 9dd2e4445bca36dfe59f10fc7b7debd1ee2bc81e. All 132 rank-three R trajectories matched their originals and passed the historical verifier. Of their 226 guarded transfers, 28 meet the two-absence and first-sender conditions. Every predicted address matched the actual transfer. For example, in zero-based case 408, physical sites 2 and 3 initially lack label 0. Site 3 releases it at edit 6 and site 2 acquires it at edit 7.

A separate fork preparation tests the same theorem in a tree with descendants. The initially missing sites are S and the width-five fork W; the other two upper sites hold x. In 384 runs covering both payloads, both wide forks, all upper traversals and both orientations of each binary split, S gave the first guarded release of x in 32. All 32 actually loaded S first, released from it to W, and wrote x into W's descendants. In the reference example S acquires 3 at edit 61, releases it at 85, W receives it at 86, and its leaf stores it at 87. Each of the 256 other-source runs and the 96 runs with no guarded transfer also completed with x retained exclusively at W among the four upper branches. There was at most one guarded transfer of x per run in this panel. The proof does not require that empirical restriction. The 384 variants are related deterministic checks of this family.

## One remote holding switches the route

In a second family S starts with both 3 and 6. Both candidate fork roots initially hold {0,1,2,4,5}; one fork has width five and the other width one as in the previous result. U holds 7. Keep the upper traversal S, narrow fork B, wide fork A, U. Give B an additional label, either 3 or 6. The initial state of S and the entire subtree A are identical across the two runs.

| B's extra holding | Source edit 85, release 3 | Source edit 87, release 6 |
|---|---|---|
| 3 | A gains 3 at 86 | B gains 6 at 88 |
| 6 | B gains 3 at 86 | A gains 6 at 88 |

The source's complete local holding agrees at every frame across these 112-edit runs. The full event dictionaries also contain remote holdings and accordingly distinguish the preparations. All four releases and their full source dictionaries were verified using the original atomic checker. Each immediate receiver-first alternative places the label on all four branches and gives rank one against target three, outside the admitted one-unit band. Both paths are run by the original normalizer from their respective preparations.

The full physical trees agree from frame 88 to the endpoint. In both runs A's later reader performs the same six edits. Thus this experiment routes two releases differently without leaving that routing distinction in the final tree. Its positive result is the change of physical peer for the very same sequence of source-local events.

Relative to the baseline with neither extra label at B, adding only 3 changes A's acquisition of 3 from an ordinary fill at edit 50 to a guarded transfer from S at edits 85–86. This comparison changes a single incidence outside both endpoints of S-to-A. In the baseline S still holds 3 when A first gains it.

## Predicting acquisition at the wide fork for this family

For the selected label x in palette position 3, W ultimately holds all five leading labels. Let O be the first upper branch initially lacking x, and G the first upper branch other than W. If O differs from W then W obtains x during cleanup. If O equals W then W obtains it from G in a guarded transfer. No earlier priority label has W as its goal, since all occur at W in the canonical target. Before x is processed, its absence therefore cannot be pushed out of W by a capacity detour. Its scheduled move puts its absence at G, the first canonical nonholder.

This formula predicted W's acquisition in all 1,152 tested preparations and orders. Without a second initial holder of x, S directly supplied W in 64 of 384 runs. Giving the narrow fork x raised this to 80 of 384. Giving it the other payload kept the count at 64. With S the only initial holder, its direct handoff requires S and W to occupy the first two traversal positions in either order. With the narrow fork also holding x, one additional order per 24 qualifies, namely S, narrow fork, W, U.

All counts use the original path verifier. Live observation of the complement worker distinguishes its guarded transfers from the initial fills. The acquired quantity here is a label. The prepared tree and the call that starts normalization are supplied.

[Reproduction script](source_route_switch.py) · [Original-record cases, focal paths and counts](source_route_switch_results.json) · [Earlier combined guard and receiver read](GUARDED_WIDTH_RECORD.md)

From the repository root run with assertions enabled.

```sh
python ResearchHistory/UQCF-GEM/research/physical-bridge/archived_native_receiver_cycle/source_route_switch.py ResearchHistory/UQCF-GEM/demos
```
