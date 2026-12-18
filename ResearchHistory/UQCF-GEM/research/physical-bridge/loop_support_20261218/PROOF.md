# What the global relationships fix

Q04-LOOP-SUPPORT · 18 December 2026 · conditional mathematics · independent review pending  
[Source contract](SCOPE.md) · [Controls](CONTROLS.md) · [Exact checks](check.py)

## 1. Occupied span and available capacity are different quantities

Work with normalized pure states and their complex Gram matrix K. Let S be their linear span. The synthesis map X with these vectors as columns satisfies $K=X^\dagger X$, so $\dim S=\mathrm{rank}(K)$. This is invariant under rephasing and determines the span up to isometry. There is no corresponding upper bound on ambient dimension. Adjoining any orthogonal summand preserves every overlap. The span of the projectors also has a fixed dimension, the rank of the entrywise matrix $|K_{ij}|^2$, by the same proof with the Hilbert–Schmidt inner product. Neither span specifies a local division.

**Extension criterion.** For proposed overlaps $g_i=\langle f_i,h\rangle$ with a further normalized ray, the enlarged Gram is positive semidefinite exactly when $g\in\mathrm{range}(K)$ and $g^\dagger K^+g\le 1$, where $K^+$ is the Moore–Penrose inverse. Indeed the unique candidate projection is $XK^+g$, of squared norm $g^\dagger K^+g$. A positive residual $1-g^\dagger K^+g$ requires one orthogonal direction for that candidate. Zero residual fixes the vector in S. A negative residual is impossible. For a block of new vectors with cross overlaps B and internal Gram C, the required number of extra directions is precisely $\mathrm{rank}(C-B^\dagger K^+B)$, provided B has columns in the range of K and that residual matrix is positive semidefinite. This follows by separately realizing the residual Gram. These are costs of specified extensions. The original data do not require that any extension be realized.

**Selection test.** Any unitary $I_S\oplus e^{i\phi}I_{S^\perp}$ fixes the input rays pointwise. A vector with nonzero components inside and outside S sweeps infinitely many distinct rays under these symmetries. Thus a finite set of additional rays determined equivariantly by the input alone cannot contain such an overlapping ray. A continuous admissible family is possible. This argument requires symmetry-respecting finite selection. It does not ban extra directions. Likewise, a prescription for mixed outputs that commutes with every isometric embedding sends inputs with support S to outputs supported on S, by applying it to the inclusion of their minimal representation. That prescription would be a new consistency condition.

## 2. A minimum implied by the overlaps alone

For a Gram matrix K define $m(K)$ as the least dimension of E for which some family of pure flags in $E\otimes R$ has that Gram and the same reduced state on R for every flag. Allow any finite R, any spectrum and any realization. Unoccupied local directions can be removed. This quantity asks what it takes to hide all labels from one subsystem. It does not identify a physical E or R.

If $r=\mathrm{rank}(K)$, then

$$
 \lceil\sqrt r\rceil\le m(K)\le r .
$$

