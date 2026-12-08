# What the receiver can reconstruct from a membership history

At the same physical cut, a root with exactly the same original units in its possession received two originals in one run and one in the other. The complete membership tables matched immediately before and after that cut, and the remaining worker actions agreed. A second experiment produced a difference in the root's terminal **total**, with equal starting amounts at every site and for every role. The original worker's outer trace and the original path verifier's reported measurements agreed. Both results use single, unmodified v16.52 calls, one per prepared input.

## Different packets at an identical receiver prior

R has children A, B and C. A and B are binary, holding roles 0,1,2,3, and C holds 4. In each binary branch the X leaf has role 2 and one extra role, and the Y leaf has role 3. Exchange which X leaf carries 0 and which carries 1. The two X leaves stay equally full, and every role has the same number of births across preparations. The complete starting tables differ at the exchanged incidences.

With the ordinary numeric role order and children presented A,B,C, both runs select role 0 at the root. The two binary branches each keep 0 and 1 through normalization of their roots. B's target then requires the replacement of 1 with 2. In both arms edit 16 removes role 1 at B. At that instant R has exactly the same tagged prior in all five roles. Its role-1 custody consists only of its own original. In one run it receives B's and BX's role-1 originals, and in the other it receives B's original alone. Its complete next word in both runs is C gains 1, C loses 4, then return.

We checked all 2,880 child and role presentations. In 384 paired calls there was a common first loss at the same physical child and role with a different incoming amount, identical complete pre- and post-cut membership tables, and identical full tagged root custody immediately beforehand. Each had an identical remaining sequence of edits. All pushes were compared exactly with the archived P1 operator. This tests an additional control beyond the earlier [fixed-receiver result](RECEIVER_NEXT_ACTION.md), by matching all starting site and role totals alongside the receiver prior. [Canonical trace and census](balanced_root_prior.json) · [Executable](balanced_root_prior.py)

## An arbitrarily large terminal gap can escape the existing summary

For the smallest fixture, A has two leaves, B has three, and C is a leaf. A and B hold 0,1,2, C holds 3, and every leaf under A or B holds 2. Exchange an extra 0 and 1 between one leaf in each branch. A different B leaf keeps an extra 0 in both arms. Branch arity distinguishes A from B and the total numbers of incidences distinguish roles 0 and 1. The input difference survives forgetting their names.

Each paired run agrees on the tree, order, target, starting number of units at every site, and starting total for every role. At **each edit position**, the number of memberships at each site, the complete root/immediate-child memberships, and every local hitting rank agree. The optional outer trace agrees field for field, including all recorded edit indices. The actual return from `path_check` and the step count agree. The complete raw paths differ in deeper named memberships. The historical campaign-level verifier also enforces its original case list. These are additional admissible experiments using its underlying path checker.

| Number of exchanged pairs in each input | Presentation pairs | Root total higher by that number | Root totals equal | Root total lower by that number |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 1,728 | 384 | 960 | 384 |
| 2 | 144 | 32 | 80 | 32 |
| 4 | 144 | 32 | 80 | 32 |
| 8 | 144 | 32 | 80 | 32 |

For one exchange all inner and outer orders were executed. For the three larger sizes we used a fixed inner order and all outer child and role orders. The tables above enumerate presentations of prepared inputs. A concrete eight-exchange pair returned 74 versus 66 originals at R with the same complete terminal membership table. [Outputs and matched native traces](balanced_terminal_record.json) · [Executable](balanced_terminal_record.py)

The construction works with larger binary subtrees having any desired number of exchanged leaves. Each internal site in A and B holds all three roles initially. Each local rank is one. The root selects the first common role h of A and B. Their normalization temporarily fills each leaf and keeps h first throughout. Moving the extra label changes which missing role is added inside the initially different leaves. It preserves the number, locations and signs of all edits, and the transitions at the immediate children of R. Any possible local rank change during expansion is excluded by the shared initial role 2. During trimming every child retains h. Later outer transport acts on identical normalized interiors.

Only h can persist at A or B through its first normalization. The canonical rank-two ternary assignment uses the first global role on the first and third child and the second global role on the middle child. Exactly one of A and B retains h continuously when C is outside the middle. This changes the root total precisely when h is one of the two exchanged roles. In that case all the exchanged units of one role in the retained branch stay below R while the counterpart units in the cleared branch rise to R. Contributions from unexchanged births to the root agree since the immediate-child losses agree. This gives a gap of the exchange size in four ninths of outer presentations, with opposite signs equally frequent. The direction depends on the supplied order.

## A rule for every original, including after removal and reentry

