# A retained parent field can carry the erased leaf amount at a cost to exact coarse balance

The archived v15.56 Task 30 code contains a grade-sensitive fine-to-coarse operation. It computes the fine response and averages it over the vertices that retract to each retained parent. On the matched P1 cut, this produces an addressable numerical value at the retained parent that varies with the disappearing leaf amount. No cyclic slots or assigned tensor blocks enter this computation. The original Task 30 driver uses this field in its own response comparison. Its reported mismatch can discard the distinction, and the stock v16.53 worker never sends the field to a co-holder.

[Registration](https://github.com/proteinfoldingengine/WetLabEngine/pull/228#issuecomment-7465575131) · [Original comparator](https://github.com/proteinfoldingengine/WetLabEngine/blob/e2be09c8e16f0c50c42ce3dfb9e5af9356581a4f/ResearchHistory/UQCF-GEM/demos/v15.56-response-selector-obstruction/pruning_response.py) · [Cut residual](P1_CUT_RESIDUAL_PORT.md) · [Prior receiver-only bound](P1_RECEIVER_SCALAR_CUSTODY.md) · [Replay](p1_counting_mean_cut.py) · [Results](p1_counting_mean_cut.json)

## What the original operation computes

Let A be a donor view, v its disappearing leaf, u its parent, and X the remaining donor vertices. P is the P1 ancestral sum. Let C denote subtraction of the mean on the indicated view. The archived solver returns the mean-zero solution phi of the unit-tree equation L_A phi = C_A J. Its counting mean takes the arithmetic mean in each retraction fiber and then centers the result on X. Every fiber in this one-leaf cut is a singleton except the pair {u,v}. Therefore, with S denoting restriction to X,

    average(phi) = C_X S phi + (J(v) − mean(J))/2 · C_X e_u.

The leaf equation supplies the factor phi(v)−phi(u)=J(v)−mean(J). This centering is specific to the old solver; a separately grounded field in the cut-residual study used another source convention.

At fixed total and fixed coarse grade, change the leaf amount by delta and the parent by minus delta. The ordinary coarse grade stays fixed. The exact change in the retained mean field is (delta/2) C_X e_u. For at least two remaining vertices this is visible after gauge centering. It vanishes on a singleton. In contrast, the centered restriction C_X S phi is identical across these inputs.

**The price of using the same field to store this amount is a measurable balance defect.** Summing the fine vertex equations over each retraction fiber cancels its internal edges and gives L_X S phi = P C_A J. The mean field's defect in that same equation is

    L_X average(phi) − P C_A J = (J(v) − mean(J))/2 · L_X e_u.

A connected coarse tree determines the solution of its balanced equation up to an additive constant. Consequently any retained field obeying that equation exactly carries no gauge-independent distinction on the erased one-leaf fiber. One could retain a separate residual or change the response law. Neither occurs in the verified stock membership call. This uses the consistent centered source from the earlier [pruning consistency audit](https://github.com/proteinfoldingengine/WetLabEngine/blob/e2be09c8e16f0c50c42ce3dfb9e5af9356581a4f/ResearchHistory/UQCF-GEM/demos/v15.56-response-selector-obstruction/PRUNING_CONSISTENCY_AUDIT.md); numerical comparisons to a differently centered coarse source would confound that test.

## Same seven-site relay, exact source and consumer controls

On the original 95/47 relay, cut 4 removes leaf 4 of role 0. Its donor view changes from (0,1,4,6) to (0,1,6). Starting from the unit source (1−a)e1+a e4 and replaying original projections on losses and zero gains gives that same donor grade before the cut. The full pair of bare chart grades after the cut is identical across all 65 values a=0,1/64,…,1. Applying the pinned old comparator to that donor's pre-cut grade gives, on the coarse sites in order 0,1,6,

    averaged field = (−a/6−1/24, a/3+1/3, −a/6−7/24).

The parent-to-root difference changes with a. The root-to-site-6 difference is always 1/4. Their ratio determines a even after the original unit-norm normalization: twice a plus 3/2 equals (field[1]−field[0])/(field[0]−field[6]), where brackets denote physical site IDs. This decoding is for the stated source family. The test found one centered restricted field, one ordinary joint post-cut chart state, and 65 distinct normalized mean fields. Reversing the two view presentations independently of the original site names and renaming prefix keys preserves the result when rows are identified by site.

The historical driver computes the distance between the two normalized response vectors, not the full coarse array as a public result. On the matched family the cosine is positive and its square is

    (20a+23)^2 / (28(16a^2+32a+19)).

The two positive amounts 1/8 and 37/92 give the exact same mismatch (about 0.033947102122). At a=1/4 the mismatch is zero despite a positive lost grade. The scalar summary cannot serve as a general carrier. The original four built-in cases were run separately: the actual returned mean arrays are passed directly into the original ray calculation, and the public result reports mismatches and summary metadata. The P1 relay is an additional input to these unchanged functions, not a fifth case launched by that driver.

All eight loss shapes of the stock relay passed the exact rank-one contrast and centered-restriction controls. All 40 balanced-load tests agreed with the defect formula. The formulas above were also checked by a separate exact rational Laplacian solve at cut 4. NumPy checks of the historical floating-point code used absolute residual checks together with symbolic identities for the reported alias and zero.

## What happens to the address in a batch

If several fine leaves are deleted together into retained parents, a source contrast transferring one unit from a parent to a deleted child produces the potential contrast of one unit on that child, up to a constant. Its averaged output is C_X e_u divided by the total size of that parent's retraction fiber. Two deleted siblings therefore have identical contrast columns. If b different parents receive deletions, the rank is b when another retained vertex is untouched, and b−1 when all retained vertices receive deletions. The latter loss of rank is precisely the centering freedom. This result is for simultaneous terminal-leaf deletions with parents retained. The replay checks all 31 nonempty subsets of the five leaves of the seven-site tree and a separate example in which every retained vertex receives a deletion. A batch mean can preserve parent totals without preserving which sibling was the source.

## Scope

Task 30 is an inherited comparison of two pruning conventions. Its mean field is computed, used and then omitted from the driver's public return. The accepted coarse-balance identity belongs to retained-vertex restriction. The P1 support worker supplies the event shape in the replay, while the experiment supplies the pre-cut donor grade to the earlier comparator. No native invocation, cross-chart write, or persistence of this mean at the actual P1 loss has been observed. The evidence identifies an existing amount-sensitive pruning operation and specifies exactly what fails if it is identified with the balanced coarse field.

From this directory run `python p1_counting_mean_cut.py` and compare stdout with the adjacent JSON. Independent scientific review requested.
