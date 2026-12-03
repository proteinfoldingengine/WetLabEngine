# A common parent cut reads an earlier clearance at opposite leaves

Two complete executions of the unchanged v16.54 M9 worker start with identical holdings at every leaf. One initial incidence differs at their parent. The worker produces 28 identical remaining parent edits from an identical table of all six parent rows. On the fifteenth of those edits, a common deletion of label 3 at parent 16 makes the inherited clearance write label 0 at leaf 18 in the reference and leaf 17 in the variant. The code obtains that address from the current leaf holding of 3. Neither call supplies a recipient leaf or restarts at the point of agreement. Both complete records pass the original independent verifier.

This realizes a consumer of history retained in fine physical holdings after the coarse holdings agree. It uses the existing M9 construction on a supplied hierarchy and target. The matched M4 clone endpoints on PR #224 have a different input type. No inherited caller from that clone into this lift has been identified.

[Controlled-path registration](PLAN.md) · [Complete-call registration](M9_FOLLOWUP.md) · [Original M9 reader and dispatcher](https://github.com/proteinfoldingengine/WetLabEngine/blob/1d306901ffde88ac0d4f65f71886c42bb8e19bd1/ResearchHistory/UQCF-GEM/demos/v16.54-parent-support-connectivity/mechanisms.py#L297-L342) · [Inherited clearance source](https://github.com/proteinfoldingengine/WetLabEngine/blob/f6d4d792aa6ec1d7c058eeb21fa3a4de267dacb8/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary/producer.py#L35-L69)

## Exact complete-call witness

The reference is the registered M9 case with two leaves per parent, guard parameter 3, and five labels. The variant omits just label 2 from parent 16 at entry. All initial leaf holdings, roles, target rows, shift, reversal and code are identical. Both use parent paths computed by the original guard worker. Parent-boundary numbers below are zero-based and are used only for auditing.

| Boundary or event | Reference | Variant |
|---|---|---|
| Initial holdings at parent 16 | {0,1,2,3,4} | {0,1,3,4} |
| Initial holdings at leaves 17,18 | {0}, {1} | {0}, {1} |
| First removal at parent 16, label 0 | Leaf 17 receives 2 and loses 0 | Leaf 17 receives 3 and loses 0 |
| At the start of the common parent suffix, boundaries 8 and 7 | Leaf 17 holds 4, leaf 18 holds 3 | Leaf 17 holds 3, leaf 18 holds 4 |
| Common removal of 3, boundaries 22 and 21 | Leaf 18 gains 0, loses 3 | Leaf 17 gains 0, loses 3 |
| Common removal of 4, one edge later | Leaf 17 gains 1, loses 4 | Leaf 18 gains 1, loses 4 |
| Final holdings at leaves 17,18 | {1}, {0} | {0}, {1} |

The first removal chooses the smallest unused role held by the parent. With 2 present it chooses 2; with 2 absent it chooses 3. The next removal of 1 at that parent moves leaf 18 to 3 or 4. The reference then removes 2 at the parent and moves leaf 17 to 4. At the resulting common parent table, the only differences anywhere in the full state are the two leaf holdings. Fourteen parent edits pass before the first different recipient is used. In both runs the addressing rule enumerates the proper descendants holding 3. The actual set is a singleton. The spare role chosen at this read is 0 in both runs. Exchanging sites 17 and 18 carries the entire 47-frame nested suffix of one execution exactly to that of the other. The distinction persists at return. This stores an earlier allocation of roles. A claim about ownership of an original unit would require another observable.

All 30 one-incidence toggles of the six-by-five input were tried with the same target and caller. The stock verifier accepted 19 variants and rejected 11. All 19 shared at least one future parent edge with the reference. Eight gave a different later descendant response. Twelve of the 19 started with identical tips across arms, and the displayed variant was the only one of those twelve to give a different response. We then re-encoded both complete preparations and their targets in all 120 label orders. All pairs verified. Of the 72 pairs that retained equal initial tips between arms, four sent the common physical label-3 cut to opposite tips. Thus the native read of a given occupied tip is unambiguous here, while production of the upstream distinction remains sensitive to label priority. [Full census](matched.json) · [Detailed trajectories and order control](witness.json)

## Three distinguishable histories from one full initial state

The stock v16.53 four-child lift also allows a controlled test with an identical full initial state. One child has two leaves L and R, holding a and b. Its own row holds {a,b,c}. The other three child rows hold the full palette. Delete and restore one role at the focal child, then delete c in every history. These parent paths are supplied explicitly to the original lift.

| Early role deleted and restored | Leaves just before the common cut | Actual response to deleting c |
|---|---|---|
| a | c, b | L gains a and loses c |
| b | a, c | R gains b and loses c |
| c | a, b | No descendant edit |

Removing an occupied role forces clearance to the sole spare. Restoring the parent label leaves the new leaf holding in place. At the common cut the unchanged helper reads that holding. This realizes all three responses with history written and read in the same call. The control for c undergoes two parent edits as well and leaves no descendant record. After the common cut all three full states coincide. All 864 paths over 24 parent orders, two leaf orders, six palette priorities and three early roles gave the predicted physical actions. The independent primitive and coordinate checker reported zero rank excursion at every step. This is a demonstration of a sufficient native record in a supplied geometry. It does not make a direct preparation of the same fine holdings distinguishable from a history that produced them. [Controlled paths](results.json)

## Reachability and the effect of repetition

Let there be h distinct occupied roles, one at each of h named tips, and one spare at the parent. Encode a state by the h tip roles followed by the spare. A deletion and restoration of x exchanges its tip with the spare slot if x is occupied; if x is already spare the state stays fixed. This follows from the clearance and immediate parent-addition branches of the original lift. In particular a parent addition alone writes no tip. The marked one-addition M4 histories therefore cannot acquire different tip records by passing just their additions through this rule from identical tips, even if an adapter were supplied.

At any state these excursions can exchange the spare position with any tip position. They reach every one of the (h+1)! assignments. Every pair of different assignments can be distinguished by the response to a common cut of a label whose position differs. For a single fixed query the h possible tip addresses and the no-clearance case give exactly h+1 possible recipient outcomes. At fixed spare s, excursions on a,b,s successively transpose a and b while returning the spare to s. Such words generate all h! permutations of the tips at fixed spare. Repeating the same transposition word twice restores the original full state. A single fixed-role excursion is idempotent globally; only words whose spare returns to its starting value are being asserted to act as permutations on that fixed-spare set.

For h = 2, 3 and 4 the stock lift reached 6, 24 and 120 assignments. It passed all 714 common-cut checks across these states and the independent frame tests. These are finite cycles on already supplied tips. They establish neither a new level of geometry nor a scale-invariant limit.

## Archive controls and remaining physical question

Replaying all 96 nested and 2,507 leaf-only normalizations reproduced their recorded v16.53 paths exactly. All four mechanism controls reproduced their archived records. Among the 73 calls of the four-child lift having a child with descendants, none revisited an entire parent table with different descendants inside one invocation. The four registered v16.54 M9 inputs were then regenerated from their prescribed catalogue and passed the stock full-record verifier. In all four, one later deletion found a different tip occupancy after its individual parent row returned. None met that comparison for the entire parent table within the same run. These four results are producer/verifier reruns; we did not byte-compare them to the v16.54 campaign shards. The matched complete-call comparison above changes the initial preparation and compares two whole paths. [Registered M9 replay](m9.json)

The next derivation concerns who initiates the parent cut and why that role is selected. M9 supplies its guard geometry and builds the parent word from a specified target and ordering. The downstream worker now gives an actual reference test for any proposed upstream derivation: recover the stored distinction and its addressed read while removing the prescribed parent schedule or deriving it from independently justified data.

## Reproduction

Use a repository checkout containing commit `f6d4d792aa6ec1d7c058eeb21fa3a4de267dacb8`, since M9 verifies its inherited code with `git show`. Run from the repository root. The checks pin source and certificate blob IDs. The primary registrations preceded execution; the permutation-word characterization, the 120 label-order controls, and the exact comparison of full nested suffixes are follow-ups.

```sh
d=ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/clearance_return_memory
v=ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary
python "$d/check.py" "$v" > /tmp/clearance-results.json && cmp "$d/results.json" /tmp/clearance-results.json
python "$d/m9.py" "$PWD" > /tmp/clearance-m9.json && cmp "$d/m9.json" /tmp/clearance-m9.json
python "$d/matched_calls.py" "$PWD" > /tmp/clearance-matched.json && cmp "$d/matched.json" /tmp/clearance-matched.json
python "$d/witness.py" "$PWD" > /tmp/clearance-witness.json && cmp "$d/witness.json" /tmp/clearance-witness.json
```
