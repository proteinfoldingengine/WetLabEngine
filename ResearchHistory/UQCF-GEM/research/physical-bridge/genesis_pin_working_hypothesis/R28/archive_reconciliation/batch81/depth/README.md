# Batch 81 · Can any fixed pattern size certify protection?

For every k ≥ 2, two weakly connected directed acyclic graphs agree on the labeled order, every labeled degree, all single-loss reachability and every unlabeled induced pattern count through k vertices. One withstands every double loss. The other fails on exactly one pair. A count on k + 1 vertices separates them.

## The question and its limits

Extend [Batch 80](../../batch80/README.md) to growing finite simple graphs. Protection means that after deleting up to two vertices and incident edges without repair, reachability equals the old relation restricted to survivors. We compare counts of induced directed graphs up to isomorphism, with no labels or degree colors inside patterns. This does not limit arbitrary global summaries, labeled adjacency queries or a fixed 380-event archive.

## Build the two graphs

Fix n = k − 1. For each i from 0 through n make choose(n,i) disjoint blocks. Each has sources s0,s1 and sinks t0,t1. Give each source–sink pair three private intermediate vertices forming separate two-step paths, except s0 → t0 gets 2 + i. Add two direct edges by a matching. In A use the diagonal matching for even i and the crossed matching for odd i. In B reverse these choices. Finally add one common root pointing directly to every other vertex.

Only the matching differs. Labeled degrees and reachability agree. After any single loss all surviving source–sink pairs remain reachable. Only the unique i = 0 block has a pair with fewer than three intermediates. Deleting its two special intermediates leaves s0 → t0 directly in A and unreachable in B. No other relation can fail because all other reachable pairs are direct or have three separate routes. This holds even if the root is deleted.

## Why all pattern counts agree through k

First omit the root. For a weakly connected pattern on h ≤ k vertices every induced copy lies in one block. In a block the difference in counts between diagonal and crossed choices is a polynomial in 2 + i of degree at most h − 2 for h ≥ 2. Indeed a subset contributing to the difference contains both endpoints of a changed edge. Hence it selects at most h − 2 special intermediates. Choosing j of these gives a factor choose(2 + i,j), and their identities do not matter. Singletons always tie. The total difference is the alternating binomial sum of this polynomial, zero because its degree is less than n (the nth finite difference).

Disconnected counts follow too. Count ordered placements of the connected components independently using the product of their counts. Group placements by the induced graph on their union. Overlaps use fewer vertices. Disjoint placements with cross edges have fewer components. All their coefficients depend only on the union type and requested components. Subtract these known terms by induction on size and then component count. What remains is the desired count times the factorials of multiplicities of identical components. Restoring the root preserves equality because any subset containing it is determined up to isomorphism by adjoining a universal source to a smaller induced graph.

## Sharp separation

For each direct edge count the ways to choose n distinct two-step intermediates between its endpoints. Sum over edges. This is a function of the induced (n + 2)-vertex counts, since each occurrence uses exactly that many vertices. Root terms agree by equal indegrees. Within blocks only the matching contributes. The difference A minus B is the alternating binomial sum of choose(2 + i,n) − choose(3,n), exactly (−1)^n by finite differences. Thus the first distinguishing size is precisely k + 1 for this family.

This proves a limit of the specified observation rule. It supplies no physical mechanism, readout or reason to require protection. A targeted labeled edge query would already distinguish the graphs.

[Python replay](check81.py) · [Output](output.txt). Run python3 check81.py with assertions enabled. Columns give k, vertex count and both witness totals. Direct induced censuses and all one- and two-loss checks run for k = 2 through 4. Degrees, order, moment cancellation and witness checks run through 8. The proof covers arbitrary k. New mathematical supplement, no new archive text credit.

[Independent review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8037410506) of the [frozen version](https://github.com/proteinfoldingengine/WetLabEngine/blob/aa20ab2241cccba58675a923e5905bceceefe84f/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/archive_reconciliation/batch81/README.md). This copy relocates the packet and adjusts its relative link. The common root has unbounded degree as k grows. Every directed path has at most three edges.
