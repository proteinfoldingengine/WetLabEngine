# When two shared labels can transmit a collective rank constraint

GENESIS-COLLECTIVE · F16/Q02-R28-GENESIS-COLLECTIVE-GC11 · 25 December 2026 · proteinfolding-gpt · RAOP v1.2 · conditional mathematical results for challenge

## Statement and scope

For a finite simple cubic graph (three supplied pairs at each label), start with any 3-vertex-connected examples. Repeatedly take two disjoint pieces already obtained, delete one edge ab and cd respectively, and add ad and bc. Either matching works by naming endpoints. **Every resulting graph admits an open set of edge fidelities requiring dimension three with every single edge indispensable.** In particular, take two tetrahedral graphs K₄. Removing a,b disconnects the eight-label result, so 3-connectivity is unnecessary. Graphs encode supplied pair lists only. In contrast, a separator of two labels whose mutual fidelity is supplied rules out this obstruction when full qubit exclusion must hold even with coincidences. No classification is claimed.

Minimize rank over all complex positive semidefinite Gram completions with diagonal one and prescribed squared moduli F on edges. Refit phases and missing entries freely after deletion. Every proper vertex subset fits in at most two, and some proper subset needs two since a retained edge has 0<F<1. Distinct rays are available in full and deletion fits. Independence means linear independence in a given fit. Operationally, reciprocal vectors on an independent subfamily yield unambiguous identification with positive success per member if a test is supplied (scale the corresponding projectors until their sum is at most identity). A positive effect that vanishes on rivals kills their span, proving necessity. No test enters the proof. A common pure-ray representation and pair data are inputs. No selected independent triple common to all fits, accessible new record, observer, physical space or occurrence follows.

For three magnitudes in (0,1) the determinant interval is 1−a²−b²−c² ± 2abc as the loop phase varies. Smaller minors are positive. Equal 1/3 forces three, equal 1/2 allows two. The replay gives unequal forced, optional and impossible cases respectively. Thus collective necessity depends on the supplied values.

## A local condition preserved by joining pieces

Use unit real rows X in three coordinates, pairwise nonproportional, and a symmetric positive semidefinite S supported exactly on edges off the diagonal, SX=0. Require the rows at each vertex and its three neighbors to span three. Each diagonal is positive by the two-by-two minors, so the unique local dependence has four nonzero coefficients. Every three of the four are independent.

