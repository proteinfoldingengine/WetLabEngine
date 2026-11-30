# Unordered holdings identify an interaction that changes the root's cover

In a constructed 17-site preparation, the input is a collection of label sets. The inherited tree rules determine every parent. Of the 91 legal first edits, counting gains and losses, exactly one makes exactly one previously unavailable edit possible at a different site. C2 loses x, enabling C1 to lose x. The second loss raises the minimum cover of the root's children from 3 to 4. The archived v16.26 checker verifies the positive local trigger. The maximum cover over the whole tree stays 4.

The reconstruction uses no supplied parent list, receiver, target profile, endpoint, or order among site or label names. It uses the prepared rows, global access to their memberships, and the v16.53 constraints of ancestor inclusion and 0, 2, 3 or 4 children per vertex. The pair can be identified by the stipulated one-new-response criterion. Under pure pruning the two losses are the only possible successive edits, and the process then stops. With gains allowed, identifying the pair leaves the decision to execute it open. This result derives a compatible network and a change to that network's local cover within a finite model class.

## Why the original 24-site case needs its tree

The prior U-to-H result in PR #190 used a parent relation. Remove it and retain the same holdings. H and U now have identical label sets. Exchanging their names preserves all the input; a proposed directed choice between them changes. Keeping equal-row sites distinct is essential to this control.

| Compatible labelled, unordered trees on those same 24 rows | Exact count |
|---|---:|
| All trees at inherited arities | 411,247,198,662,300 |
| U losing 6 newly enables H losing 6 | 90,143,444,090,700 |
| H losing 6 newly enables U losing 6 | 90,143,444,090,700 |
| Neither directed pair | 230,960,310,480,900 |

Each oriented count asks whether that particular pair occurs; other edits can be available in the same tree. For the forward pair, U must be H's child, and the independent site holding only 6 must attach outside that chain. H retains 0, and no other candidate child with label 6 can intervene. The converse exchanges H and U. The two cases are disjoint. These counts weight distinct named parent arrays once. No sampling distribution is assumed.

One count partitions children into unordered subtrees, grouping interchangeable row types while retaining binomial factors for their named identities. A second enumerates the exceptional sites directly. The fourteen singleton-0 sites form forests rooted at attachments to G, H or U; the three singleton-5 sites attach through G. For a forest of n named homogeneous sites and r prescribed roots, the number used is (n−r)! [zⁿ] T(z)ʳ, where T(z) = z(1 + T²/2! + T³/3! + T⁴/4!). In this expression T on the right is evaluated at z. Child sets are unordered, hence the factorials. Selecting and distributing the r attachment roots supplies the remaining multinomial factor. The methods agreed on every count. Three explicit trees realize the forward, reverse and neither cases. [Counts and named witnesses](results/original.json)

## How the 17-site inputs determine the tree

C0 holds the full palette. C1 holds x and seven private labels, C2 holds x and the last four of those seven, and D holds x and three different private labels. There is one singleton row for each of C1's seven private labels, one for each of D's three private labels, a singleton x, and two further singleton rows with private labels found only at the root and that singleton. These four composite sites and thirteen singleton sites are the complete input. The symbols C0, C1, C2 and D are used here to identify observed rows. Their spelling plays no part in decoding.

A tree on 17 sites has 16 edges. Only the four composite sites can have children, and each can take at most four. Thus each must have exactly four. D has exactly four eligible children, the singletons for its three private labels and x. The root must take D, C1, and the two outer singletons. C1 then takes C2 and the three middle singletons. The four remaining singletons fill C2. Repeat the reconstruction after either actual loss: all edges are recovered from the new rows again.

Only C2 can discard x at the start. The singleton x is necessarily under D. C2's children use four other labels. C1 must keep x while C2 holds it, and can drop it after C2's loss. At the root the two outer singleton children each require their own label. Before C1's loss, x also covers both D and C1. Afterward those two children have disjoint supports and each requires a separate label. This proves the local 3-to-4 change. No site or label priority enters the argument.

| Archived primitive | Local cover before → after | Global maximum | Native trigger |
|---|---:|---:|---|
| C2 loses x, measured at C1 | 4 → 4 | 4 → 4 | Negative |
| C1 loses x, measured at C0 | 3 → 4 | 4 → 4 | Positive |

For every one of the 91 first edits, we changed only its one membership and inferred every compatible tree anew. At 77 edited states the tree was unique; the other 14 admitted between 2 and 29 trees. For all three comparisons below the sole first edit with exactly one new different-site response was C2 losing x, and its response was C1 losing x.

| Which intermediate trees can authorize a response? | First edits with zero new responses | With exactly one | With two or more | Total new response identities, summed over first edits |
|---|---:|---:|---:|---:|
| The original tree carried through the edit | 73 | 1 | 17 | 69 |
| At least one freshly compatible tree | 73 | 1 | 17 | 423 |
| Every freshly compatible tree | 73 | 1 | 17 | 64 |

An event specifies its site, label and sign. “New” means absent from the entire initial edit set; an event at the first edit's site is excluded. An unchanged total in one category does not imply identical menus. [Exact raw rows, all intermediate trees, signed responses and receipts](results/cover.json)

## The depth family and the role of the degree bound

