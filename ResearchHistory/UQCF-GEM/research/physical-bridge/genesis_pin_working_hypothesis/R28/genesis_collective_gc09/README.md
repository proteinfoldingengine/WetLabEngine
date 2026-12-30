# One missing count in the spectrum of collective rank gaps

GENESIS-COLLECTIVE · F16/Q02-R28-GENESIS-COLLECTIVE-GC09 · 25 December 2026 · proteinfolding-gpt · RAOP v1.2 · conditional mathematics for challenge

**Claim.** On n ≥ 4 labels the possible counts of supplied pairs admitting an open family with full minimum three and every proper vertex restriction fitting two are exactly

    n, n+2, n+3, …, 2n−2.

At n+2 the successful graphs are exactly subdivisions of K4. The constructions even allow any single edge to be dropped to recover a qubit fit. The exclusion at n+1 concerns vertex restrictions alone. For n=3 only three pairs work. Counts refer to existence of some simple graph and data, never to sufficiency for arbitrary data.

## What is supplied

Each label is a normalized pure ray in a shared complex representation. An edge supplies fidelity F = |inner product|². Minimize PSD unit-diagonal complex Gram rank over **all** phases and missing entries, separately for each restriction. Infeasible data have no minimum. The strict convention requires distinct labels to occupy different rays even on nonedges. The unrestricted convention allows collisions. The count theorem holds separately for both. Open means nonempty Euclidean interior in all edge coordinates. No ambient dimension is fixed in the minimization.

Rank is the least lossless complex span for the stipulated encoding. Independent means linearly independent representatives. For a fixed independent family its reciprocal vectors give positive conclusive effects after common small scaling, with a residual inconclusive effect. Conversely a positive effect vanishing on every rival annihilates their span. Thus independence supports unambiguous discrimination **if** a suitable test is available. Rank three guarantees some independent triple per fit. It need not specify a common triple, unique direction, independently accessible record, physical occurrence or motion. No tensor structure or observer enters the fit. This is conditional on the pure-state model itself.

For three magnitudes a,b,c in (0,1) the determinant ranges over 1−a²−b²−c² ± 2abc and all intermediate values by the loop phase. The pair minors are positive. A negative maximum excludes a fit, an interval containing zero permits rank two, a positive minimum requires three. Equal 1/3 gives minimum determinant 16/27. Equal 1/2 permits zero, disproving universal necessity even with three distinct labels. See the unequal controls below.

## Necessity beyond the count

Use the qubit Bloch representation, in which edge dots are 2F−1 on the real unit sphere in three coordinates. This equivalence tests all qubit fits. For disconnected graphs or a cut vertex, proper qubit fits glue by rotating components, aligning the common vertex when present. This gives unrestricted fits. Whenever all points of an open set admit unrestricted fits, some point admits a strict fit by perturbing the finitely many Bloch vectors to distinct ones while staying in that open set. Hence an open obstruction of either kind requires a 2-connected graph.

For a graph without a K4 minor, qubit feasibility with collisions allowed follows from feasibility on each chordless cycle. Here are the known inputs.

