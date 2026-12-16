# A cover change with an unresolved leaf

The nine-state example concerns local membership and the availability of a future trigger. Its cover number cannot change within the unresolved sector. This check asks separately whether the existing [star cover](https://github.com/proteinfoldingengine/WetLabEngine/blob/861168bda0e28cc4b938981a0ed85cb3cce3d313/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_relational_consequences/STAR.md) can change when the chart already has three leaves. We use its own 27 chart directions from start to finish. This calculation supplies no workspace to the two-leaf example.

## Same rule for two fixed sizes

Take the entire stock withdrawal matrix C from charts with exactly two shared leaves to charts with exactly one. Let $W=C(C^\dagger C)^{-1/2}$ on the source space. The columns are linearly independent for the two sizes tested. Extend W by zero outside the source space. With $J=W-W^\dagger$ use $U=I+J+J^2$. The orthogonality of source and target spaces makes U unitary. It maps the source to its image by W, the image back by $-W^\dagger$, and fixes the complement. It commutes with branch permutations and holder exchange. All terminals stay fixed.

For two leaves C is a column of four ones and W is the unit uniform sum. This recovers the main example. For three leaves this normalization mixes inputs and includes matrix elements that a bare single withdrawal cannot implement. Selecting these two levels and taking the polar factor are supplied modeling choices. No terminal trajectory, tagged completion or external workspace is needed by the resulting state transformation.

## Three-leaf result

Label the six source charts by the index of their only definite leaf and its holder. For example 133 has the first leaf at holder 1 and the others shared. All sources have cover one. Among the twelve targets the cover is two precisely when the definite leaves have opposite holders. Let P project onto those targets.

Put $A=\mathbf1\mathbf1^T-I_3$ with a three-component ones vector and let X exchange the two holders. Each input has four arrows and two of them lead to cover two. For different definite indices the two inputs have one common target. That target has cover two exactly when the two input holders differ. Distinct assignments at the same index have no common target. Thus

$$
C^\dagger C=4I_6+A\otimes(I_2+X),\qquad
C^\dagger PC=2I_6+A\otimes X .
$$

These matrices commute. The first has eigenvalues 8,4,4,4,2,2. Evaluating in the X eigenbasis gives

$$
W^\dagger P W=I_6/2-A\otimes(I_2-X)/8.
$$

The two states $(|133\rangle\pm |323\rangle)/\sqrt2$ have identical chart probabilities, one-leaf states and one-holder states. Both terms differ in two leaf coordinates and both row coordinates. The cross entry above is 1/8, giving cover-two probabilities **5/8 versus 3/8**. Every output component has one unresolved leaf. A partial rotation with transfer probability p multiplies both probabilities by p, since the remaining source part has cover one.

## Symmetric preparation control

Put $D=A/4$ and $|D|=\sqrt{D^2}$. Another matched pair is

$$
\rho_\pm=(|D|\otimes I_2\pm D\otimes X)/2 .
$$

These are exchange-invariant density operators of orthogonal supports. Their difference connects different leaf indices with different definite holders, so each local marginal agrees. The same W gives probabilities 5/8 and 1/4. This gap of 3/8 is sharp for matched one-leaf and one-holder marginals on these six inputs.

To see sharpness, group the basis by holder. The individual holder states fix both within-holder blocks of the input difference. Individual leaf states fix the diagonal entries in the cross-holder block. Hence the difference has off-diagonal blocks B and its adjoint only, with B having zero diagonal. Its trace norm is twice that of B, giving $\|B\|_1\le1$. The response gap is $|\operatorname{Re}\operatorname{Tr}(AB)|/4$. Since B has zero trace, replace A by $A-I_3/2$ whose operator norm is 3/2. Trace norm duality gives the bound 3/8. The displayed states attain it.

[Replay](cover.py) · [Output](cover.txt)