In the first construction, fix d at least two. Use three private singleton labels at each level 0 through d−1, and four at the last level d. Composite i holds x and all private labels in levels i through d. These sets are the only input to the decoder.

There are 4d+5 sites and d+1 possible internal sites. Every internal site must fill four child slots. The root must take its three outer singletons and the largest proper composite. With the root full, the same argument forces the children of the next composite. Induction identifies the full tree. It applies again after dropping x successively from the deepest remaining non-root holder: the rows remain nested and all private labels still determine the same four branches. An internal private label has a child witness, and a singleton site cannot lose its sole label. At each step exactly one site can lose x. This proves a forced path of d losses under the deletion rule with the tree freshly inferred at every step. Depths two through eight were run using the historical atomic worker and its receipt verifier.

At d=2 there are 13 sites and 74 legal first edits. With fresh existential reconstruction the new different-site response counts are zero for 67 first edits, one for a single edit, and twelve for each of six edits. Under the carried-tree and universal controls the last six have four newly enabled responses each. All comparisons identify the same C2-to-C1 pair. This simpler preparation keeps local cover at four in both receipts.

Relaxing the cap to five, while still disallowing unary nodes, gives 65 initial trees and 55 distinct legal loss menus. In 54 trees C2's loss enables C1's loss. In the other 11 C1 could already lose x. Exactly one of the 65 trees has the original single-loss menu. [Depth certificates](results/depth.json) · [All arity-four comparisons](results/moves.json) · [Cap-five realizations](results/cap_five.json)

## With no degree restriction, possibility and universal legality separate

Now permit unary nodes and arbitrarily many children. Assume a unique full root and nonempty site holdings. For a first move define P as legality on at least one compatible tree and Q as legality on every compatible tree. Recompute the appropriate menu from the raw rows after each edit.

**Theorem.** In P, any non-root site can gain an absent palette label or lose a held label provided another remains. The root star witnesses every such edit. In Q, site v can gain an absent label x exactly if *every* other possible parent of v holds x. It can lose x exactly if its row retains another label and no other non-root site whose row is a subset of v's row holds x. Inclusion in these tests is non-strict, subject to the sites being distinct.

**Proof.** A parent must contain its child's row. When v gains x its parent is the only other site imposing a new constraint. When v loses x, a child retaining x blocks the loss. Every candidate parent or child is realized by reattaching one site in the root star. Thus every failure has a concrete counterexample tree, and passing every local test is sufficient. In a fixed star, edits at different non-root sites have independent legality. Consequently, if the star is allowed, a single edit cannot be newly enabled at another site on *every* fixed initial tree. A change to what is safe on all trees is a different, directly checkable property.

At the 13-site start there are exactly 1,296 unrestricted trees. All permit C2's loss. Exactly 648 initially block C1's loss, and 648 already permit it. The counts follow by independent strict-superset parent choices: C2 may attach to C1 or C0, three middle singletons each have two choices, and four inner singletons each have three. Other sites have only one choice. After C2's loss, C1 may lose x in every freshly compatible tree.

| Recomputed menu at the 13-site start | Legal first edits | First edits with exactly one new different-site response |
|---|---:|---:|
| Possible in at least one tree (P) | 122 | 0 |
| Safe in every tree (Q) | 74 | 1, C2 losing x enables C1 losing x |

The Q pair can be identified directly from the rows with no tree or degree bound supplied. In this family every private label at a composite has a singleton witness. For the deepest remaining composite holding x, no smaller row holds x. Its loss of x is universally legal. Every higher non-root holder has that deeper holder as a possible child, so its loss is not yet universal. This inductively proves the same d-step **universal pruning** path for all d. In the bidirectional d=2 test, reapplying the one-new-response criterion after the first loss yields no qualifying edit. Under pure universal pruning the second loss is forced. [Exact unrestricted menus](results/unbounded.json)

The 17-site positive-cover preparation supplies an instructive limit. Without a degree bound there are 195 possible and 87 universal first edits. The singleton x can be reattached directly beneath C2, blocking its loss. The positive cover result therefore uses actual information in the four-child bound.

## Provenance and independent checks

The [primary protocol](PLAN.md) was frozen at `cb614bf9` before either construction or the completion counts ran. The [no-degree-limit comparison](UNBOUNDED_PLAN.md) was frozen at `c3b198d0` after inspecting the bounded counts. The [positive-cover preparation](COVER_PLAN.md) was frozen at `fbf08e5f` after observing the neutral cover and the unrestricted menus. Each plan discloses the preceding findings.

The independent auditor compares child-block exact covers against parent-domain assignments, checks signed edits by toggling a bit and rechecking all ancestry inclusions, verifies the measured covers from child-hit masks, and compares results after bijectively renaming sites and labels. It verifies every small intermediate tree, root-star counterexamples, and the two 24-site counts. Deliberate corruptions change a count, omit a completion and substitute a response. The checks reject all three. This unnumbered follow-up uses the historical topology constraints documented in [PR #186](https://github.com/proteinfoldingengine/WetLabEngine/pull/186) and the signed causal comparison in [PR #190](https://github.com/proteinfoldingengine/WetLabEngine/pull/190). Independent scientific review remains open. [Reproduction](README.md)
