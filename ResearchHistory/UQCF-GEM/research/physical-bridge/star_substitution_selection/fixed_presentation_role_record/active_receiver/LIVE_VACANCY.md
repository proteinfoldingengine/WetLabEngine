# A live vacancy relays a source loss, and custody can force the receiver's first-loss record

In the archived v16.54 degree-two worker, two exterior preparations leave receiver A with exactly the same starting holdings and the same target. When A first loses role 1, it must hold **{0,3} in one preparation and {0,2} in the other**. This holds on every capacity-legal path to the target that preserves roles held at both endpoints of each row. The unchanged worker itself satisfies this preservation rule. A can therefore distinguish the two cases at its first local loss by whether it has already reached its target. This read requires neither a global frame number nor an ordering of the other rows.

A separate pair shows an executed exterior loss freeing the only spare role before A receives that role. The worker reads live column occupancy. It takes no supplied edge list, receiver address or buffer parameter. All four calls belong to the original three-row, four-role degree-two generator. In every case the **complete primitive trajectory**, mapped back to physical sites and roles, agrees across all 144 presentations. The two experiments establish different guarantees, as the legal controls below show.

The capacity, endpoint, row floors, dispatched worker and exterior preparation are supplied. The positive claims are about this finite holding system. The archive returns the path and its transfer events. A physical observer or a provenance-bound faithful state reading those events has not been identified. The reviews on Track B specifically leave the association between these combinatorial objects and a physical P1 state open. [Review on the quotient premise](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7403446254) · [Review on the missing state association](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7406632812)

## The forced receiver record

In the tables below 01 means the set {0,1}. Each role may be held in at most two rows. Each row must retain at least its initial number of roles. A primitive edit changes one incidence. Both examples have seven initial incidences and a total capacity of eight.

| Preparation | A | B | C | A immediately after its first loss of 1 |
|---|---|---|---|---|
| I | 01 | 23 | 012 | 03 |
| II | 01 | 13 | 023 | 02 |
| Common target | 02 | 13 | 012 | |

In I, A keeps 0 and C keeps 0,1,2. Until A releases 1, roles 0 and 1 each occupy their two available places. B, which holds 2 and 3 at its floor, can gain neither 0 nor 1. B therefore cannot release 2. With both B and C holding 2, the only extra role A can hold when it first releases 1 is 3.

In II, B keeps 1 and 3. Until A releases 1, there is no space for another 1. C already has 0,2,3 at its floor and would need to gain 1 before it could release anything. B and C therefore both keep 3 through the first loss at A. The two roles A can hold just after that loss are precisely 0 and 2. Both proofs allow arbitrary intervening edits consistent with their premises. Every path reaching the target must eventually lose 1 at A.

We checked the proofs by enumerating all reachable pre-loss tables and every legal exit from them. All transitions are reversible as holding-table transitions, so a reachable exit can extend to the specified endpoint in the protected component. Each protected arm has three pre-loss tables and one first-loss exit. Without protection, both arms have 42 pre-loss tables and nine exit edges, allowing exactly the same three receiver records, 02, 03 and 23. The first-loss distinction thus has an explicit failed control. In the stock paths the first loss occurs at edit 2 in both arms and the runs take six and four edits to reach the identical target.

The preservation premise follows directly from the worker and also has a custody interpretation.

- The worker pairs initial surpluses with deficits. Direct transfers only remove their surplus. A buffered cycle additionally removes a temporary role that was absent at its chosen pivot. Induction over transfers shows **no initially held endpoint-common role is ever dropped**. All 113,028 stock records were checked for this property.
- Under the previously used bookkeeping in which gains are empty and losses carry a row's original units to a fixed outer root, protecting these incidences is equivalent to keeping their originals at their starting owners at return. A released original cannot come back down. The combinatorial proof uses the membership restriction. Interpreting it as provenance requires that accounting rule.

