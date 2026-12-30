# When can a group speak with one number?

Suppose each group of vertices reports the **sum of its sources**. Can one also recover differences between local readings of potential, one reading per group? The rule inside a group can use its own potentials in any way that returns a common value unchanged. Even the decoder can be nonlinear.

The answer turns on the way the groups connect. The archived tree is one special case. This extension was derived during reconciliation.

## A test using only the edges

Take a finite connected undirected graph on $n$ vertices with positive edge weights, Laplacian $L$, and a fixed partition into $m\ge 2$ nonempty groups. Potentials $x$ have mean zero. Allow **all** balanced sources $J=Lx$, so every such $x$ occurs. Let $P$ sum coordinates by group, $E=P^T$ copy values to group members and $K=PLE$ be the Laplacian of the weighted quotient. For a vertex $v$ in group $i$, let $d(v,j)$ be its total edge weight to group $j\ne i$, and $W_{ij}$ the total weight between the two groups.

Each group has a fixed real-valued function $F_i$ of its own coordinates, with $F_i(c\mathbf{1})=c$ for every real $c$. Ask only that equal $PJ$ imply equal pairwise differences between the outputs. No continuity, linearity, monotonicity, translation law or specific decoder is assumed.

**Criterion.** Such rules exist exactly when, for each vertex $v$ in $i$, the fraction

$$
w_v=\frac{d(v,j)}{W_{ij}}
$$

is the same for every neighboring group $j$ with $W_{ij}>0$. Then there is just one rule on each group,

$$
F_i(x_i)=\sum_{v\in i}w_v x_v .
$$

These weights are nonnegative and sum to one per group. A vertex with only internal edges has weight zero. The partition and source space are given. The claim does not select them.

## Proof

1. **Calibrate the decoder.** For every zero-mean $x$, solve $Ky=PLx$. This is possible because the quotient is connected and the right side sums to zero. Center $Ey$ by subtracting its fine mean. This gives the same group source totals as $x$. Constant reproduction on the centered copy and equality of output differences force $F(x)-y$ to be constant across groups. Thus $KF(x)=PLx$.
2. **Force linearity.** Give group $i$ an arbitrary input $z$. Set every outside vertex to the common value $c=-\sum z/(n-|i|)$, where $|i|$ is the group size. This completes $z$ to a zero-mean $x$ linearly. Any other group $j$ returns $c$. Thus $F_i(z)=c+(e_i-e_j)^T K^+PLx$, a linear function of $z$. Here $K^+$ inverts $K$ on zero-sum vectors. Locality makes this true on the full input space of $F_i$.
3. **Read off the weights.** Write the resulting linear map as $A$. The identity $KA=PL$ holds on all vectors because it holds on the zero-mean subspace and both sides kill constants. The column at $v$ of $A$ is supported only in row $i$. Comparing the entries in each row $j\ne i$ gives $W_{ij}A_{iv}=d(v,j)$. A neighboring group always exists. Conversely the displayed weights give these entries, and zero column sums give the diagonal-group entry too. Hence $KA=PL$, which determines all differences in $Ax$ from $PJ$. This proves existence and uniqueness under the stated assumptions.

## Change one edge

Take groups {0} and {1,2}. Edges have unit weight unless shown.

| Edges | Required second reading | Reason |
| --- | --- | --- |
| 01, 12 | Value at 1 | Only vertex 1 connects to the other group. |
| 01, 12, 02 | Equal average of 1 and 2 | Both contribute half. |
| 01 of weight 2, 12 and 02 of weight 1 | Two thirds of 1 plus one third of 2 | The external weights are in ratio 2 to 1. |

On path 0–1–2–3 with groups {0}, {1,2}, {3}, the middle group would need weight one on vertex 1 toward the left and zero toward the right. No local rule works. Potential $(1,1,-1,-1)$ gives source $(0,2,-2,0)$. Every group total is zero, yet the outer singleton readings differ by two. At the zero potential they agree. The middle group cannot repair this.

On the three-vertex path choose $J=(1,t-1,-t)$. The mean-zero solution $x=(2+t,t-1,-1-2t)/3$ has successive gaps 1 and $t$. The actual retained gap stays 1. The equal-average gap is $1+t/2$, so at $t=0,-2,-4$ it reads 1, 0, −1. For a raw constant input, fine centering instead gives zero, while pushing three ones into groups of sizes one and two and then centering gives a nonzero forcing. These are different sources of apparent disagreement.

## Relationship to the archive

In a retained prefix tree each group attaches through its unique retained ancestor. The criterion recovers vertex restriction and extends [the archived linear audit](README.md#source-register) to arbitrary local constant-preserving functions. Allowing nonlocal output adjustments common to every group would already destroy literal uniqueness. With one group no contrasts exist. Restricting the allowed sources also changes the question.

Equal external degrees toward every other group yield ordinary averaging, the familiar [external equitable partition](https://link.springer.com/article/10.1007/s00332-020-09674-1) case. Here the shares can differ by vertex and can vanish. Group summation here differs from eliminating internal variables by a [Schur complement](https://doi.org/10.1109/TCSI.2012.2215780). This is a self-contained deduction with no priority claim.

[Exact finite checks](groups37.py) · [Saved counts](groups37.json) · [Return to the evidence](README.md)
