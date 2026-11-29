# When the holdings settle a receiver change, and when they leave a genuine choice

The 17-site P1 fork has two outcomes for continued operation. There is a route to a stable receiver record and an admissible cycle that never delivers it. We verified both on the same complete information and every compatible tree. In a separate three-site input, the archived workers admit just one state-changing first command, and it writes to the other leaf. In a larger family, a change at one source tip determines a stable relation between two untouched receivers even when both withdrawal and normalization can be called in any order. These statements have different operation sets and different persistence guarantees.

## The P1 fork

Continue the [reconstructed-tree experiment](COPY_WITHOUT_A_CHOSEN_TREE.md) from the fully pruned table. Allow the previous name-independent copies and also name-independent withdrawals. A withdrawal can be a set of archived atomic losses when every order is legal on every then-compatible tree. Explore every union of complete renaming orbits. For this table every admitted loss preserves the measured cover targets. The raw single losses were separately checked through the archived producer and verifier on both trees. The graph below lists every nonidle transition under the two pure move families. Each row identifies the deepest holders of label 1.

| State | Copy successor | Withdrawal successor | W holds 1 |
|---|---|---|---|
| Root alone | P1 | — | No |
| P1 | Both branches | Root alone | No |
| Both branches | Both tips | P1 | No |
| Both tips | — | — | Yes |

At P1 the sole raw loss removes 1 from P1. Its archived trigger is false and the parent cover rank stays unchanged. The forward batch gives 1 to H and P2. Both candidate actions individually respect all current renamings. Their combined effect would have children holding a label their parent lacks. An equivariant policy can erase on every visit to P1, or an equally equivariant policy can forward there. They can agree everywhere else. Thus the tested rules do not logically imply either choice at this state. This conclusion concerns these precise rules. A distinguishing property that an additional selector could read is different from a rule requiring it to use that property.

Every **finite maximal** history reaches the tips. An infinite history can alternate the first two states. Even requiring an action which stays continuously enabled eventually to fire permits that loop. Requiring each edge that becomes enabled infinitely often eventually to fire would instead ensure delivery in this finite graph. That stronger fairness condition is an extra assumption. Once both tips hold {0,1}, the footprints of 0 and 1 coincide. Any invariant loss at a tip would have to withdraw both labels, which would empty the row. If a caller can name a particular label, four individual tip losses remain legal, including W losing 1. Applying the archived normalizer to any of the four states gives the same canonical endpoint at fixed tree and presentation. We checked both compatible trees in forward and reversed palette order. The measured profile cannot tell which route was taken.

## A smallest positive example with the original workers

Use three sites and palette {0,1}. The root holds both labels. With a minimum of two children per internal site there is only one tree on these sites with this root. W starts with {0}. Change the other leaf S from {0} to {1} in a matched preparation. The root and W are identical in both preparations. The root's measured child-cover rank changes from one to two as a consequence.

| S starts with | State-changing first operations among all named atomic losses and two directed M4 clones | W after that decision |
|---|---|---|
| {0} | One, the stock clone with arguments (0,1) | {0,1} |
| {1} | None | {0} |

We tried every directed pair of distinct labels and every atomic loss. At either start, neither leaf can drop its only label. In the first preparation both leaves hold 0 and lack 1. The stock clone sees two eligible rows and no replacement demands, so it fills both rows with the full palette. Its reverse has a demand and no eligible row. In the second preparation each direction has one eligible row and one demand that simply reproduces its current singleton. The operation supplies no receiver list. Both serializations of the successful two-leaf write are legal. The worker always receives a call; enumerating calls establishes uniqueness of a possible state change and does not explain a first firing.

The successful trace passes both the original clone-record verifier and the independent nested-tree guard. Six of the 18 directed clone trials across all nine named two-leaf tables returned a stationary refusal. The archived generic record verifier rejects M4 refusal records with “unjustified sufficient-condition refusal.” We preserved that discrepancy. In each such case the worker's path was stationary and the number of distinct demands exceeded the number of eligible rows. The absence of a write in the reverse direction also follows directly from the empty eligible set. These are new exploratory inputs to unchanged archived code.

We enumerated all nine states and every subsequent raw clone and loss. After the positive write a caller can remove 1 at W; another clone can restore it. The two raw terminal assignments put different singleton labels at the two leaves. A separate exhaustive test allowed every invariant set of signed membership changes that preserves exact rank in every serialization, checking withdrawals through the original atomic rule. In that model the positive input has a unique nonempty move and the resulting two-leaf record is stable. At delivery the two labels have identical footprints; removing only one would distinguish their names, and removing both would empty a leaf. The mixed source input has no permissible nonempty move in either test.

## Stable remote overlap without a priority between the two archived operations

Consider the v16.26 atomic loss and a **completed** v16.53 recursive normalization to the measured profile. Both may be attempted. Construct a nested input entirely from singleton labels at the tips by taking unions up the tree. A leaf cannot lose its only label. Every label at every nonroot internal site has a child supporting it. Consequently there is no atomic loss anywhere. If normalization changes the input, it is the only state-changing operation of these two types. At the canonical endpoint it is idempotent. Every leaf there is a singleton and every nonroot internal site has minimum subtree width. An unsupported internal label could be deleted while preserving the entire subtree profile and reducing that width, which contradicts minimality. Thus the endpoint also has no atomic loss.

In the matched family, the tree, palette, widths of the prepared site holdings, and both external receiver branches A and B are the same. One singleton label at one tip of source branch R differs. Ancestor rows are constructed from their descendants. This is a one-symbol change of preparation; the differing materialized rows are reported for each size. The source change is not claimed as a single legal primitive between the two inputs.

