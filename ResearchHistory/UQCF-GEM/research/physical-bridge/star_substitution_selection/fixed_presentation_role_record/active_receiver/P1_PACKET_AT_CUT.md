# The parent's retained record determines the packet at a specified cut

For the tree already present in the archived recursive worker, one can predict exactly which original units a parent will receive when a specified child loses a role. The predictor uses the initial origins in that child's subtree and the parent's current custody of that role. It needs no terminal table, presentation order, step counter, or knowledge of previous edits. Its answer agreed with token-by-token transport at all 148,906 losses in the 7,236 archived v16.52 calls.

## The packet law

Fix an initial rooted tree and a role. Its occupied sites form an ancestor-closed view. Give each initially occupied site one distinguishable original of that role. A gain introduces an empty site. A legal loss removes a leaf of the current role view and pushes every original at that leaf to its parent. This is P1 on each source basis vector, with zero extension on gains. The v16.52 archive provides the tree and the edits. The history-dependent assignment of grades to those edits is the stated lift; the membership worker has no grade input.

At a loss at child $v$ with parent $p$, let $D_v$ be the original birth sites of this role in the entire initial subtree at $v$. Let $C_p$ be the birth sites whose originals are currently at $p$, just before the loss. Identify the parent's own original by its birth site $p$. Then

$$
\operatorname{packet}(v\to p)=
\begin{cases}
D_v\setminus C_p,&p\in C_p,\\
\varnothing,&p\notin C_p .
\end{cases}
$$

If the parent still holds its own original, it has continuously retained the role. No original from the child's subtree could have passed above that parent. At the cut there are no surviving descendants holding the role below the child. Every original from the subtree must therefore be at either the child or the parent. Subtracting those already at the parent gives the packet.

If the parent originally lacked the role, none of its descendants held it initially. Otherwise the absence of its own original means that the parent previously lost the role. At that earlier loss, the entire role view below it had already been cleared. Every original in the child's subtree had passed to or above the parent and then beyond it. Empty gains cannot bring any back down. This proves the formula for every finite legal history under these rules. It also permits a separately weighted grade by summing over the predicted identities, provided the provenance marker is available.

| Check on the original recursive trees | Count |
| --- | ---: |
| Full paths checked by the archived v16.52 verifier | 7,236 |
| Losses into the root | 33,992 |
| Losses into an internal parent | 114,914 |
| Internal-parent losses with its own original absent | 22,239 |
| Incorrect answers if the parent-origin test is omitted | 2,414 |
| Incorrect answers with the complete formula | 0 |

The local comparison held fixed the initial table and tree, the cut site and role, the parent's live memberships and all its current original identities. Across 142,725 distinct such keys there were zero competing packets. The formula explains that result even when unrelated rows differ. A two-branch control uses the archived `replace_role` helper to remove and restore a parent's role, then makes the same child cut in both histories. Both have identical pre-cut memberships and neither parent holds the child's original. Only the continuously retained parent receives it. The cleared parent has already sent that original upward. [Recursive checks](recursive_p1_packet.json) · [Constructed control](p1_exchange.json)

## Can the six-cell exchange perform this transport?

The middle tables in the previous [symmetric exchange](REENTRY_AND_SYMMETRY.md) are (013,23,012) and (23,013,012). Exchanging the first two whole rows maps one to the other. The archived `Path.swap_roots` produces the correct endpoint in six edits, but its `join` performs additions first. Every one of its five intermediate tables has a role in three rows, exceeding the M2 capacity of two. The routine takes the two row indices. The M2 degree-two branch does not call it.

On the minimal lift consisting of the three row sites and a common outer root, the tree is forced to be a star. No row's role set is contained in either other's at the first middle table. Ancestral closure therefore excludes every row-to-row parent edge. Exhaustion of all rooted parent assignments gives the same unique star at each middle table. Introducing the common root and interpreting the four columns as its indexed views are representation premises. A single v16.25 componentwise pruning rejects the grouped exchange because some role views gain sites. More generally positive units following ancestral retractions cannot travel both A-to-B and B-to-A on one fixed tree: strict ancestry cannot point in both directions.

In the ten-edit stock history, B previously lost and regained role 3. In the eight-edit legal control B retained it. Immediately before the shared final B−3, every membership is identical. Exact P1 transport on the role's birth coordinates gives an empty packet on the stock history and B's original on the control. The complete root custody after the cut is identical in both histories. The stock history delivered that original earlier. The native v16.26 atomic receipt verifies the cut in each case and its threshold trigger is false in both.