Fix a finite rooted tree, a role, and a legal membership history with ancestor-closed occupied sets. Write $V_0$ for its initial view, $V_t$ for its current view and $K_t$ for the intersection of every view from entry through $t$. Under P1 on losses and zero extension on gains, the entire grade transport from entry equals

$$
I_{K_t,V_t}\,P_{V_0,K_t}.
$$

In words, each original now belongs to its **nearest ancestor, counting itself, that continuously held the role**. To see this, project each birth onto its longest retained prefix after each edit. Its possible ancestors lie on one chain. Projecting through successive ancestor-closed views takes the shorter of the retained prefixes on that chain. A gain fixes all current owners. The final prefix is exactly the deepest one present in all the views. Linearity gives the formula for any initial signed grade. This uses the archived [P1 and P2 maps](../../../../../foundational-closure-verification/PROOFS.md). The previously derived [parent packet at a specified cut](P1_PACKET_AT_CUT.md) is consistent with this path-wide rule.

For fixed initial and terminal views, the intersection uniquely identifies the linear transport map. If two intersections differ at a site v, its own initial basis vector remains at v for only one of the two maps. Conversely equal intersections give identical maps. With one positive original at each initial incidence, the occupied sites with positive final grade are exactly the intersection. This says nothing about whether a receiver observes that grade. The per-role intersections may also fail to cover the whole ambient tree together.

The rule agreed with sequential tagged transport at **all 1,500,372 role-prefix comparisons** across **271,163 frames and 7,236 archived runs**. Using just the intersection of the initial and final views gave a wrong terminal answer in **3,749 runs**. In 5,623 runs the tuple of persistent views at return failed the ambient cover condition and never occurred as a complete table. Thus the formula can compress a history even when its intermediate mathematical object is not an admissible worker state. [Census and first failing shortcut](persistent_view.json) · [Executable](persistent_view.py)

## How much information does predicting the next root total require?

For each child and role, the first loss at that child sends its whole initial subtree packet across the edge. Later losses there carry zero. Thus given the initial subtree amounts, the root total is its initial total plus the sum of the subtree amounts attached to the child-role incidences that have been lost at least once. A record of the global total by role omits the allocation among the child subtrees, as the balanced experiment demonstrates.

Even with known initial unit weights and a known current root total, predicting future root totals can require remembering **which** incidences were cleared. Take a binary root with two leaves and any number of ordinary roles, plus a guard role held at both leaves. Each ordinary leaf-role incidence can undergo one legal deletion followed by empty restoration while the others remain fixed. Every preparation returns to the identical complete membership table. For d independent incidences, this gives $2^d$ histories distinguished by the vector of immediate receipts under a common list of probes. To probe an incidence, present that leaf first to the unmodified binary worker and put that role second after the guard. Its first primitive loss transfers one unit if the incidence had never been cleared and zero otherwise.

Two different subsets with the same number of earlier losses have the same scalar root total. A probe of an incidence in their symmetric difference separates their next totals. Subsets of different sizes already have different current totals. Consequently an exact deterministic streaming predictor over these controls needs at least $2^d$ distinguishable internal states when reconstructing the current and future scalar totals from the edits. At fixed j earlier losses there are $\binom{d}{j}$ different response patterns at one and the same total. A bit per incidence suffices. This is a classical memory bound for this input family. It is not a physical storage postulate.

For d=6, all 64 histories gave distinct response patterns in 384 subsequent stock calls. At total seven there were 20 patterns. For a matched same-role example, clearing and restoring the left versus right leaf gave identical prior per-role root amounts (2,1,1,1). The same next left-leaf role-0 cut returned zero versus one original. The choices of preparation and probe presentation are supplied. [Measured response patterns](root_total_memory.json) · [Executable](root_total_memory.py)

## What the source actually consumes

The unchanged [worker](../../../../../demos/v16.52-recursive-ternary-composition/producer.py) returns the entire membership history. The unchanged [path verifier](../../../../../demos/v16.52-recursive-ternary-composition/verifier.py) reads the frames, checks individual membership moves and profiles, and reports peak excursions. Its campaign summary also records steps. The balanced runs separate terminal root mass with all those reported measurements fixed. The raw membership history, including its initial table, is sufficient to reconstruct custody by the intersection rule. That reconstruction is executed by this research check. A native subsequent decision that reads custody or this intersection on the same object remains open.

Reproduce the four JSON files by running each linked Python file with Python 3 from this directory and comparing stdout with its matching JSON. The [balanced construction and history rule](BALANCED_TERMINAL_RECORD_PLAN.md), [equal full root prior](BALANCED_ROOT_PRIOR_PLAN.md), and [one-step memory probes](ROOT_TOTAL_MEMORY_PLAN.md) were registered in stages before their respective tests. This is an author-side result pending independent review.
