# A native loss removes a connection between two other receivers

**UQCF-GEM research checkpoint · November 29, 2026**

In a prepared 24-site tree there is exactly one legal atomic membership loss. It occurs inside branch H. The archived recursive normalizer, applied to the state on either side of that loss, gives different outcomes at two other receivers, A and B. With the loss withheld, they finish with exactly one label in common. With the loss allowed, they finish with none. The loss itself leaves both of their branches unchanged. The subsequent native computation performs the remote edits.

The experiment uses the archived v16.26 loss and v16.53 normalization implementations without changing either. The normalizer receives the cover profile measured from its input. No destination, event-trigger instruction or desired A–B overlap enters the call. The tree, the initial holdings and the use of normalization are supplied. The ordering of normalization relative to the available loss has an observable consequence.

![Shared-label geometry at both endpoints and the exact minimum active-label count for an example family](results/receiver_geometry.png)

## The two matched executions

H contains the three receivers and twelve tips from the preceding six-cycle experiment immediately before its last loss. Enclose H with two new, initially untouched receivers. A has two tips carrying 6 and 0. B has three carrying 6, 1 and 2. Both share label 6 from the start. The outer root G contains all seven represented labels. The three inner receiver rows are the unions of their tips, with a single extra permission for label 2 at inner receiver R. Its last supporting tip has already changed. Trying every represented label at every possible site admits exactly one atomic loss, R losing 2. No further atomic loss is available immediately afterward.

The cover number at a parent is the minimum number of labels whose combined incidences reach all its children. The full profile is the vector of these numbers. H's cover rises from one to two at the loss. The cover at G stays two, and the maximum cover anywhere in the tree stays three. A branch's width is the fewest labels with which its whole subtree can realize its profile. At G the number of *active* labels counts the union at its three child roots. The root retains the full seven-label palette in both runs.

| Measurement at verified endpoint | Loss withheld | Loss allowed |
|---|---:|---:|
| Minimum width of H | 3 | 5 |
| Widths of A and B | 2 and 3 | 2 and 3 |
| Active labels across the three branches | 4 | 5 |
| Labels shared by H and A | 1 | 2 |
| Labels shared by H and B | 2 | 3 |
| Labels shared by A and B | 1 | 0 |

Every endpoint was compared to the independent archived verifier's canonical state. Every intermediate edit changes one membership, preserves tree feasibility and stays within the archived bound on cover-profile excursions. Carrying all 144 physical preparations from the previous checkpoint into the enclosing tree gave the same pair of outcomes; those preparations have 72 distinct physical states immediately before their final loss. All 72 additional matched permutations of child order, tip order and label order also gave the overlap table above.

The earlier proposed joint tip exchange and this archived normalization act differently. Run on H alone, the archived normalizer gives three active labels before the loss and five afterward. At a fixed presentation, the two possible earlier net donors produce the same fully normalized endpoint for every one of the 18 first exchanges. The tip counts distinguished those donors before normalization and survived the previously studied within-receiver exchanges. The larger normalization can erase that donor identity while writing the loss distinction into the remote relation.

## A second actual loss at a remote receiver

In one matched presentation we tracked label 6 at A and B through every intermediate state. We used outer child order A, H, B and common label order 5, 6, 0, 1, 2, 3, 4 in both arms. With the source loss withheld, both receivers retained label 6 throughout all 174 edits. With the loss allowed, the normalizer's 157th and final edit deleted 6 at B. The archived atomic producer and its independent verifier certify both the source deletion and this remote edit. Each raised its own parent's cover from one to two. The later trigger restores the outer profile after an allowed temporary excursion.

The order here identifies a concrete receiver and a concrete label for this particular replay. The final disappearance of the **relation** between A and B follows from the width constraints for every presentation. A specific receiver's complete edit history can agree in both arms. Of the 72 matched presentations, A's entire branch-local edit sequence agreed in 24, B's agreed in 24, and both branch-local sequences changed in the remaining 24. In 44 of the 72 uncut presentations the branches also became temporarily disjoint before their common label was restored. A transient zero-overlap reading does not certify the final state. The readout is the completed joint record.

A separate same-site control starts with two legal one-label losses at the very same inner receiver. Losing label 7 leaves H's cover unchanged and reproduces the uncut canonical state exactly. Losing label 0 destroys the common cover and leaves A and B disjoint. The construction and both interventions are in experiment.py.

## Why the remote connection has to change

Let h, a and b be the required sizes of the holdings at H, A and B. Suppose the outer cover is two, so no label belongs to all three. Write k for the number shared by A and B, and K for the active union across the three. For positive h, a and b, and 0 ≤ k ≤ min(a,b), the exact minimum is

**Kmin(h,a,b;k) = max(a+b−k, h+k).**

A and B alone need a+b−k labels. Their k shared labels must all lie outside H, giving the second bound h+k. To attain both bounds, first place the k shared labels and give A and B their remaining disjoint labels. Fill H from labels held by exactly one receiver, up to its capacity. Supply fresh labels for any remaining positions in H. There is no triple intersection. If k is positive, a shared A–B label and a label in H cover all three branches. If k is zero, H can overlap at least one of A and B, which also gives cover two. The receiver subtrees can realize their own minimum profiles on their assigned label sets by renaming their roles. Direct enumeration independently agreed with the formula for all 9,528 admissible width-and-overlap cases with h, a and b from 1 to 12.

