# Motion of the joint state with stationary marginals

Conditional theorem and numerical witness. Use the [corrected raw two-column model](relational.md). A denotes the later token and pointer together, B denotes the earlier carrier. This partition and access to the joint density operator as a mathematical description are premises.

## One state

For a density Y on A tensor B, choose a normalized product v=a tensor b maximizing <v|Y|v>. A maximizer exists by compactness. In fact any stationary product with positive expectation λ works if it is not an eigenvector. Set H=|v><v| and w=Yv−λv.

Stationarity under real and imaginary variations of each factor separately implies w belongs to a-perp tensor b-perp. Therefore both partial traces of |v><w| vanish. Under the fixed unitary exp(−isH), the change in Y is exactly

    (exp(−is)−1) |v><w| + its adjoint.

Both marginals remain fixed at every parameter. The joint trace distance is 2 |sin(s/2)| ||w||. The Frobenius norm of [H,Y] is √2 ||w||. When w is nonzero the state must change for any s outside multiples of 2π under this chosen law. On each local factor an isolated projector phase would not generally preserve the marginal. The stationarity proved here is of both reduced states throughout joint evolution.

In the focused original history the support is spanned by orthogonal products a1 tensor n and a2 tensor z, where a1 and a2 include the same token and orthogonal pointer rays. The carrier rays have overlap 1/√3. A linear combination with both coefficients nonzero has Schmidt rank two. Only the two column rays are products in the support. The corrected raw coefficient matrix has nonzero cross entry and both column norms are positive, so neither column is an eigenvector. Thus every positive stationary product, including any maximum, has w nonzero. No fitted target exchange is needed for this existence proof.

The replay alternates top local eigenvectors until the stationarity equations are satisfied numerically. No global optimality or uniqueness is needed or claimed. At π the joint trace distance is 0.34481248 and the negativity (sum of absolute negative partial-transpose eigenvalues) changes from 0.15284444 to 0.15840321. The latter excludes a mere pair of local basis rotations. A local sum of the two lifted marginals also moves the joint state but preserves negativity. The new projector uses the A/B factorization and lies outside the previous state-only covariance premise.

## One fixed law for the whole focused code

Suppose a single quantum channel on AB preserves both marginal states for every density on the two-column span. Each product column must be fixed, since its two pure marginals have exactly one joint extension. An isometric realization then sends each column to itself times an environment vector, with phases absorbed into that vector. On the cross operator between the columns the channel thus multiplies by the environment overlap. Tracing out B gives |a1><a2|/√3, nonzero. Preservation on superpositions forces the overlap to equal one by linearity. Consequently the channel fixes the entire code, including correlations with references. This covers deterministic open channels as well as Hamiltonian evolution at any fixed parameter. It does not assume the two actual preparations span the density space. The requirement on all code states is stronger.

## Limits and reproduction

The product extremization is a proposed prescription from an exact density description, not an inherited physical operation on one sample. The parameter is a diagnostic phase. No rule selects the prescription, its sign, strength or initiation. Applying it separately to two quiet preparations also produces motion. The same focused reflection applied to the individual input columns changes their marginals. Neither test establishes a selective native interaction. The comparison with the diagonal coefficient control removes input coherence but also changes the later marginal.

Run OPENBLAS_NUM_THREADS=1 python jointflow.py in this directory. See jointflow.txt. The script imports relational.py and its hash-checked stock module. Independent review pending.
