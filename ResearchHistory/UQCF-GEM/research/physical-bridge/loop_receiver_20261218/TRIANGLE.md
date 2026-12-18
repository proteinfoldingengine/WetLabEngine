# Smallest loop test and the one-phase boundary

The binary F05 sign product records whether two-alternative correspondences agree around a loop. Represent signs here as phases zero and $\pi$. This is a mathematical comparison. F05 itself supplies neither quantum overlaps nor an output factor.

## Exact three-way test

Take three pure flags with every overlap magnitude $1/2$, absolute cyclic phase $0\le\theta\le\pi$, common unread marginal $I_2/2$ and receiver dimension at least six. The Gram determinant is $(1+\cos\theta)/4$. All phases are feasible.

## Construction and proof

Write each flag as $(|0\rangle V_i|0\rangle+|1\rangle V_i|1\rangle)/\sqrt2$ where $V_i$ has two orthonormal columns in R. Then $g_{ij}=\mathrm{Tr}(V_i^\dagger V_j)/2$ and $\tau_i=V_iV_i^\dagger/2$. For feasibility in six dimensions, take any three unit vectors $x_i$ in $\mathbb C^3$ realizing the Gram. A fixed tensor embedding uses six receiver dimensions via columns $(x_i,0)$ and $(0,x_i)$.

If all receiver states coincide, every frame has the same range. In a common basis rephase each unitary to determinant one. The normalized trace of each relative SU(2) matrix is real, so every cyclic product is real. Conversely a real Gram matrix of rank at most four factors into real unit vectors $q_i$ of length four, padding zeros. Map each to $q_0 I+i(q_1 X+q_2 Y+q_3 Z)$ using Pauli matrices. These unitaries reproduce the real inner products under normalized trace and hide all labels in correlations. For the two real triangle signs, rephase back if needed. More generally a real gauge exists iff every nonzero loop product is real, by making spanning-forest edges positive. The quaternion construction is consistent with [Zhu's work on real-state masking](https://doi.org/10.1103/PhysRevResearch.3.033176).

For one specified pair to agree on R, choose gauge $g_{01}=g_{02}=1/2$, $g_{12}=e^{i\theta}/2$ up to conjugation. Then $V_1=V_0 U$ and the two eigenvalues of U must be $1/2\pm i\sqrt3/2$ by its trace. In this basis let $d_\pm$ be the diagonal entries of the contraction $V_0^\dagger V_2$. Solving the two overlap equations gives

$$
 \max |d_\pm|^2=\frac{2-\cos\theta+\sqrt3\sin\theta}{3}.
$$

Both moduli must be at most one. This suffices in R dimension four by choosing a diagonal compression and completing each column with its own orthogonal residual direction. All pairs are equivalent under permutations and reversal. The inequality gives the following alternatives.

| Absolute phase | What can stay hidden on R |
|---|---|
| 0 or $\pi$ | All three labels together |
| $0<\theta\le\pi/3$ | Any one pair in a suitable realization, never all three together |
| $\pi/3<\theta<\pi$ | No pair, in any compatible realization |

In particular the odd F05 sign need not force a receiver distinction. The middle interval separates a collective obligation from an individually forced pair. No orientation is read out by this argument.

## Actual one-phase R27 data

For the supplied 012 triple in [ONE_PHASE](SCOPE.md), the Gram determinant is $5/243$ and the cyclic product has nonzero imaginary part of magnitude $155/31104$. If all three pure flags have the same E marginal of rank at most two, they cannot all coincide on R, regardless of its spectrum. A simple spectrum would confine them to at most two diagonal directions by the Schmidt argument. A double eigenvalue would give the real-product obstruction above. At rank three the diagonal construction in [section 4](PROOF.md) hides the original entire quartet. Thus a rank restriction matters. This weaker collective conclusion already follows from the input triple alone. It must not be attributed to a further neighboring phase constraint.
