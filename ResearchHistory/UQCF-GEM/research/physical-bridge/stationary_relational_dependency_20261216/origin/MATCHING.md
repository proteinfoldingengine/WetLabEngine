# What the existing matching equations can force

[Summary](README.md) · [Capacity proof](BOUND.md) · [Original site equations](../sharing/SITES.md) · [Checks](check.py)

## 1. One local equality per pair cannot exclude independence

Use a finite simple graph. Each vertex v carries a finite-dimensional quantum space of arbitrary size. For each unordered edge e joining v and w impose one exact equation

$$
X_{v,e}^{(v)}\psi=X_{w,e}^{(w)}\psi .
$$

Superscripts specify which factor of the tensor product an operator acts on. The linear operators need not be Hermitian, invertible, normal, equally scaled or chosen in a common basis. Require only these equations on every vector in the allowed support. There are no fixed state weights or additional density constraints.

**If any joint vector exists other than zero, a fully product solution exists.** Choose such a vector $\psi$. Restrict each vertex to the support $R_v$ of its reduced state on that vector. Every incident operator preserves this support. In fact the support is spanned by contractions against the other vertices, and an application of the operator can be moved to the opposite vertex before contracting.

Two edges from v to different neighbors have commuting local actions on $R_v$. On $\psi$ move each action to its respective opposite endpoint. Actions at those two distinct endpoints commute, giving $[X_{v,e},X_{v,f}]^{(v)}\psi=0$. Contraction proves vanishing on $R_v$. This argument would fail for two equations with the same opposite endpoint.

On the tensor product of all $R_v$ the restricted actions therefore commute, and each preserves the common solution space there. It contains $\psi$. Commuting complex matrices on a nonzero finite-dimensional space have a common eigenvector, as seen by successively restricting to invariant eigenspaces. Take such a solution. The two eigenvalues on each edge agree. On a vertex, every vector in the local support of this solution has the required simultaneous local eigenvalues. Choose a nonzero one at each vertex. Their tensor product obeys every equation.

The proof includes networks with loops. Adding more edges between distinct pairs cannot defeat it while preserving joint consistency and the one-equation assumption.

## 2. Several matches on the same pair

Allow several matching equations on each pair. Let an edge e be a bridge, so removing that pair of vertices' connection disconnects its endpoints. Stack all the matching differences into a matrix M. Let $J_e$ be the stack of all local commutators between actions on this pair at one endpoint, extended by the identity elsewhere. An empty stack imposes no restriction. Assume $\ker M\ne0$.

**Exact bridge test.** In this model the endpoints must be informative about each other in every allowed state precisely when

$$
\ker M\cap\ker J_e=0.
$$

If the pair is a product in an allowed density, the tensor product of its two marginal supports satisfies each matching equation. Taking a matrix element on one endpoint shows the opposite action is scalar on its local support. All the pair commutators annihilate every vector in the support of the joint density.

Conversely take a nonzero vector in the intersection and restrict to its occupied local spaces as above. The pair actions commute there on the tested endpoint. They also commute at the other endpoint because transferring two actions across the pair reverses their order on the vector. All pair actions commute with the remaining incident actions by the distinct-neighbor argument. Choose a joint eigenvector of the pair actions inside the nonzero restricted solution space. The eigenvalues again match on the two sides. After specifying those eigenvalues, the remaining constraints are internal to the two disconnected sides. Taking nonzero contractions on each side and tensoring the results gives a solution across this cut with independent endpoints. Other disconnected components can be included on either side.

On the two-link path AS, SB, both links are bridges. Each needs at least two actions whose commutator cannot vanish on any joint solution. The presence of a nonzero commutator somewhere in an unused subspace is insufficient. No order of physical actions is postulated by these algebraic products.

### Exact controls

Use the [four equations of the earlier three-level example](../participation/CONTROLS.md#matching-local-actions-suffices-to-specify-the-two-planes) with both coefficients one. Number the two displayed equations on each side 1 and 2. Here $E_{ij}=|i\rangle\langle j|$.

| Equations retained | Joint kernel dimension | AS test kernel dimension | SB test kernel dimension |
| --- | ---: | ---: | ---: |
| Both on both sides | 1 | 0 | 0 |
| Both on AS, just $E_{01}^{B}\psi=E_{02}^{S}\psi$ on SB | 1 | 0 | 1 |
| Equation 1 on each side | 3 | 3 | 3 |
| Both on AS, equation 2 on SB | 2 | 1 | 2 |
| Equation 2 on AS, both on SB | 2 | 2 | 1 |

All entries use rational elimination on the twelve vector coefficients. The second row requires correlation on only the left. Its solution is proportional to $(|00\rangle+|11\rangle)_{AS}|0\rangle_B$. A failure of full independence alone does not prove that both links participate.

## 3. Application to the original 33 sites

For the test without a prescribed occupation, each original homogeneous equation has a scaled lowering at each endpoint. For a connected group take arbitrary nonzero $c_i$ and identify $F_i/c_i$ along edges. The tensor product of the local vacua solves every equation. Any admissible double occupation is ruled out since matching propagates and $F_i^2=0$. The remaining singleton amplitudes have fixed ratios. On any connected side with a shared site S and at least one private site this gives the two-dimensional span of the vacuum and one shared excitation ray. Both local product options use the vacuum line on S. The [earlier alignment calculation](../participation/PROOF.md#5-relative-orientation-in-the-original-lowering-model) shows that distinct vacuum lines would eliminate every solution.

With a consistent join, the common S span is two-dimensional across the joint alternatives. Thus $c=d=s=2$. This attains the independence ceiling, with one vacuum solution and other informative solutions. A count of all available directions therefore does not require nonzero occupation. The 31 original within-group matches, 272 possible single cross joins and the original state with independent groups at fixed positive site data are checked in the parent replay.

The zero-occupation argument applies to homogeneous equations with fixed nonzero coefficients. The older normalization by measured or stipulated square roots of occupations is undefined at zero. The two-group product at positive occupation concerns independence across the groups, not a claim of independent sites within either group.
