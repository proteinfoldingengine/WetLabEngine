# A closed parent update can enable a reciprocal write at its children

Two finite examples restore the entire indexed parent table while leaving an unordered pair of labels identifiable from the children. An explicit continuation reads the returned holdings and the rooted incidence alone. It computes the pair, writes to the children holding just one side, and reaches a state where the same rule is idle. It requires no receiver list, direction, phase marker or prior trace as an argument. The parent operations and the leaf packet come from the archive. **The rule that connects them is proposed here.** The archived outer entry returns its record and makes no such dispatch. [State map](advance.py) · [Parent worker](../../../demos/v16.54-parent-support-connectivity/mechanisms.py#L296-L324) · [Packet primitive](../../../demos/v16.54-parent-support-connectivity/model.py)

This follows [PR #202](https://github.com/proteinfoldingengine/WetLabEngine/pull/202) and the [agent’s registered M9 clearance](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7279240787). Here the retained difference is present at outer return. The state map is evaluated after that return in the experiment.

## What survives a closed parent update

The registered M6 guard construction has 92 successful two-guard source commands over four choices of child width `h` and root cover rank `q`. We ran each through the original M9 nested lift. Its four registered M9 inputs use shift 1 and reversal 1. The other 88 are extensions of that lift to admitted M6 commands. In four identity-target commands the parent travels a nonconstant path back to its exact initial table. The subtree changes occur under parents whose holdings equal the entire root palette. Call these the full parents. For each one, take the union of its immediate children's current labels.

| Width | Root rank | Initial child unions at full parents | Distinct returned unions | Unique smallest set hitting all the returned unions | Physical additions under the proposed rule |
| ---: | ---: | --- | ---: | --- | ---: |
| 2 | 3 | All {0,1} | 2 | {2} | 0 |
| 2 | 4 | All {0,1} | 5 | {2,3} | 4 |
| 3 | 3 | All {0,1,2} | 3 | {3} | 0 |
| 3 | 4 | All {0,1,2} | 9 | {3,4} | 6 |

In the width-two, rank-four example the five returned unions are **02, 03, 12, 13, 23**. Their parent rows are still identical. Each union now matches the holdings of a different existing size-two parent. Initially every union matched the same parent. This is a new identifiable relation between existing sites, recoverable without the site indices used to display it. [Four complete cases](cover.json)

For these four paths, the first guard stage temporarily reduces each full parent to a different width-`h` guard row. Its `h` disjoint singleton children must then occupy all `h` labels. The final reorder expands that parent back to the entire palette and leaves those singleton assignments in place. The archived clipping step changes none of these four paths. The resulting family consists of every `h`-subset of a set `A` of size `h+q−2`, except one subset `E`. For any such family, a set hits every surviving subset precisely when its complement contains no surviving `h`-subset. The unique largest allowed complement is `E`. The unique minimum hitting set is therefore `A − E`, of size `q−2`. The same calculation on the unchanged parent memberships alone yields minimum size one. [Cover replay](cover_read.py)

## A continuation determined by the returned state

The proposed map selects non-leaf full parents using present memberships. It requires their child unions to have a unique minimum hitting set of size two. At each full parent containing just one member in its child union, the inherited packet adds the other member to every child holding the first. A parent whose children already carry both makes no edit. The remaining nodes keep their holdings. All reads use the same input state.

**Proposition.** On a finite valid rooted membership table, this map commutes with renaming labels and permuting sibling sites. If enabled, it makes at least one edit in each direction, preserves every node’s minimum child cover throughout any ordering of the edits, and has an idle second application.

**Proof.** Full membership, union, the unique unordered minimum pair and current holder sets are invariant under relabeling and transported by site permutations. Minimality supplies a parent containing each member without the other. At each affected parent the newly added label was absent from its children. During any partial update its child support stays inside the unchanged support of the old label. Any cover using the new label can use the old one in its place. Additions cannot increase cover number, so it stays exact. Each selected parent itself holds the entire palette, preserving containment. Other child families keep their covers. After all writes both labels occur in every selected union. A singleton now hits them all, disabling the rule.

The full unordered returned tree in each rank-four identity example admits a symmetry exchanging the two labels. A single directed choice would break that symmetry. Among subsets of the two reciprocal packet directions, the empty set and both directions are invariant. Choosing a nonempty equivariant update **within this two-direction class** forces both. This argument supplies neither an obligation to advance nor exclusivity against other classes of operations.

The separate replay invoked the stock M1 `double_packet` entry with both reciprocal directions. Both schedules produced the same indexed projected endpoint. Executing the corresponding stock packets at the physical children produced the same physical endpoint as the state map. All **24** orders of the four additions and all **720** orders of the six additions passed. Each physical destination came from its current holding. A control that writes to a different child gives the same projected union and cover, demonstrating what the old-holder condition adds. The child holdings already met the proposed eligibility condition at nested edits 72/128 and 144/258 respectively. Those are indices along the two paths; the eligible parents earlier in a path can differ from those at return. [Reciprocal replay](reciprocal.json) · [Alternative-child control](cover.json)

## Does the source determine which continuation becomes available?

We paired the 92 runs by changing only the M6 reversal command, fixing width, rank and shift. Within each of the 46 pairs, the entire initial nested table was identical and the same physical full parents held the same labels at return. Other exterior target rows could differ.

| Outcome on 46 paired commands | Pairs |
| --- | ---: |
| Both idle | 27 |
| Exactly one enabled | 12 |
| Both enabled, same pair | 6 |
| Both enabled, different pairs | 1 |

In the last case (`h=3, q=4, shift=5`), one source selects **{1,2}** and produces six physical leaf additions. The other selects **{0,4}** and produces seven. Both arms use the same continuation, which sees only current data. All 92 initial states were idle and 26 returned states enabled the map. **Zero of the four registered M9 endpoints enabled this unique-pair rule.** Three registered endpoints enabled the less restrictive stock `shadow` reader, which accepts a selected pair from a larger or tied cover. [Paired source evidence](source.json) · [Registered comparison](cover.json)

The map agreed with the separately executed stock-packet realization across all 92 returns and 368 tests with reindexed sites, reordered siblings and renamed labels. An exhaustive small test checked 4,802 overlapping and singleton preparations, including 2,310 enabled cases, and 28,188 intermediate subset states counted across those cases. [State-map replay](state.json)

## Controls on the interpretation

- All 1,288 initial parent stars were fixed points of the local v16.53 normalizer in its inherited numeric order; 839 returned stars produced edits when passed directly to the same local entry. In the smallest closed case, one child retained 2 instead of 1. On a fresh local invocation the worker added 1 there, then removed 2. Across all 240 common local presentations of that star, both arms were active in 216, and each arm alone was active in 12. That single-star firing test depends on enumeration. The reciprocal construction above uses an unordered hitting pair. [Single-star replay](result.json)
- The predicted permutation of the children of an initially tight parent upon return did not appear anywhere in the 92-case screen. The four global loops retained their changed assignments on parents with spare capacity. Two admitted parent commands did yield different sole replacement labels at the same deletion in the same physical leaf. At step 20, commands with shifts 4 and 5 removed 1 from site 3 with children (2,1), writing 3 and 4 respectively. [Witnesses](result.json)
- The original M9 entry constructs fresh child holdings on invocation. Re-running the same entry reproduced its cold start and complete path. Its return is a real stop witness. The state map requires the rooted carrier, access to the child unions across full parents, and the decision to apply this particular law. The reciprocal writes are verified physical-site edits **within the finite model**. Establishing inherited access and dispatch on the same state remains open.

## Reproduction

Run the following from this directory in a checkout with the historical v16.53 Git object `f6d4d792aa6ec1d7c058eeb21fa3a4de267dacb8` available. Its two bound files are checked by the stock implementation. Use Python 3 with assertions enabled.

```sh
set -eu
for pair in replay:result cover_read:cover reciprocal:reciprocal source:source state_replay:state
do
    out=$(mktemp)
    python3 -B "${pair%:*}.py" > "$out"
    cmp "$out" "${pair#*:}.json"
    rm "$out"
done
```

The replay regenerated M6 and M9 with their stock record verifiers and independently predicted every primitive M9 frame. Registration status follows the [original enumerators](../../../demos/v16.54-parent-support-connectivity/universe.py) and [published campaign counts](../../../demos/v16.54-parent-support-connectivity/evidence/validated/run-37075311542-attempt-1/AGGREGATE.json). These are source replays; the original compressed campaign records were not re-compared byte for byte. The successive [parent-return](PLAN.md), [local-reader](LOCAL_READ_PLAN.md), [cover](COVER_PLAN.md), [physical-write](PHYSICAL_PLAN.md), [reciprocal](RECIPROCAL_PLAN.md), [paired-source](SOURCE_CONTROL_PLAN.md) and [state-map](STATE_MAP_PLAN.md) predictions were committed before their corresponding tests.