Subset tests give the unique minimal sets of protected incidences for the two exact receiver records. In I these are A0 and C0,C1,C2. In II they are B1 and B3. As an intervention from I with A and the target fixed, no replacement in just one exterior row forces the opposite record. There are three admissible two-incidence exterior changes and each still permits 03. The four changed incidences from I to II attain a disjoint first-loss record. This lower bound is specific to that starting table, its fixed target and this receiver test.

## A source loss is consumed on the live table

A second registered pair makes the operational dependency explicit. Write x=0, y=1, z=2, w=3. The inputs are

| Preparation | Receiver A | Exterior B | Source C |
|---|---|---|---|
| Early source loss | xw | yz | xyz |
| Late source loss | xw | zw | xyz |
| Common target | yw | xz | xyw |

Each changed row has one surplus and one deficit. The worker infers its pending replacements from the two tables. In the early arm, w is the only available role. Only C wants it. C gains w, then loses z. Immediately before the loss z occupied two slots. Immediately after, it occupies one. At that point A wants y and B wants x, but both roles are full. The worker reads current occupancy, finds z as the only available buffer, and follows the two-row cycle. B already holds z, so only A can receive it. The next primitive edit is A gaining z. After the cycle, A holds its prescribed y and has erased z. In the late arm the only initial vacancy is y, so A can move directly; B and then C follow. A never holds z.