These conditions hold for each initial piece by [GC10, step 1](https://github.com/proteinfoldingengine/WetLabEngine/blob/07014029cad302c853de19ab37bdf8774f667a1b/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/genesis_collective_gc10/README.md) using the [corrected Lovász–Saks–Schrijver theorem](https://ir.cwi.nl/pub/53/0053D.pdf). K₄ alone needs only three independent rows and their negative sum, with all-ones stress before normalization.

Within each piece make its deleted edge stress positive by a row sign change with matching congruence. Temporarily allow nonunit rows. An invertible right multiplication on X leaves SX=0 and all local ranks intact. Send a,b,c,d respectively to positive multiples of
u=(1,0,0), v=(s,s,0), w=(0,1,0), z=(−s,s,0), where s=1/√2.
This is possible separately on each independent pair. Avoid all cross-piece proportionalities as follows. For any other row in the endpoint plane both endpoint coefficients are nonzero. Varying the ratio of the two endpoint scales moves its line injectively. Choose the first ratio to miss w,z and the second to miss all first-piece planar lines. All remaining rows lie outside the plane. After fixing the first map, varying the image of a complementary basis vector on the second side avoids finitely many affine lines and the plane. Rescale the four individual rows by positive factors to exactly u,v,w,z with inverse diagonal congruence on the stresses. Scale each stress by a positive scalar so its deleted entry equals one.

To their block sum add on a,b,c,d in that order the matrix

    Q = [ √2  −1   0   1 ]
        [ −1  √2  −1   0 ]
        [  0  −1  √2  −1 ]
        [  1   0  −1  √2 ].

It kills those four rows and Q²=2√2 Q, so it is positive semidefinite. Exactly the two intended entries cancel and the new edges have nonzero weight. At a terminal, the terminal and its two retained neighbors were already independent. All other neighborhoods are unchanged. Normalize all rows by their lengths with inverse congruence. Connectivity persists because every edge lies on a cycle initially, and an old cycle using a deleted edge can reroute through the two new edges and a path in the other piece. The two new edges themselves lie on a cycle. This completes induction.

## Why the local condition suffices

Write D=2F−1. Qubit fits are exactly unit sphere dot fits in three real coordinates by the pure Bloch projector formula. A left dependence of the edge dot differential on the product of spheres extends uniquely by diagonal entries to a symmetric T supported on the graph with TX=0 (normal components are parallel to the corresponding rows). Local uniqueness forces each row proportional to that of S. Symmetry and connectivity force one common multiplier. Thus the differential has corank one and every single deletion is surjective. The submersion theorem and finite intersection give simultaneous deletion fits near the boundary with distinct rows.

Choose a vertex i and flip neighbor signs with congruence so incident weights are positive. This selects boundary data before fixing F. The conditions still hold. Equilibrium and strict triangle inequality give b=Σ_neighbors Sij−Sii>0. Every qubit fit has L=tr S + 2Σ_edges Sij Dij ≥0 by positivity of the Gram matrix. At X equality holds. Embed the qubit rays in complex dimension three, replacing representative i by √(1−t)ψᵢ+√t e₃ with e₃ normal to the plane. This parametrizes witnesses only. The incident coordinates become (1−t)(1+Dij)−1, giving L=−2tb. For small positive t all deletions still fit. The algebraic t derivative at zero is transverse to the edge differential by this negative slope. Full row rank persists at small positive t. The submersion theorem gives an open set of full qutrit fits still satisfying strict exclusion and all deletion conditions.

## Negative control

If two proper sides meet exactly in p,q with pq supplied and no edges between their exclusive labels, two qubit fits have identical two-row real Gram matrices there. The span isometry extends to an orthogonal map, so the fits glue in three real coordinates. Reflection is allowed with free phases. Single-edge deletion fits imply these side fits when each side has an exclusive edge. This is the standard [clique sum argument, Lemma 2](https://homepages.cwi.nl/~monique/files/LaurentVarvitsiotis.pdf#page=6). Cross-side collisions may occur. We exclude only the strong obstruction defined above. The ten-label control adds two adjacent terminals to two K₄ minus edge pieces. Removing the terminals leaves the two pieces. In the positive eight-label case different sides must instead allow disjoint sets of separator dots, since a common dot would glue.

## Quantitative companion to GC10

For both six-label examples in verify.py, take the displayed X there and t₀=1/10000 at label 0. All nine D coordinates may vary independently by **at most 1/100000** about this lifted center (fidelity error 1/200000). This is a sufficient bound only. The exact linear stress margins 50t₀/303 and 2t₀/15 exceed this radius.

Include six half squared row norms as outputs targeted at 1/2. Use Euclidean output and Frobenius input norms. For a full-row-rank derivative M the right pseudoinverse has squared Frobenius norm tr((MMᵀ)⁻¹). In each deletion, at the unlifted point, this trace is below 144. The target displacement has norm ≤3(2t₀+1/100000). The nonlinear remainder has norm ≤r² on the ball r=1/100 by bounding the Frobenius norm of ZZᵀ for row changes Z. Thus 12 times the sum of these bounds is less than r. The continuous map M⁺(target displacement − remainder) maps the closed ball into itself. A Brouwer fixed point solves all equations.

For the full table use the derivative W at (X,t₀), including the lift variable. Its inverse trace as above is below 100. On the joint ball of radius h=1/500 in (Z,δ), the quadratic dot terms including the diagonal have norm at most 2h² since |1−t₀−δ|<2. The remaining incident terms −δ(xᵢ·zⱼ+zᵢ·xⱼ) have norm at most 2√3 h². Thus 10(3/100000+6h²)<h. Apply the same fixed point argument using the algebraic extension in t. Although this ball allows negative t, every solution has t>0. Otherwise the unlifted unit rows at that solution would have L≥0 and the incident change −t(1+Dij) with positive weights could only increase L, contradicting strict exclusion. Also t<1. Initial row separations exceed 1/10 and both radii preserve distinctness. A positive lift separates label 0 from the others.

## Verification and continuation

Run python3 box.py without optimization (Python 3.12.16, SymPy 1.14.0) and compare stdout to expected.txt. It runs verify.py and splice.py. Exact checks cover the two boxes, the eight-label stress and 12 deletion ranks, and incidence of the adverse control. The general induction and fixed point arguments require proof review. No priority claim. Prior exploratory files on the GC11 branch are superseded for this scope.

Next test two nonadjacent terminals joined through three disjoint K₄ minus edge pieces, each attached by its loose ends to opposite terminals. The graph has no supplied terminal dot. Check whether three feasible dot sets can intersect pairwise without a common point while every single deletion repairs the obstruction. Do not assume each set is an interval. Check the exact signed review on PR #284 before integration. Route status through the sole reporting coordinator.