| Sites | Shared labels at A and B initially, both arms | After normalizing, common source label present | After normalizing, common source label absent |
|---:|---:|---:|---:|
| 25 | 1 | 1 | 0 |
| 53 | 2 | 2 | 0 |
| 87 | 3 | 3 | 0 |
| 109 | 4 | 4 | 0 |

**Why the outcome is necessary.** For integer m≥1, partition 6m labels into three groups P, Q and S of size 2m. The three inner children of H have singleton descendants drawn from P∪Q, P∪S and Q∪S. In the common-label arm replace one member of Q in the third group of tips with one member of P. Each child still requires width 4m. H's cover becomes one, permitting minimum width 4m. In the original pairwise arrangement its cover is two. No label may hit all three children, so their 12m required incidences need at least 6m labels. The pair allocation attains this bound. All internal source subtrees use the same bounded-arity shapes in both arms.

A and B each require 3m labels and initially share m labels outside H. The outer cover is two. If their final overlap is k, their union needs at least 6m−k labels. The shared k cannot lie in H because a triple-held label would give outer cover one. Thus at least h+k labels are needed, where h is H's required width. For h=4m, a 5m-label realization is attainable with k=m, by giving H the two disjoint 2m parts of A and B and keeping their shared m outside. The two lower bounds force k=m at that width. For h=6m, give A and B disjoint halves of H to attain 6m; any positive k would require more. This explains the relation for every minimum-width allocation, independently of presentation. We also enumerated the six single-branch and pairwise membership types at scales 1 through 16, replayed the two original workers at the four sizes above, and tested twelve matched sibling/palette presentations at the smallest size.

**What changed from the earlier one-loss construction.** The earlier source had an unsupported label and provided a choice between losing it and normalizing first. Here both starting states are fully supported. All named losses are unavailable, the sole changing completed operation is normalization, and the resulting overlap persists under both operations. The compacting rule is part of the archive. The initial state with A and B still sharing m already satisfies its measured ranks. Static consistency alone therefore does not compel compaction.

**Operation boundaries matter.** At size 25 we tried every legal single loss at every interior frame of the normalizer and compared restarting with the profile measured just before or just after that loss. There were 101 frame/loss pairs in the common-label arm and 40 in the other. The respective remeasured endpoints differed in overlap in eight and two cases. For example, after primitive 25 in the common-label run, an immediate restart gives overlap zero. With a verified loss at tip A.0 before that restart it gives overlap one. Uninterrupted normalization gives one. This is an explicit alternative scheduling policy, and it prevents extending the macro-operation claim to arbitrary interruptions.

## An exact order-independence criterion for completed normalization and loss

On a fixed finite tree and presentation where the archive returns verified normal forms for the reachable measured profiles, every run of state-changing completed operations consists of a finite prefix of atomic losses followed, if needed, by one normalization. Losses strictly reduce the membership count. Canonical endpoints are stationary under both operations. The complete terminal table is independent of order **if and only if every choice of one currently held label per leaf induces the original cover profile when nonroot internal holdings are rebuilt as unions from the leaves**. Always retain the original root palette.

To prove this, each leaf assignment is reachable by losses alone. First discard the unwanted labels at the leaves. Then remove unsupported extras from each nonroot internal site, moving toward the root. A supporting descendant guarantees nonemptiness. Conversely any state where no loss remains has exactly this form. Cover rank at every site is nondecreasing during losses. Every prefix can be extended to a fully pruned assignment. Hence an intermediate rank increase occurs on some path exactly when one of the leaf assignments differs in profile. A differing profile gives a different canonical table because the table realizes its measured profile. If every assignment has the initial profile, every normalization call from a loss prefix produces the same canonical table. The criterion can settle a full endpoint without deciding which enabled action occurred first.

For a star, the largest rank over leaf assignments is the maximum size of a matching between leaves and held labels. Pick one witness leaf per represented distinct label to get a matching. Conversely extend any maximum matching to an assignment on the remaining leaves. The least possible assignment rank is the initial minimum hitting number. Equality of these two integers therefore decides full endpoint uniqueness. We compared the general criterion to complete archived-worker graphs on 1,147 nested tables across five tree/palette panels. Exactly 226 had a unique complete terminal table; 301 had multiple endpoints even though no single immediately available loss raised a rank. At the P1 fork every leaf is already a singleton. For loss plus normalization, on each of its two compatible trees there is just one fully pruned assignment and it retains the profile. The normalizer consequently erases the distinction between erasing first and normalizing immediately. That is a different observable and operation set from the receiver-copy problem.

## Reproduction and standing

From this directory, run Python with assertions enabled. Each script emits JSON to compare with its adjacent `_expected.json` file.

- [P1 graph and trigger checks](fork_liveness.py) · [Output](fork_liveness_expected.json)
- [Three-site command census](minimal_receiver_dispatch.py) · [Output including refusals](minimal_receiver_dispatch_expected.json)
- [Stable overlap and restart controls](supported_source_normalization.py) · [Output](supported_source_normalization_expected.json)
- [Complete-state criterion and controls](loss_order_criterion.py) · [Output](loss_order_criterion_expected.json)
- [Stock atomic worker](../../../demos/v16.26-consistency-increment-law/engine.py) · [Stock normalizer](../../../demos/v16.53-four-child-boundary/producer.py) · [Stock clone worker](../../../demos/v16.54-parent-support-connectivity/mechanisms.py) · [Stock clone verifier](../../../demos/v16.54-parent-support-connectivity/verifier.py)

Exploratory research on parent f954110a3f40c6fc3bd79ffce83f30f5f02cb21a. The theorem concerns stated finite rules; the receiver readouts and implementation checks concern the indicated preparations. Selecting a first nonidle event from static information alone and obtaining the same guarantees under a larger operation inventory remain open. Independent scientific review is pending.