This is a genuine live dependency within a single call. The source loss changes the precise capacity predicate tested at the next iteration. The worker subsequently executes the stored cycle and pivot to clear the buffer. It does not read an archived receipt to launch that cycle or a new source command. The two calls take eight and six primitive edits. Their identical final holdings alone do not retain a receiver difference. The returned path and event list distinguish them. [Archived implementation](../../../../../demos/v16.54-parent-support-connectivity/mechanisms.py#L38) · [Verifier](../../../../../demos/v16.54-parent-support-connectivity/verifier.py#L761)

In the early arm the stock route is one of four shortest legal routes, all eight edits long. One alternative lets B borrow w. Two others let C lend an originally held x or y. Two shortest routes preserve all endpoint-common originals, and only the stock one among those two temporarily gives A the z. In the late arm the six-edit route is the unique shortest one. More generally, in the early arm, before A can first lose x or B can first lose y, either A must gain z, B must gain w, or C must lose x or y. Otherwise x and y remain full and neither A nor B can free one at its floor. This explains the distinction between a source loss actually read by the stock worker and a source loss logically necessary under all protected routes.

## Bound for an arbitrary number of rows and roles

Fix two feasible finite endpoint tables with equal widths row by row, a column capacity of two, and any role w initially held in fewer than two rows. There exists a legal path between the endpoints preserving all their common incidences and using **only w** for gains absent from both endpoints of their row. Thus a previously full role can become a genuine live buffer in the stock execution, but its temporary acquisition at a specified receiver cannot be compulsory from these endpoint, floor, capacity and custody premises alone. When two distinct roles are initially slack, any specified off-endpoint temporary role can be avoided.

Pair surplus and deficit roles in each row and view each pair x→y as a directed edge labeled by its row. Process simple directed cycles first. Completing any such cycle restores every column's entry occupancy. At the beginning of each cycle w is therefore still slack.

1. If w is a vertex of the cycle, execute the edge into w first. Its removal frees the role required by its predecessor. Traverse the cycle backwards, gaining each destination before releasing its source.
2. If w is outside the cycle, one of the cycle rows lacks it. Indeed w occupies at most one row, while consecutive edges at any cycle vertex have different row labels. A given row cannot both lack that vertex as a deficit and hold it as a surplus. Use w at a row that lacks it, run the remaining edges backwards and replace w by the deferred destination. Pending surplus and deficit roles remain distinct within each row even if that row appears more than once in the cycle. A w temporarily borrowed for a future deficit is removed before that deficit is processed.
3. Removing one completed cycle at a time eventually leaves an acyclic directed graph. While pending edges remain, some edge has a destination below capacity. Otherwise every destination is full, and endpoint feasibility implies its remaining indegree is no greater than its remaining outdegree. Summing shows the nonempty residual graph is balanced and contains a directed cycle, a contradiction. Execute a free edge directly and repeat.

Every primitive addition fits within the column capacity. The immediately following removal restores the row's width. Common incidences survive, and each completed operation removes a pending edge or a cycle. This is an existence construction for comparison paths, independently checked over **255,000** choices of endpoint pair and initially slack role, covering **1,418,408** primitive edits. It does not replace the archived worker. [Construction and primitive check](vacancy_buffer.py) · [Output](vacancy_buffer.json)

## Exhaustive limits of the original finite domain

We regenerated all 113,028 labeled input pairs in the original three-row, four-role degree-two generator and ran its full record verifier. The following are finite-domain results.

| Test | Result |
|---|---:|
| Physical input classes under row and role permutations | 869 |
| Classes whose entire stock physical path commutes with every presentation | 249 (31,662 labeled inputs) |
| Endpoint-absent row/role tests over all endpoint pairs | 469,332 |
| Specific temporary incidence unavoidable on all bare legal routes | 0 |
| Specific temporary incidence unavoidable when endpoint-common holdings are protected | 432 (three input-and-mark classes) |
| Of those compulsory incidences, number gained at the very first stock edit | 432 |

The legal-path census includes tables above their row floors and every legal primitive toggle, with no path-length cutoff. In every one of the 384 width-profile/held-incidence combinations, all compatible initial floor tables communicate while the single incidence is kept. Consequently bare legality cannot force different first-loss exit sets merely by changing the exterior preparation at the same widths, receiver role and target in this domain.

For a separate provenance test we grouped observations by the complete current holding table and common target, retaining whether the worker was inside an event or at its boundary. The 31,662 fully presentation-equivariant inputs yielded 50,748 distinct nonterminal keys and no competing next primitive edit. The full corpus yielded 194,961 keys, 432 with competing successors. All 432 had competing intra-event successors. The event-boundary successor was unique wherever observed. This result gives no same-live-holdings history fork in the fully equivariant subfamily. It does not show that the code is memoryless or that larger domains have the same behavior. [Census code](vacancy_space.py) · [Counts and three representatives](vacancy_census.json)

## Reproduce and review scope

The concrete relays are historical-generator inputs. They do not change a producer or verifier. The new programs independently enumerate the comparison paths and proposed invariants. Roles, rows, immutable file bindings and numerical outputs are all specified. Run these checks with Python 3 from the repository root.

```sh
d=ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver
out=$(mktemp -d)
python -B "$d/live_vacancy.py" > "$out/pair.json" && cmp "$out/pair.json" "$d/live_vacancy.json" &&
python -B "$d/vacancy_space.py" > "$out/census.json" && cmp "$out/census.json" "$d/vacancy_census.json" &&
python -B "$d/vacancy_buffer.py" > "$out/buffer.json" && cmp "$out/buffer.json" "$d/vacancy_buffer.json"
```

[Original live-relay and history-fork registration](LIVE_VACANCY_PLAN.md) · [Shortest-path and custody registration](VACANCY_LEGAL_PLAN.md) · [Forced-site registration](VACANCY_FORCED_SITE_PLAN.md) · [First-loss registration after finding the three protected classes](VACANCY_RECEIVER_CUT_PLAN.md) · [Arbitrary-size buffer bound registered after the finite observation](VACANCY_BUFFER_BOUND_PLAN.md) · [Concrete replays](live_vacancy.py) · [Recorded paths and original-protection controls](live_vacancy.json)

The earlier #228 guard worker failed the exterior reindexing test. The M2 worker passes the full primitive-path test on the exhibited inputs, uses a live capacity change in one pair, and gives an exact all-protected-path receiver record in another. The supplied endpoint and dispatch remain the upstream physical questions. Neither experiment supplies a physical derivation of those inputs or a native consumer on indistinguishable live holdings.
