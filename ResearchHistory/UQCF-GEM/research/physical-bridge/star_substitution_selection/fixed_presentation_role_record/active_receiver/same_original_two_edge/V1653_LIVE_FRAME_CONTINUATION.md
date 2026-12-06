# One historical bit distinguishes two uninterrupted actions

The archived four-child normalizer can reach exactly the same global membership and original-unit custody twice in one call and then perform different receiver actions. This occurs even while all target ranks remain exact throughout the run. Across the rank-one and rank-two expansion/contraction root planners, one occurrence bit is also sufficient to reproduce the next root edit at each completed root-step boundary. It records whether all four children have simultaneously held the full palette during this root phase.

The [registered test](https://github.com/proteinfoldingengine/WetLabEngine/blob/b02fd1f4633ff3504decf26df00b7be61f3d768b/ResearchHistory/UQCF-GEM/research/physical-bridge/star_substitution_selection/fixed_presentation_role_record/active_receiver/same_original_two_edge/LIVE_FRAME_CONTINUATION_PLAN.md) asked for uninterrupted paths. It followed the [restart control](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7443640929) and the [accepted eleven-site receiver result](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7442197967). The specific fixtures, census and general reconstruction were developed after screening. This report is an author-side result pending independent scientific review.

## Exact-profile family for every palette size of at least four

Let the root have four children in the given order, a binary receiver R followed by three leaves. The root and R have target hitting ranks one and two respectively. For a palette P={0,...,k−1}, initially let R hold all roles except 1 and 2. Its two leaves hold {0} and {3}. All exterior sites and the root hold P. In a second preparation, remove only role 1 from the middle exterior leaf. The input tree, receiver, target, invocation, and scan order match. The runs start at their original entries and continue uninterrupted.

The initial recursive child normalization leaves R's leaves as they are. In their parent's root plan, expansion adds the missing roles in order, then contraction removes roles outside each canonical target. R's target is {0,1}. Therefore, in the first run, R gains 1, gains 2 and drops 2. The two frames immediately after the first and third edits are identical across all seven sites. When 2 appeared at R it acquired zero originals, and its withdrawal moved zero originals. Every per-role, per-site custody mask also agrees between the two visits. Even supplying the original preparation alongside this state would leave the visits indistinguishable.

| Same whole membership frame | Next primitive action | Pending root-child edit |
|---|---|---|
| First run after edit 1 | Add role 2 at R | R gains 2 |
| First run after edit 3 | Add role 1 at R's second leaf | R loses 3 |
| Second run on first arrival at that frame, after edit 4 | Add role 1 at R's second leaf | R loses 3 |

In the second preparation the exterior role-1 hole is filled between the gain and loss of role 2 at R. Thus its first visit to the same whole membership table already faces the withdrawal. The local histories of the two first visits differ. The receiver's custody agrees across these preparations, while the exterior leaf has an initial role-1 original only in the first. Within the single-run repeat **all** custody agrees.

The repair adds 1 to the leaf bearing 3, removes 3 from that leaf, then removes 3 from R. For k=4 the two paths have 15 and 16 edits and share the final 12 edits. For general k the lengths are 4k−1 and 4k. There are two initial receiver additions, k−2 receiver withdrawals, two extra leaf-repair edits, and 3(k−1) exterior withdrawals. The exterior hole adds one expansion edit. The leaves of R keep disjoint nonempty supports throughout, and role 0 is common to all root children throughout. Hence the ranks remain exact. Both arms and a control omitting the two cancelling edits passed the archived verifier for every k from 4 through 32. The omitted pair is a controlled shortening of the first run. The stock worker includes both edits and both arms eventually perform the same repair.

## A sharp memory bound for the root plan

Fix a supported four-child rank-one or rank-two root phase, its ordered roles and children, its target, and the already-compacted child subtrees. Consider a boundary between complete primitive root membership edits, including any required descendant repair in the preceding step. An independent reconstruction maintains one Boolean, initially false. At each such boundary it sets the Boolean to true if all four child supports equal P. Once true it stays true for this phase.

- While false, add the first missing role in ordered (child,role) scan order. Expansion only adds, so the first currently missing entry is exactly the next one in the archived expansion loop.
- Once true, remove the first currently held entry outside its own child's canonical target. Contraction only deletes excess entries, hence the first remaining excess is exactly the next one in the archived contraction loop. When none remains, the root plan is complete.

These two monotonicity arguments prove sufficiency for the root word. Using the archived one-step lift on each reconstructed target yields the same within-step leaf repairs by induction from the same current memberships. The exact-profile double visit proves that zero additional history bits cannot reproduce the full class of stock root words from current memberships and custody, even with the tree, target and scan order fixed. One bit thus suffices and is necessary in the worst case for this specified class. The claim concerns root-step boundaries. Resumption in the middle of a partially executed clearance or of an enclosing recursion has additional context.

Independent reconstruction matched all 1,476 root edits and 1,548 primitive lift edits in 144 runs through the archived worker across three tree shapes and the two ranks, plus both new witness arms. The Boolean uses a predicate on the live memberships and remembers that it occurred. It is an analytical reconstruction. The original normalizer supplies its invocation, its order and a stored plan. No persistent native occurrence mark or intrinsic launch is established.

## Separate exhaustive four-role rank-three check

For an ordered root with children (leaf, binary R, leaf, leaf), hold R at {0,1} and its leaves at {0} and {1}. Enumerate the 15 nonempty role sets at each of the three exterior leaves. Independent enumeration of hitting sets and the archived profile verifier admit 138 of the 3,375 preparations at ranks (3,2). The archived verifier accepted every complete stock trajectory.

Across 2,158 interior frame visits there are 417 distinct whole tables. Exactly one admits two different immediate stock edits. All 138 runs reach it. On first arrival, 51 next add role 2 at R and 87 next remove role 3 there. The add occurs precisely for exterior first-child preparations holding 2 and lacking 3 in this census. Each of the 51 runs then removes its newly acquired 2, revisits the identical membership and full custody, and next removes 3. The extra two edits never reach a leaf. Each shortened path also verifies. This rank-three frame is within the allowed excursion at (2,2).

Including initial and terminal observations gives 2,434 visits to 554 distinct whole tables. Three tables have multiple next actions, treating termination as an outcome. Adjoining the single history predicate “R has already lost role 2 in this run” resolves every ambiguity, both for the next global edit and for the next edit in R's subtree. Zero history bits fail on the repeated tagged frame. This second one-bit result is an exhaustive finite classification for this receiver. Its predicate is distinct from the analytical rank-one/two construction.

## Replay

Run each Python script from any directory and compare its output to the adjacent JSON file of the same stem. The scripts reuse the earlier archive-blob checks and independent historical path verifier.

- `v1653_live_frame.py` checks the exact-profile family, first visits, same-run custody equality and the shortening control.
- `v1653_full_palette_memory.py` reconstructs entire lifted root plans step by step, checks them against stock paths and validates the complete calls.
- `v1653_live_frame_census.py` enumerates all exterior preparations for the separate rank-three check and verifies both its lower bound and finite sufficiency claim.
