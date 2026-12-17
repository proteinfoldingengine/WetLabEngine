# Shared qubits and the possibility of independence

[Overview and 33-site test](README.md) · [Examples beyond the hypotheses](CONTROLS.md) · [Reproduction](check.py)

## 1. Recovering the structures from an unordered family

Use $A,S,B$ of dimensions $2,2,3$ to construct the example. Write $\mathcal H_X$ for Hermitian matrices acting on X. Take all trace-one positive semidefinite members of the **linear sum**

$$
\mathcal H_{AS}\otimes I_B+I_A\otimes\mathcal H_{SB}.
$$

In the reconstruction only this set of states is given. Small traceless perturbations in either sign about $I/12$ are allowed, so the real span V of all state differences is exactly the traceless part of the sum. Its dimension is $3+3+8+9+24=47$. The family fills the twelve-dimensional Hilbert space in the sense of joint support. Any globally unused dimensions can be discarded first.

Form the subspace

$$
N=\{X\in V\mid i[X,V]\subseteq V\}.
$$

All traceless single-factor operators belong. To exclude the rest, write the AS correlation component of X as $\sum_j a_j\otimes s_j\otimes I$ with independent traceless $a_j$ and traceless $s_j$. Bracket X with $I\otimes t\otimes b$, where t ranges over all traceless matrices on S and b is a fixed nonzero traceless matrix on B, all Hermitian. Only the AS component can contribute to the fully traceless three-factor part. That contribution is $\sum_j a_j\otimes i[s_j,t]\otimes b$. It must vanish, so each $s_j$ commutes with every t. Its trace is zero, hence it vanishes. Exchanging the private sides removes the SB component as well.

Thus N is the direct sum of three simple compact Lie algebras with dimensions 3, 3 and 8, using $i[X,Y]$ as bracket. Its minimal nonzero ideals give the three single-factor traceless spaces without choosing bases. Products of elements of two different ideals are contained in V precisely for AS and SB. S is the unique ideal incident to both edges. Dimensions now distinguish A from B. Adjoining the identity and taking complex matrix algebras gives the two full pair algebras. Their intersection is exactly the single matrix algebra on S. This identifies a common elementary factor and both structures up to internal coordinates. A change of global representation transports the entire reconstruction by conjugation.