Indeed, with E dimension d the common R density has rank at most d by Schmidt decomposition, so all flags lie in a space of dimension at most $d^2$. Conversely put the entire family in E and hold R pure and fixed. Rephasing, permuting or jointly rotating the given rays leaves $m$ unchanged. Enlarging a family cannot decrease it. Background on [unitary equivalence](https://doi.org/10.1088/1367-2630/ad1a27) and [quantum masking](https://doi.org/10.1103/PhysRevResearch.3.033176). Our minimum concerns one blind margin, distinct from requiring both margins to be fixed.

**Claim for the F18 data.** Write G for the original four-state Gram and K for the five-state Gram with the competing fourth alternative included. Then

$$
 m(G)=2,\qquad m(K)=3 .
$$

Both ranks 3 and 4 give the same lower bound 2 by dimension counting. The increase depends on how the states fit together.

## 3. Four-state realization

Write $A=8/9$, $B=1/24$, $C=5/72$. The four original vectors in order are $u+s v+t w$ for signs $(s,t)=(+,+),(+,-),(-,+),(-,-)$, where

$$
 u=(\sqrt A,(1+i)\sqrt B/2,0),\quad
 v=(0,(1-i)\sqrt B/2,0),\quad
 w=(0,0,i\sqrt C).
$$

They satisfy the unique relation with coefficients $(1,-1,-1,1)$ up to scale. The three displayed vectors are orthogonal for the real part of the inner product. Their lengths are $a=\sqrt{131}/12$, $b=\sqrt3/12$, $c=\sqrt{10}/12$. Also $\langle u,v\rangle=-ib^2$, while w is complex orthogonal to both.

Represent flags by amplitude matrices with E indexing rows, R columns. Their overlaps are $\mathrm{Tr}(F_i^\dagger F_j)$ and R densities are $(F_i^\dagger F_i)^T$. Let X,Y,Z now denote the Pauli matrices. Choose $k=b/a$, $T=\sqrt{(I+kZ)/2}$. Use

$$
 F_{s,t}=(aI-is bZ+it cX)T.
$$

The bracket is unitary because $a^2+b^2+c^2=1$ and the two Pauli matrices anticommute. Each R state is $T^2$. The normalized weighted trace reproduces the displayed norms and products, including $-iabk=-ib^2$. The dimension bound proves minimality.

## 4. Obstruction for the fifth alternative

Suppose E has dimension two and all five R densities are identical. Their common rank must be two because K has rank four. Restrict R to that support and diagonalize the common density. Every amplitude matrix is then $e^{i\phi_j}Q_j T$ for a common invertible positive diagonal T and special unitary $Q_j$. In this paragraph T is inferred from the hypothetical realization, without specifying its eigenvalues.

**Phase locking of the first four.** Every special unitary of size two is a real unit vector in the basis $I,-iZ,iX,iY$. This basis is also independent over the complex numbers. The unique dependence of the first four flags has real nonzero coefficients. After removing T their phased quaternion columns have the same dependence. The real quaternion columns therefore have a one-dimensional complex kernel with a real generator. Their phases must agree modulo signs. Absorb the signs into the quaternions and remove one common phase. Only the fifth phase remains free.

**The plane constraint.** On real quaternion coordinates the weighted inner product is

$$
 \mathrm{Tr}(T^2 Q(x)^\dagger Q(y))=x\cdot y+i\kappa\,x\cdot Jy .
$$

Here $\kappa$ is the difference of the two eigenvalues of $T^2$, and J is skew orthogonal with $J^2=-I$. Multiplication of the displayed Pauli basis gives two skew two-by-two blocks with entries of magnitude one. The imaginary product of u and v forces $\kappa\ne0$. Write their realized real coordinate vectors and w with the same letters. Since w is complex orthogonal to u and v, both w and Jw are real orthogonal to u and v. They span the entire real orthogonal complement of the u,v plane. This complement is J-invariant and hence complex orthogonal to that plane under the weighted product. In particular $|\kappa|=b/a$ by the u,v product.

The unphased fifth quaternion therefore has real projection coefficients onto u and v. Its w and Jw components cannot affect these two coefficients. After restoring its phase, the coefficients $\alpha,\beta$ of the complex orthogonal projection onto the first four flags in the basis $u,v,w$ must satisfy

$$
 \operatorname{Im}(\overline\alpha\beta)=0.
$$

**Data test.** Align G so row zero is real positive, conjugate the 13 entry, restore Hermiticity, and undo the gauge. This gives the previously studied H. Let M contain the first three sector columns. Solve $M^\dagger p=(H_{03},H_{13},H_{23})^T$. The solution is the projection of the fifth flag onto the original span. The pinned Gram fixes its fourth overlap as well. Exact substitution gives

$$
 p=\alpha u+\beta v+\gamma w,\quad
 \alpha=\frac{22327+177i}{22336},\qquad
 \beta=\frac{-22159+9i}{22336},\qquad
 1-\|p\|^2=\frac{59}{89344}.
$$

But $\operatorname{Im}(\overline\alpha\beta)=5907/714752>0$. Thus dimension two is impossible for a blind R. The gauge used for the computation has no physical significance. Any realization of a rephased Gram could be rephased back to give a forbidden realization of K.

**Attainment at three.** Section 3 of the [Q02-LOOP-E proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/e6fc160aae1c43eff17e76d56709394941e1321a/ResearchHistory/UQCF-GEM/research/physical-bridge/loop_complement_20261218/PROOF.md) constructs five flags with this exact Gram and identical R densities on an E of dimension three. Its unused fourth R column can be removed. The pinned calculation in [upper.py](upper.py) is replayed and every Gram entry compared. Therefore $m(K)=3$.

## 5. What follows without selecting a receiver

For any realization with complementary support of dimension at most two, complete blindness of R is impossible. If the occupied four-dimensional global span is itself treated as a full tensor product of two nontrivial factors, both factors must have dimension two. In **every** such split each side must distinguish some alternatives. The full-product condition is extra.

In fact, some pair differs on both sides. Pick two alternatives with different E states. If they have the same R state, any third alternative with a different R state differs from at least one of them on E as well. Yet **no specified pair is compulsory**. For any chosen pair with overlap z one can realize it by two maximally entangled qubit flags $I/\sqrt2$ and $e^{i\arg z}\mathrm{diag}(e^{it},e^{-it})/\sqrt2$, with $\cos t=|z|$ and arbitrary phase at zero. The same two-state Gram extends to a unitary identification of the entire four-dimensional span. Both marginals of the chosen pair coincide.

This result holds across a class of factorizations. It gives no reason for that class to exhaust nature's realizations. The [matched controls](CONTROLS.md) show exactly where the implication fails.

**Robustness as an existence statement.** In any two-dimensional complementary support test, a family with identical R states has effective R rank at most two. Its Gram therefore belongs to the image of the closed set of normalized, R-blind five-tuples in a two-by-two space. This set is compact and the Gram map continuous. The excluded K has strictly positive distance from that image in any matrix norm. This gives a neighborhood of exclusion, without a numerical noise threshold. Likewise the continuous maximum over pairs of the smaller of their two local trace distances has strictly positive minimum on the compact nonempty set of two-qubit realizations of this K. The argument does not choose a pair or construct a physical reader.
