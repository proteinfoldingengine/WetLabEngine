# Six sites can make the first move toward the same receiver state

At a particular 24-site state, two archived shortest routes begin by adding label 6 at different sites. We removed the restriction to archived moves and asked which first changes could still reach their common state in 29 edits. The native membership and cover rules allow exactly six. All six **gain label 6**. The recipient can be any of the four tips of U, or the root of V or R. Each choice has a complete 29-edit witness.

This is an exact conditional result about a pair of observed boundary states in the marked presentation. It isolates a distinction relevant to the Genesis Pin question. The shortest-path requirement and the native rules jointly fix the label and direction of the first interaction. They leave six possible destinations. The experiment supplies the boundary states and retains the original call's cover target. Deriving that destination state or the criterion of shortest length from the initial holdings remains open.

## First-move proof

The two executions start from identical holdings and first rejoin after 29 primitive edits. Direct comparison of the two membership tables gives a Hamming distance of 29. Each edit toggles one site/label bit, so any shortest route must change each of the 29 differing bits exactly once. This gives a complete list of candidate first edits without using either archived ordering.

For each candidate we changed its bit and checked that all sites remain nonempty, children hold subsets of their parent's labels, the top holds all labels, and the sum of absolute cover deviations from the retained target is at most one. Of the 29 candidates, 23 fail this immediate test. For each of the six survivors we moved its bit to the front of the first archived word and checked all 29 intermediate states. Every such word reaches the fixed reunion. These upper and lower bounds agree. No search budget was needed. The independent verifier repeats the 29 first-state tests and checks every positive path. [Complete native paths](results/native.json)

| First recipient | Admissible next edit | Certified total length |
|---|---|---:|
| U.0, U.1, U.2, or U.3 | Gain label 6 at the chosen tip | 29 edits for each choice |
| V or R | Gain label 6 at the chosen root | 29 edits for each choice |

The local membership tables explain the count. At the fork U holds both 0 and 6. Its four tips hold only 0. V and R and their eight tips also hold only 0. At the reunion all 15 of these sites hold only 6. Thus 15 differences remove label 0 and 14 add label 6. Removing 0 immediately would empty a tip, empty a branch root, or remove a label still held by U's children. Eight candidate gains are at tips whose parent V or R has yet to acquire 6. The six other gains pass both the membership and cover tests. Membership alone therefore gives the same first-edit upper bound for these particular boundary states.

The original fork chose between U.0 and V. Both edits can legally occur in immediate succession in either order, followed by a verified completion. This gives a four-edge square in the native state graph. The recorded shortest-route graph lacks this square. Its two actual 40-edit paths have no common state at matching depths 1 through 28, meet at depth 29, and share the last 11 edits. The two 29-edit prefixes are permutations of the same 29 distinct signed changes. The computation publishes a provenance reference for all 58 recorded edges before reunion. The shorter two-step comparison and the full paths use the same fixed presentation and target. [Archived fork and paths](results/marked.json)

### Removing the endpoint