## What one ordinary degree-two call erases

There is a second statement special to ordinary M2. Immediately after any loss of role z, the original z-units still at their birth rows are exactly those belonging to rows that held z initially and still hold it now. All the other initial z-units have reached the root of the star lift.

At an outer-loop boundary the worker has discharged a subset of its initial surplus-to-deficit edges. A genuine deficit cannot return an initially held role to a row. Inside a buffered cycle, only its pivot can hold a temporary reentry of an original role. All cycle edges use saturated roles and omit the spare z when z is the buffer. Accordingly the only loss of z while such a reentry is live is the cleanup that removes it. If a different role is the buffer there is no temporary z-reentry. This proves the post-loss identity. It makes the root's *post*-cut grade a function of the initial z grades and the live z memberships then, even when the history changes whether this particular cut delivers a positive unit.

All 300,954 primitive losses in 113,028 verified four-role calls satisfied the identity. There were 1,278 cuts where the pre-loss table still contained a returned incidence of the role being cut. In the tight seven-incidence subfamily, after accounting for every physical row/role presentation, 1,512 of 44,424 keys with the same start, target, pre-loss table and exact cut had both an empty and a positive possible packet. Requiring equal pre-cut root amount for the cut role left zero contrasts among 45,936 keys. Removing the fixed-target requirement also gave zero at equal prior amount. These denominators count distinct keys under their respective matching conditions. [Census and matched stock paths](p1_exchange_census.json)

## A scalar-blind receiver can acquire a distinction across calls

Start both histories at A=01, B=02, C=123. In one, A exchanges 0 for 3 and returns to its original table. In the other, B makes the same excursion. Both then make the same 0-to-3 replacement at A. Every leg is a complete, unchanged, verified M2 call under all 144 row and role presentations. The three invocations, their endpoints and carrying the grade across their boundaries are supplied.

Before the final A−0, the complete table and all four root amounts agree. For role 0, the root already owns A's original in one history and B's in the other. The same cut therefore delivers zero or one unit. Tracking just the two exterior role-0 originals, the root's share changes from one half in both histories to **one half versus one**. The v16.25 exact pushforward and the v15.56 response module's own push agree. Passing the resulting vector on the same retained keys into its existing solver gives the following results. Potential drop means root potential minus the remaining child's potential.

| Initial root background | Coarse grades (root, child) | Potential drops | Normalized response directions |
| --- | --- | --- | --- |
| 0 | (1,1) versus (2,0) | 0 versus 1 | Zero versus nonzero |
| 1 | (2,1) versus (3,0) | 1/2 versus 3/2 | Identical positive directions |

This particular blind interface measures per-role amounts. A receiver that can distinguish the original identities already has different records before the final cut. The P1 computation and subsequent response are executable, and the original response module also contains a native `push` followed by `solve` in its own fixtures. Its application to these particular holding histories is an explicit composition in the test. The M2 worker itself reads holdings and pending work. No inspected call selects its next cut from this P1 grade.

## Scientific status and reproducibility

The new parent law identifies exactly what a fully provenance-informed parent already knows *conditional on the child and role that lose membership*. It leaves open the source selection, the occurrence of a cut, and which part of this record a physical receiver can access. The [December 4 L22 review](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7423980467) concerns a separate cover-supported quantum writer. No identification of its sectors with the rows or role views was used here.

Run `python -B recursive_p1_packet.py`, `python -B p1_exchange_census.py` and `python -B p1_exchange.py` from this directory and compare stdout with their same-named JSON files. The last program uses NumPy for the archived numerical response; the custody checks use exact sets or rational arithmetic. The staged plans are [exchange and provenance](EXCHANGE_P1_PLAN.md), [post-loss identity and balanced prior](POST_LOSS_P1_PLAN.md), [original recursive corpus](RECURSIVE_P1_RECORD_PLAN.md), [local interface](PARENT_P1_INTERFACE_PLAN.md), and [parent law after the bounded observation](PARENT_PACKET_LAW_PLAN.md). The original P1 and recursive programs are in the [v16.25](../../../../../demos/v16.25-pruning-refinement-closure/engine.py), [v16.26](../../../../../demos/v16.26-consistency-increment-law/engine.py), [v16.52](../../../../../demos/v16.52-recursive-ternary-composition/producer.py), and [v15.56](../../../../../demos/v15.56-response-selector-obstruction/pruning_response.py) archives. These are author-side results pending independent review.