For the 24-site experiment, a=2 and b=3. Before the loss h=3, giving Kmin=4+|k−1|. Afterward h=5, giving Kmin=5+k. The unique minimizing overlaps are one and zero. This establishes the relation for every minimum-width realization, independently of the stock routine's choice of label names. Holding on to one A–B label after the loss is feasible if the three branches continue using at least six labels. This explains why there is no instantaneous remote edit at the moment of the local loss.

## An arbitrarily large change from one membership loss

For each integer m≥1, prepare H with three equal-width children, each requiring 4m labels. Use 6m labels in three disjoint groups of 2m, one group for each pair of children. Give each child exactly the labels of its two incident groups on singleton tips with bounded-arity subtrees. Add one unsupported incidence of a label from the first pair to the third child. It is now the unique universal label at H and its removal is the unique admitted atomic loss. Before removal the three children can share a common compact set of 4m labels. Afterward each label can serve at most two of them. Their 12m required incidences need 6m labels, attained by the three pair groups.

Give A and B width 3m each. They share m external labels and each also holds 2m distinct labels from H, with disjoint selections. This uses 7m labels overall, keeps the outer cover at two and prepares A and B already sharing m labels. Applying the formula gives

| Quantity | Loss withheld | Loss allowed |
|---|---:|---:|
| Required source width | 4m | 6m |
| Minimum active labels at imposed overlap k | 5m + &#124;k−m&#124; | 6m + k |
| Width-minimizing A–B overlap | m | 0 |

One source membership can therefore remove m shared labels from the compact receiver relation. It changes one weighted connection between two receivers. The family uses more sites and labels as m increases. We executed full stock paths and their independent verifications for m=1,2,3,4 on trees with 25, 53, 87 and 109 sites, respectively. The general claim follows from the counting construction; the execution claim covers those four sizes.

The effect also has a quantitative tolerance. If the active union exceeds its minimum by at most t₀ before the loss and t₁ afterward, any exact-profile arrangement has at least m−t₀ shared A–B labels in the first case and at most t₁ in the second. The outcomes remain distinguishable whenever t₀+t₁<m. The inequalities use only width lower bounds and the absence of triple-held labels, so the individual children may also carry excess labels.

## Exactly what these two rules retain

Fix a represented tree, full root palette and presentation. For a finite sequence of admitted atomic losses, let C(v) count losses whose archived trigger was true at parent v. On inputs for which the archived normalizer returns a verified endpoint, the endpoint after normalizing a loss history depends exactly on this vector and the initial profile.

A single atomic deletion can affect only the cover at its site's parent. The discarded membership was unsupported below its site, so removing it respects ancestry. A deletion cannot improve a minimum cover. If an old minimum cover survives, the cover number stays fixed. Otherwise it increases by exactly one: retain the old cover and, if needed, add a label still covering the affected child. Thus each parent coordinate after the history equals its initial value plus C(v). The normalizer's full canonical endpoint is determined by the measured profile and has that same profile. Two histories from a common initial state have identical complete normalized endpoints exactly when their vectors C agree.

In the earlier three-receiver count model we actually normalized all 841 states. For all 1,944 atomic loss edges, the 540 positive triggers changed the full canonical endpoint and the other 1,404 edges retained it. The 15 distinct profiles gave 15 distinct canonical states. A second exhaustive test allowed losses at two distinct parents, each capable of two cover increases. Its 65 histories including prefixes gave exactly nine full endpoints, one per ordered pair of parent counts from zero to two. The global maximum cover is insufficient to distinguish a single increase at one parent from an increase at the other.

## Where a choice remains

At a verified canonical endpoint every nonroot internal site has exactly its minimum width. Its children collectively use every label present there, since otherwise its subtree would realize that same profile with fewer labels. Every leaf has one label. No nonroot membership can now be deleted by the stock atomic rule. A second completed normalization returns the same endpoint, even if its interior path contains edits.

Thus, with completed normalization and atomic loss as the two move types, ordering matters. In the 24-site state, normalizing immediately reaches the endpoint with A and B connected and closes the atomic option. Taking the only atomic loss first leaves normalization as the only remaining state-changing move of these two types. It reaches the endpoint with A and B disjoint. We verified quiescence and endpoint idempotence on both arms. This analysis treats each normalization call as one complete operation. Interleaving extra actions inside its elementary path defines a different scheduler.

For the Genesis Pin question, the conditional interaction and its effect on connectivity now have an inherited implementation. The prepared tree, the choice to normalize, and which available operation goes first remain inputs. The result concerns shared informational membership on a supplied tree.

## Sources and reproduction

The archive includes the original worker modules and checks their Git blob identities, the two matched raw paths, independently verifiable source and remote loss receipts, all-history and loss-edge results, and the scripts used to generate them. [Archived atomic worker](https://github.com/proteinfoldingengine/WetLabEngine/blob/f0ed374287abb3bc34b173ec108a37dd5862eab4/ResearchHistory/UQCF-GEM/demos/v16.26-consistency-increment-law/engine.py) · [Archived recursive normalizer and verifier](https://github.com/proteinfoldingengine/WetLabEngine/tree/3bf60e1e8c19b461ce056010f3923e7f79096561/ResearchHistory/UQCF-GEM/demos/v16.53-four-child-boundary)