A [follow-up control](https://github.com/proteinfoldingengine/WetLabEngine/pull/189#issuecomment-7264633164) was recorded after this inspection and before evaluating unrestricted edits. We kept exactly the same initial holdings and retained cover target, removed the destination and minimum-length requirement, and tested every one of the 168 possible one-bit changes. **28 first edits across 13 sites are admissible. All seven labels occur.** This shows precisely where the six-recipient result depends on the boundary condition. The control tests immediate admissibility without a required completion.

| Physical label | Admitted gains | Admitted losses |
|---|---:|---:|
| 0 | 2 | 0 |
| 1 | 4 | 0 |
| 2 | 4 | 0 |
| 3 | 3 | 0 |
| 4 | 3 | 0 |
| 5 | 2 | 0 |
| 6 | 9 | 1 |

## How much history identifies the original next move?

We used all 3,395 distinct archived calls in PR #188, retaining every indexed position and including STOP as an output. Each observation contains the current holdings and up to h previous site/label toggles since the call began. Given the current bit and a toggle, its direction can be recovered. When fewer than h edits have occurred, the beginning of the call is visible. We repeated the comparison with the target additionally visible. Targets are the cover profiles measured at invocation, carried across the call.

| Archived presentation | Calls | Indexed positions | Least h with holdings | Least h with holdings and target |
|---|---:|---:|---:|---:|
| Baseline | 1,552 | 182,025 | 24 | 1 |
| Marked | 1,843 | 286,161 | 33 | 4 |

Each bound has two parts. Direct grouping of every position gives a single next action per observable key at the stated h. Two explicit positions agree on the preceding h−1 toggles and holdings but require different next edits, with equal targets in the target-visible test. Shorter windows therefore fail as well. The producer finds a longest common prefix in lexically sorted reversed histories. The verifier reads the original holdings paths and groups their forward suffixes directly. The bound describes this window of observations and these calls. Other memory representations can have different sizes.

At the marked lower-bound witness with the target hidden, plan 1835 at position 32 and plan 1834 at position 176 share the same holdings and last 32 toggles. One next adds label 0 at B and the other adds label 5 there. When the target is included, a different marked pair agrees through three previous toggles and requires a gain at U.1 or a gain at H. The beginning-of-call convention matters, particularly for a witness at position 3. A receiver with no access to call boundaries has a different observation model.

| Zero-history observation | Baseline conflicting keys / distinct keys | Marked conflicting keys / distinct keys |
|---|---:|---:|
| Holdings | 1,752 / 41,225 | 2,025 / 54,271 |
| Holdings and target | 1,632 / 41,545 | 1,825 / 54,707 |

## Reaching the endpoint with a different execution rule

For each presentation and each fixed target, take the directed union of every archived primitive edge in calls with that target. All states reach the same verified canonical endpoint within their target group. Let d(s) be the shortest directed distance to it. At each nonterminal state admit every recorded successor v with d(v) = d(s) − 1. At the endpoint stop. This gives a rule using the current state and the fixed target once the graph is available. Distances decrease at each step, proving termination regardless of choices at a tie. Individual edges have been replayed under the inherited state and cover rules. A newly assembled route may differ from the stock procedure.

| Finite directed graph measure | Baseline | Marked |
|---|---:|---:|
| Target groups | 30 | 34 |
| State–target pairs, including goals | 41,545 | 54,707 |
| Distinct directed edges counted within target | 43,336 | 56,629 |
| Nonterminal state–target pairs with one shortest next move | 41,515 | 54,672 |
| Nonterminal state–target pairs with two or more | 0 | 1 |
| Archived starts with a unique full shortest route | 1,552 / 1,552 | 1,841 / 1,843 |
| Starts with a shorter route than the original call | 1,010 | 1,667 |
| Holdings seen with multiple full endpoints when target is hidden | 320 | 436 |

The marked fork affects plans 1834 and 1836. It is the only branching shortest state in either recorded graph. Restricting moves to those the archive happened to execute can make selection appear more specific than the native rules require. In the matched fork example the recorded graph supplies two first moves, and the complete shortest-path test under the native rules admits six. None of the counts estimates a probability over schedules or physical systems.

## Verification record

The parent is PR #188 at `afde916d`. The [primary protocol](PLAN.md) was frozen at `0aa5b425` before either census. After the producer found the single fork, the [fork comparison](FORK_PLAN.md) was frozen at `1c3c28c6` before following its two paths. After inspecting those paths, the [native comparison](NATIVE_PLAN.md) was frozen at `a747ed02` before testing any reordered path. Each supplement states what was already known.

The verifier replays the parent's complete plan dictionaries and checks the original legal paths and endpoints, tests the lower- and upper-bound memory certificates, rebuilds every directed edge, solves the shortest-distance equations independently, and checks the published graph hashes. The verifier rejects a deliberately insufficient memory window, a false next edit, and a wrong distance in both presentations. An additional control assigns a native completion the wrong first edit and is rejected. [Replay instructions](README.md)