The use of algebras to specify subsystems has [standard precedent](https://arxiv.org/abs/quant-ph/0308043). The construction above is an explicit calculation for this family. No assertion about recovering an arbitrary partition from a lone density operator is needed.

**A shared distinction.** For a qubit S informative about A, the real linear map

$$
E\mapsto\operatorname{Tr}_S[(I\otimes E)(\rho_{AS}-\rho_A\otimes\rho_S)]
$$

on traceless Hermitian E is nonzero, since the Pauli matrices and identity span the local Hermitians. Its kernel is proper. If SB is informative, the second kernel is also proper. Two proper linear subspaces cannot cover a real vector space. Thus some common qubit direction gives distinct conditional states on *both* sides. Normalizing E to eigenvalues $\pm1$ gives binary projectors $(I\pm E)/2$. Their probabilities are positive since an informative S cannot have rank one. Existence of such a direction does not select it or implement a measurement.

## 2. A criterion for any pair of support restrictions

Let $C\subset A\otimes S$ and $D\subset S\otimes B$ be arbitrary complex vector subspaces. The joint support is

$$
K=(C\otimes B)\cap(A\otimes D).
$$

Assume $K\ne0$ and admit every density supported there. This is exactly the model of homogeneous linear equations on allowed vectors. It includes equations $L\sqrt{\rho}=0$ on the range of a density. It excludes additional constraints on probabilities, spectra or commutators of the density. A zero intersection means the specified constraints are inconsistent.

**Criterion.** Some allowed state has a product AS marginal if and only if K contains a nonzero vector $a\otimes\xi_{SB}$. The analogous statement holds for SB.

For necessity, a product AS marginal implies $\operatorname{supp}\rho_A\otimes\operatorname{supp}\rho_S\subseteq C$. Pick any nonzero a from the first support and any nonzero $\xi$ from $\operatorname{supp}\rho_{SB}\subseteq D$. The latter vector lies in $\operatorname{supp}\rho_S\otimes B$. Therefore $a\otimes\xi\in K$. The converse follows by normalizing that vector. This proof includes mixed states and uses the elementary fact that a positive density lives inside the tensor product of its marginal supports.

Equivalently let $L_a=\{s:a\otimes s\in C\}$. A product AS marginal is possible exactly when $D\cap(L_a\otimes B)\ne0$ for some $a\ne0$. This tests the local rules directly. It never fixes a joint density.

## 3. A qubit cannot remove both separate possibilities of independence

**Theorem.** Suppose $\dim S=2$, and C and D separately each contain at least one nonzero product vector. If K is nonzero, it contains a fully product vector. The private dimensions can be arbitrary and finite. A separately permitted product density also suffices, since its support contains product vectors.

Choose any nonzero $\psi\in K$. Restrict A and B to the respective supports of this vector's two private marginal states, of dimensions m and n. For a linear functional q on S, write the contraction as the $m\times n$ matrix

$$
M(q)=q_0 M_0+q_1 M_1.
$$

No nonzero functional on a restricted private space annihilates the whole vector. This ensures that the contractions below never give zero.

* If $m=n$, the homogeneous determinant of degree m has a zero at some nonzero complex q. This includes an identically zero determinant and a root at infinity. Take a nonzero right null vector and a nonzero left null vector for this same matrix. Contracting B with the first gives a vector of C annihilated on S by q, hence $a\otimes s$. Contracting A with the second gives $s\otimes b$ in D for the same line $\ker q$. Thus $a\otimes s\otimes b$ works.
* If $m<n$, choose the shared direction s of any product vector in D. Take a nonzero q killing s. A right null vector always exists, so the same contraction gives a matching $a\otimes s$ in C. The product in D may come from outside the chosen vector's private support. This does not affect membership in the original K.
* If $m>n$, exchange the private roles.

**Sharp test for a shared qubit.** Subject to joint feasibility, every state is informative on both sides exactly when, up to exchange, D contains no product vector and C contains no whole plane $a\otimes S$ with $a\ne0$. Indeed the theorem requires at least one side, say D, to exclude all products. Every allowed state must then use rank two on S. The criterion in section 2 reduces a failed AS link to a whole plane in C, which would also suffice to build that failure.

For three qubits even the separate product assumption can be dropped if the conclusion is just that *one* link can be a product. In the unequal-rank cases at least one private rank is one, giving that product directly. The equal-rank case above gives a fully product solution. This is consistent with [Chen et al.](https://arxiv.org/abs/1004.3787) and [Ji, Wei and Zeng](https://arxiv.org/abs/1010.2480) on two-body frustration-free qubit systems. The proof here uses only common subspaces and introduces no dynamical law.

**Relation to conditional dependence.** For these qubit support problems, both links informative for every state is equivalent to all three conditional mutual informations positive for every state. For example, if $I(S:A\mid B)=0$, the [equality theorem for strong subadditivity](https://arxiv.org/abs/quant-ph/0304007) decomposes B into a direct sum of product blocks. A normalized positive-weight block has a product SA marginal and is itself supported in K. The same argument works conditioning on A. Conditioning on a qubit S leaves only an isolated private part or classical one-dimensional S blocks, again giving a failed link in an allowed state. Conversely a failed link gives a private-factor vector by section 2, hence an allowed state with a zero conditional information. The quantifier over *every* state matters. A particular state can have two informative but redundant links.

## 4. Why exact matching of local actions is even more restrictive

Suppose the entire support rule consists of local equalities

$$
X_i^A\psi=Y_i^S\psi,\qquad T_j^S\psi=Z_j^B\psi .
$$

No Hermiticity is required. S is a qubit, and at least one Y and one T are nonscalar. **For any jointly allowed density, both links are informative exactly when its S marginal has rank two.** Rank one factors S out. At rank two, a product AS marginal would put an entire $a\otimes S$ inside the AS solution space. Taking a normalized a matrix element of the first equations would force all Y to be scalar. The argument for SB is identical.

**The equalities cannot require that rank.** Pick any nonzero allowed vector. If its S rank is one, contract the private factors separately to obtain a fully product solution. Otherwise moving the two shared actions to their respective private factors gives

$$
Y_i T_j\psi= Z_j X_i\psi=X_i Z_j\psi=T_j Y_i\psi .
$$

Full rank on S makes each cross commutator zero as a matrix on S. The commutant of a nonscalar two-by-two matrix M is the span of I and M, as seen in either diagonal or Jordan form. Choosing a nonscalar on each side now shows that all the middle matrices commute, including within each family. For an eigenvalue $\lambda$ of a nonscalar middle matrix M, the matrix $M-\lambda I$ has rank one. Acting on the middle index of the vector with this matrix preserves every equation, yields a nonzero vector by full rank and factors S out. This is a proof of existence in the solution space, with no claim the map is physically applied.

If all middle actions in one family are scalar, the corresponding private constraints concern that private factor alone. One can take a product with that factor, giving at least one uninformative link.

## 5. Relative orientation in the original lowering model

On a connected set with shared site S and at least one private site, the private support can be compressed to its vacuum and single ray. In these coordinates the left and right supports are

$$
C=\operatorname{span}\{|00\rangle,|10\rangle+\alpha|01\rangle\},\quad
D=(U_S\otimes I_B)\operatorname{span}\{|00\rangle,|01\rangle+\beta|10\rangle\}
$$

with arbitrary nonzero coefficients. U specifies the identification of the right qubit with the left one. No rotation is performed. The determinant of the coefficient matrix of a left vector with second coefficient v is $-\alpha v^2$. Thus its only product direction on S is the vacuum. On the right it is the line $U|0\rangle$ by the same argument.

By section 3 a joint state is possible **only** if these vacuum lines coincide. If they do, U is diagonal in the displayed basis and its phases can be absorbed in the amplitudes. The vacuum and one single-occupation ray then span the joint support. Misaligning the two vacuum lines eliminates every state. It cannot make informative participation mandatory while keeping the two exact rules consistent.

The script checks this using exact intersections of the two lifted supports. The determinant proof covers arbitrary complex orientations including infinitesimal deviations. Approximate equalities would constitute a different question.
