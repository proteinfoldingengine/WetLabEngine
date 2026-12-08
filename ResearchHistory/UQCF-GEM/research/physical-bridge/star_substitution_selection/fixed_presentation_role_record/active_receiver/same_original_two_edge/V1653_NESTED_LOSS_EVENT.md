# Does the rank disagreement trigger the leaf write?

The archived v16.53 nested crossover gives two different answers to prediction and intervention. In the stock runs, an outstanding outer rank deficit together with a just-completed role loss at Q identifies the next gain's site and role exactly. In 70 matched interventions, resolving that deficit before the same live call resumed preserved the leaf gain every time. The original writer already held the two roles and the destination in its calling frame.

[Registered stock and ambiguity tests](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7468934511) · [Registered intervention](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7468962769) · [Executable](v1653_nested_loss_event.py) · [Machine results](v1653_nested_loss_event.json)

## Every prefix of the factory preparations

Family E has a binary outer parent, a four-child subtree rooted at Q (site 1), and a receiving leaf (site 6). The outer target rank is 2. Rank 1 means that the two children share a role. We ran the original full normalize from all six factory preparations for each archived (inner rank, palette size) pair, with every permutation of its role order. The independent archive verifier checked every primitive edit and canonical endpoint. Each prefix with a successor supplies one observation, including the initial state. The event to predict is a gain at the leaf on the very next edit while the outer parent currently has rank 1. It excludes routine leaf gains at exact outer rank. For the joint predictor the proposed role is the role just lost at the root of Q and the site is Q's unique sibling. No next-edit data enter this predictor.

| Condition at the prefix | Correct event calls | False alarms | Missed events |
|---|---:|---:|---:|
| Outer rank is 1 | 1,146 | 5,136 | 0 |
| Outer rank just fell from 2 to 1 | 0 | 1,146 | 1,146 |
| Last edit was a loss at Q's root | 1,146 | 624 | 0 |
| Outer rank is 1 and the last edit was a loss at Q's root | 1,146 | 0 | 0 |

All 1,146 joint predictions gave the correct gained role. There were 25,212 eligible prefixes in 1,044 complete calls. The four (inner rank, palette size) cells yielded 36, 102, 216 and 792 events, respectively for (2,3), (2,4), (3,4) and (3,5). The counts describe deterministic replays of related presentations. An observer applying this rule has access to the last labeled change at the sibling.

## Changing the condition before the original writer acts

Start from the constructed preparations below. At the return boundary of the actual Q replacement, Q shares role 0 with the leaf. Choose a spare role z absent from both children and distinct from the role x just lost. Keep the original caller and leaf in place. Compare three continuations.

- Untouched. Resume the original call immediately.
- Resolved. Use the original subtree replacement to copy Q's role 0 onto z and clear 0 in Q. The outer rank returns to 2 and the inner rank is 3.
- Sham. Copy precisely the same Q footprint onto z and clear z again. This visits exactly the same sites in the same order and takes exactly the same number of primitive edits. The outer rank remains 1 at resumption and the inner rank is 3.

At readout, all three arms have the identical leaf row {0}. The unaltered outer `cross` calls its own `replace` and then the original `replace_role` on the leaf. In all arms the first leaf edit is gain x. We scored every ordered choice of x and a distinct spare for k = 5, 7 and 11, giving 2, 12 and 56 matched triples. The verifier's profile routine checks admissibility at every state through readout, including parent containment, nonempty rows and the one-unit rank budget. The verified outcome is the first leaf gain. Subsequent normalization after the intervention falls outside this test.

For example, k = 5, x = 1, z = 2. Immediately before the leaf writes, the full masks are (79,1,1,19,35) in untreated and sham, and (65,1,15,19,35) in resolved. Both inserted paths visit sites (1,2,3,3,2,1). Site 6 then gains role 1 in all three. As the intervention is on a live crossover after it has begun, this establishes that an outstanding deficit is unnecessary for this next write. Source inspection supplies the complementary timing fact. The outer sorting loop selects a swap from its ordered role list, `cross` binds x and the leaf role before editing Q, and both `replace` calls use that frame. The parent rank does not select the cross or activate its second call. This control leaves open how a different native operation could use disagreement to initiate its own repair.

## How much information is missing at the receiver?

In the same rank-three interior, any k ≥ 4 admits a single fixed presentation with k−3 distinct possible next leaf gains at exactly the same complete post-Q state. The full clocked leaf and outer-root membership histories and both rank histories can also be kept identical. To construct it, take the fixed order 0 through k−1. Give the leaf role 0 and give Q its locally canonical three-role subtree using ordered labels (x,k−2,k−1), once for each x in 1 through k−3. Give the outer root all roles. These are supplied admissible preparations, generally outside the six factory starts.

The child normalization sees the same restricted three-role input in each case and returns to the same local canonical arrangement. Its labeled embedding varies only in x. After the children normalize, the disjoint transport sees the list (x,k−2,k−1,0). Its first requested role is 0, so it crosses the first Q slot with the leaf. Copying the fixed x footprint onto 0 and erasing x at Q leaves exactly the same raw masks in every case. Role x is then present only at the common outer root, just like every other unused role. The leaf has never changed. Relabeling x between these preparations preserves the primitive step count and the ranks at every earlier step because the restricted Q calls are identical and the first outer swap has the same footprint. The next leaf gain is the saved x. All k−3 roles outside the common Q row are realized, saturating the upper bound for this particular crossover, which returns a role absent from the post-copy Q.

For zero-error prediction with this common accessible history, an additional message needs at least k−3 distinguishable values, or ceil(log2(k−3)) fixed-length bits. Naming the lost role among these alternatives attains that bound on the constructed family. This is a requirement on a record or communication channel if one wants to reproduce these actions. The calculation does not supply that channel. The executable checks k = 4, 5, 6, 7, 11, 19 and 35. At k = 35 it verifies 32 different next gains, a common paused state at primitive step 16, identical labeled leaf/root and rank histories, and a common final state.

The [latest independent paired review](V1653_RECEIVER_HISTORY_BLIND_PAIR_REVIEW.md) already established a two-role ambiguity with identical edit counts and a common complete history of the leaf-held role. Our construction extends the number of alternatives. The replay also checks each full prefix against a fixed swap of the two outgoing labels and verifies equality of the entire column of the leaf-held role at each step. The alternative next gains have the same unlabeled geometry. The bound concerns reproduction of their named roles.

## Scope and replay

The stock archive, static tree, rank targets, role palette, presentation, initial preparation and live crossover are supplied. The last labeled loss is available to an observer of Q. The stock leaf has no new event input in this experiment. The sham and resolved arms are controlled interventions, not archived spontaneous trajectories. The P1 question of an inherited receiver-owned record and disagreement-triggered execution remains open.

Run `python3 v1653_nested_loss_event.py` from this directory in the repository. The script checks the five original Git blobs before importing them. Two local executions with different Python hash seeds produced identical JSON. For earlier control and review details see the [nested restoration](V1653_NESTED_RANK_RESTORATION_REVIEW.md) and [matched erased state](V1653_NESTED_REPAIR_ERASURE_REVIEW.md) receipts.