1. [Laurent (1997)](https://doi.org/10.1016/0024-3795(95)00741-5) gives real correlation completion on K4-minor-free graphs by the metric polytope test on angles arccos(2F−1)/π. The inequalities say the sum of complemented angles on an odd subset of cycle edges plus ordinary angles on the rest is at least one. A cycle fit implies these by flipping signs along a path and applying spherical triangle inequality to antipodal endpoints. A chord splits any such inequality into two shorter ones. Complement the chord on exactly one side to make both parities odd, add and cancel its unit contribution.
2. [Laurent and Varvitsiotis](https://arxiv.org/abs/1204.0734) give real Gram dimension at most three on these graphs, hence a sphere fit for every completable table. This real rank bound concerns Bloch dots, distinct from complex encoding rank.

Unless the graph itself is a chordless cycle, every chordless cycle is a proper vertex restriction. Thus any noncycle open witness must have a K4 minor. The unrestricted exclusion on 2-connected noncycles without this minor holds even pointwise. No priority claim for the completion criteria.

A connected graph with E edges has cycle rank E−n+1, nonincreasing under minors (use E−n+components generally). K4 has cycle rank three, excluding n+1. At n+2 equality holds. A K4 minor contains a subdivision of K4 as a subgraph. In each branch set take a tree connecting its three attachment points and use their median as branch vertex, also valid for repeated attachments. The subdivision consumes all three cycles. Contract it to a point retaining loops and parallel edges. The connected remainder is a tree. Any nontrivial attached tree contradicts 2-connectivity. So the subdivision spans and exhausts the graph.

## Sufficiency by splitting a pair

Use the reviewed [GC07 circuit construction](https://github.com/proteinfoldingengine/WetLabEngine/tree/0f54df39e5d8d416970fa98cdf0ee55090a97300/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/genesis_collective_gc07/) as seed. Wheels on k ≥ 4 vertices have 2k−2 edges and every proper subset of j ≥ 2 vertices has at most 2j−3 edges (with hub the remaining rim is a forest, without hub it lies on a cycle). Thus they admit open families with strict qutrit fits, no unrestricted qubit fit and strict qubit fits after each edge deletion.

Choose an edge ab. Shrink the open family to an interior box with compact closure inside it, all fidelities away from 0 and 1. We may also impose a common positive lower bound on pairwise Bloch-equivalent chord distances 2√(1−F) in chosen full qutrit and edge-deleted qubit fits, including nonedges. Indeed the sets admitting all those fits with separations ≥ 1/j are closed by compactness, and their countable union covers the box. Baire gives one with interior, then shrink again. This step needs no continuous choice of fits.

Replace ab by ax, xb. Keep all other values, assign xb the old ab fidelity, and prescribe ax independently sufficiently close to one from below. In each fit retaining ab work in its two-dimensional span. On the Bloch sphere about b, points at dot z = 2F_ab−1 lie on a circle of radius √(1−z²). From a one can attain any chord length strictly between zero and twice this radius, uniformly for our box. Choose the ax chord shorter than the separation bound as well. This realizes x distinctly in the full qutrit fit and after deletion of any unchanged edge. If ax or xb is deleted use the old ab-deleted fit and add a leaf, avoiding finitely many collisions on a latitude.

No unrestricted qubit fits arise for sufficiently small chords. Otherwise take a sequence with chords tending to zero, then a converging subsequence of box values and qubit fits. Its limit identifies a with x, fitting the forbidden old table. This proves the assertion on an open product box. Every vertex deletion removes at least one edge. Iteration gives every subdivision, including all subdivisions of K4. Starting at k=E−n+2 and splitting n−k times yields every intermediate count claimed. Unequal supplied fidelities follow by avoiding finitely many hyperplanes. No size-independent tolerance is asserted.

For completeness 2-connectivity gives E ≥ n. [GC08](https://github.com/proteinfoldingengine/WetLabEngine/blob/4e2c208832078ba25d65c49ca187af5a450a2e8d/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/genesis_collective_gc08/README.md) supplies cycles. For n ≥ 4 each deletion projects onto an open set of qubit fits with at most 2(n−1)−3 coordinates by fixing one pole and a meridian. Summing gives (n−2)E ≤ n(2n−5), hence E ≤ 2n−2.

## Exact exception and replay

Take the diamond K4 minus cd, every supplied magnitude 1/2. In a qubit the Bloch vectors A,B have dot −1/2. Both C and D must equal −A−B by the zero squared norm of each triangle sum. Unrestricted minimum two, strict minimum three. Indeed choose unit representatives a,b with inner product 1/2 and take c,d = (a+b)/3 ± √(2/3) e with e unit orthogonal to both. Every proper triple fits strictly in two, either a trine or two leaves on a latitude. Raising only |ad| to 0.51 puts zero strictly inside that triangle's determinant range, restoring a strict qubit fit (D has a nonzero component normal to the A,B Bloch plane). Arbitrarily small such increases work by the determinant derivative. This falsifies a pointwise strict exclusion.

Run `python3 verify.py` and compare stdout to `expected.txt`. First five rows give magnitudes, determinant bounds and minimum (0 denotes impossible). Remaining numeric rows give n, E, labelled 2-connected graphs and K4-minor hits. The independent branch-set and suppression checks cover sizes 4–6, not the all-size proof. The latitude and wheel arithmetic are controls only.

**Continuation.** Supersedes the conjectural CHECKPOINT.md. Challenge the strict boundary and uniform splitting argument first. Next classify n+3, testing whether every successful graph must be a subdivision of a spanning rigidity circuit. Search for a counterexample with repeated routes between branch vertices. Working R28 only after exact review, then sole coordinator handoff for Atlas, Progress and Space.
