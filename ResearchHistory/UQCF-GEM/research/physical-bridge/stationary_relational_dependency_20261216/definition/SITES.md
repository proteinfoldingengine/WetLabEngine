# A rule can be indispensable even when its local distinction disappears

[Summary](README.md) · [Earlier matching analysis](../origin/MATCHING.md) · [Exact site checks](sites.py)

## 1. Which possible directions survive?

For each binary site take the ordinary lowering $F_i=|0\rangle\langle1|_i$. On an edge impose $F_j\psi=r_{ij} F_i\psi$ with $r_{ij}\ne0$. Read the reverse relation with the reciprocal ratio. This is the homogeneous test without occupation data. The earlier normalization using square roots of actual site occupations requires nonzero occupations. That version cannot use a vacuum solution on a site with positive stipulated weight.

In a connected component, all lowerings of a joint vector are proportional by following paths. Any two distinct lowerings applied together annihilate it because a lowering squares to zero. The vector can have only vacuum and single-site terms. The singleton amplitudes obey $c_j=r_{ij}c_i$. Thus the vacuum is always allowed and a second direction $\sum_i c_i|i\rangle$ is possible precisely when every product of ratios around a cycle is one. Otherwise a nonzero amplitude would equal a different multiple of itself. This forces every singleton amplitude in the component to vanish. The joint space is the tensor product over components.

A connected standalone match therefore keeps its two-dimensional span under joint contraction exactly when its component permits the singleton ray. This concerns the whole set of alternatives. No nonzero site occupation is assumed for any particular state.

For an identifiable **coefficient** there is a related test. Let $P_K$ project onto all joint solutions. Among all nonzero coefficient choices, the equality restricted to the joint possibilities determines its ratio precisely when $F_iP_K\ne0$. In that case

$$
r_{ij}=\frac{\operatorname{Tr}(P_K F_i^\dagger F_j P_K)}
{\operatorname{Tr}(P_K F_i^\dagger F_i P_K)}.
$$

If both restricted lowerings vanish, every ratio satisfies the restricted equation. Inferring a ratio from the joint alternatives also does not tell us whether the equation was primitive or followed along a longer path.

## 2. The existing model and an altered control

The benchmark has two paths on sites 1–16 and 17–33, with $r_{ij}=j/i$. Both paths permit singleton rays. The global space has dimension four. The middle edge of the 16-site path, 8–9, is intrinsically identifiable in the unordered graph. Removing it divides that component into two paths of eight sites. The two directions of the match itself are the vacuum and a ray proportional to $8|10\rangle+9|01\rangle$.

For a control using the same 33 sites, make just two changes elsewhere.

1. Add a 3–11 match with ratio $\kappa(11/3)$, where $\kappa\ne0,1$.
2. Omit the 24–25 match, leaving two paths of eight and nine sites on the right.

The new edge is the only edge joining two vertices of degree three. Removing that edge for identification recovers the unique 16-site path, whose center is still 8–9. Its original ratio $9/8$ is unchanged. The new cycle has a ratio product different from one. Consequently the left component admits only the vacuum, and the two right components admit independent singleton rays.

| Check | Original model | Altered control |
| --- | ---: | ---: |
| Dimension of global possibilities | 4 | 4 |
| Dimension if 8–9 is deleted | 8 | 8 |
| Span at 8–9 | 2 | 1 |
| Is the 8–9 ratio determined by restriction to the joint possibilities? | Yes | No |

In the control, deleting 8–9 breaks the cycle and restores the singleton ray. The match is essential to obtaining the smaller global space even though it acts as zero on every vector in that space. Its location follows from the graph, while the lost direction cannot be reconstructed from the joint states alone.

The normalized two-component bases give an isometry between the two four-dimensional spaces. Extend it to a unitary by completing orthonormal bases on the original sites. All global distinguishability can agree. This is a comparison of two rule sets, with no claim that the original model performs such a change. The omitted match matters. Adding a constraint alone produces a nested subspace, which cannot shrink while keeping its dimension unchanged.

## 3. Negative controls

At $\kappa=1$ the extra equality agrees with the original path and the left ray survives. With all 31 original matches, there are 225 possible additional internal edges. For every one of them the original ratio preserves the full component and doubling it removes the singleton ray in exactly that component. The 272 single cross-group joins all give one connected component permitting the ray. Direct rational elimination on all 512 amplitudes of sites 3–11 gives kernel dimensions two for the aligned cycle, one for the conflicting cycle and two after opening it at 8–9.

The conflicting ratios are a deliberate test of necessity. The original graph contains no such cycle. This example neither requires a physical transition nor derives one.
