# A receiver can observe the same complete history whether a source loss occurred or not

In the 24-site tree of PR #187, we found two executions from the same initial holdings. The named source loss occurs at the first edit of one execution and never occurs in the other. Both executions take 154 elementary edits. All 20 edits visible at receivers A and B agree in site, label, direction and absolute step number. At completion all 24 sites have identical holdings. An observer given the entire exterior history, total duration in elementary edits, and full final state cannot distinguish these two source histories.

The two executions use different interruption schedules. PR #187's result still applies when the normalizer runs to completion in the two specified orders. The new test asks what the record identifies when one allows a call to be interrupted and its target to be measured again.

## Definitions and scope

The source event is deletion of label 2 at R that raises the cover at H from one to two. Each transition was checked using this definition along the whole joined path, including the initial loss in the cut arm. “Exterior” includes A, B and all five of their tips, with edits from both branches kept in their actual order. The only remaining site outside H is the top root G, whose holdings stay fixed. The extra clock control exposes each exterior edit's position in the entire primitive path and its total length. These indices describe the archived computation.

The baseline and marked presentations are precisely the archived ones in #187. The baseline has outer order H,A,B and palette 0 through 6. The marked presentation has outer order A,H,B and palette 5,6,0,1,2,3,4. Each includes the uncut and cut-first arm.

We inspected every indexed frame, including endpoints and repeated states. At each we compared continuing the saved call, restarting with a freshly measured cover profile, and taking any one legal atomic loss before restarting. The candidate loss and every subsequent stock path were verified. A restart, its placement, and access to the profile are experimental inputs. We supply no probability model for choosing among them.

## The 154-edit witness

| History | Before the single interruption | Additional loss and restart | Named source event | Exterior observation |
|---|---|---|---|---|
| Source absent | Run 37 edits of the original uncut call | Delete label 2 at U.3, then normalize from the new state | Absent throughout | 20 matching edits in 154 steps |
| Source present | Take the source loss, then run 48 edits of the cut-arm call | Delete label 3 at H, then normalize from the new state | Present at step 1 | 20 matching edits in 154 steps |

The starts and final membership tables were compared element by element. The clocks in this test observe exterior edits and total length. An observer given internal operations or restart markers has additional information. The two full paths, source-event indices, case identifiers, and decoded exterior edits are in [the baseline witness](results/baseline_exterior.json.gz), under `clocked`. The shortest pair for the clocked observation also happens to share its full endpoint. We found it by the prospectively frozen criterion of minimum combined length followed by lexical case IDs.

Across both presentations, the full final state alone was also ambiguous. The shortest baseline endpoint-only witness takes 130 versus 154 edits; the shortest marked witness takes 168 versus 202. Both are saved separately.

| Observation | Baseline, ambiguous / distinct observations | Marked, ambiguous / distinct observations |
|---|---:|---:|
| Entire final membership table | 3 / 16 | 2 / 21 |
| Entire ordered exterior edit stream | 2 / 60 | 2 / 29 |
| Exterior stream with absolute indices and total duration | 13 / 195 | 0 / 373 |

Each count groups the completed, indexed corpus for that presentation by exact equality. Refining an observation can split one ambiguous group into multiple smaller ambiguous groups. The marked clock distinguished the truth values within this finite test. The baseline counterexample is sufficient to rule out a universally correct decoder on this execution family even with the clock and full final state.

## Separating interruption from loss

| Presentation and initial arm | Indexed frames | Admitted added-loss cases | Overlap changed versus the same-frame no-loss restart |
|---|---:|---:|---:|
| Baseline, uncut | 131 | 1,270 | 11 |
| Baseline, cut first | 110 | 283 | 10 |
| Marked, uncut | 175 | 1,448 | 7 |
| Marked, cut first | 158 | 420 | 17 |

There were 574 frame controls and 3,421 additional-loss cases. Only 45 added losses changed the A–B overlap relative to their matched restart. Restarting alone could change the overlap. In the baseline uncut arm nine no-additional-loss restarts ended with disjoint A and B without the named positive source event anywhere. Its added-loss arm contained another 13 such cases. In the marked uncut arm all five disjoint added-loss cases did contain the named event. The complete cross-tables, including cases ending with two shared labels, are in [the audit](results/audit.json).

At 290 positions the next stock edit was itself exactly one of the admitted atomic deletions. Continuing the existing call and restarting from the identical post-deletion state then share the entire physical prefix. The freshly measured target differed from the original target in 204 of these comparisons. The final A–B overlap differed in 117.

The earliest baseline uncut example is edit 112, deletion of label 6 at A.0. Continuing reaches one shared label. A fresh call from exactly the same memberships reaches zero. The whole measured profile differs from the stored target only at A, where the current cover is one and the stored target is two. The edit itself is trigger-negative. This isolates the information carried by the active call from the changes to the membership table. The archived normalizer realizes a canonical state for its target profile. A restarted call can preserve a temporary excursion as its target.

## Repeated interruption

Each proposed policy was started separately from each registered arm. The edit counts below start at that arm's supplied state.

| Policy | Baseline uncut | Baseline cut | Marked uncut | Marked cut |
|---|---|---|---|---|
| Restart at every profile deviation | 476 edits, overlap 1 | 106 edits, overlap 0 | 503 edits, overlap 1 | 135 edits, overlap 1 |
| Restart after every positive deletion | cycle of 22 edits | cycle of 10 edits | cycle of 22 edits | cycle of 10 edits |
| Restart after a positive deletion only when off target | 130 edits, overlap 1 | 109 edits, overlap 0 | 174 edits, overlap 1 | 157 edits, overlap 0 |

The last policy issued no restart in these four calls. The middle policy returned to an identical restart state in every run. With the presentation and policy fixed, determinism proves repetition from that point; no finite cutoff was used to infer a cycle. For example, in the baseline uncut run the state at edit 37 recurs at edit 59. The fresh call's first edit acts on U.1 and label 1. Continuing that same call past the returning state instead acts on U.3 and label 3. An executor that sees only the membership table cannot choose both of those particular next edits deterministically. This observation concerns the archived execution, not every possible information-driven rule.

## Scientific record

The [primary plan](PLAN.md) was committed and read back on GitHub before executing the interruption census. After inspecting preliminary overlap counts, we froze [the complete-endpoint test](IDENTIFIABILITY_PLAN.md) before grouping full states. We then froze [the exterior-history test](REMOTE_HISTORY_PLAN.md) after inspecting endpoint collisions and before comparing exterior words. The supplements use the same generated census and explicitly disclose what was already known.

The two presentations generated 3,395 distinct stock calls in total. Every one completed and passed the archived path verifier. An independently written audit reconstructs all indexed legal losses from tree ancestry and site coverage, checks every decoded single-bit step and cover excursion, computes the canonical endpoints and overlaps, replays event labels and diagnostic stopping decisions, and verifies both sides of each saved collision. Six deliberate input corruptions per presentation were rejected. This is computational cross-checking within the project. Independent scientific review remains open.

The cases establish a finite observability obstruction. A terminal overlap alone can lose its earlier interpretation when the target is remeasured, and even the much richer exterior record can be identical across opposite histories. Deriving which execution context should persist, when a call should restart, and what information a physical receiver could actually access remains open.
