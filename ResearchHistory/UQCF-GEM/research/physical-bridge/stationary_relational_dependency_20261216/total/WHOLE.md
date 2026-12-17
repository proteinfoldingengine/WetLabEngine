# What is intrinsic without a supplied division into parts?

[Overview](README.md) · [Site calculations](SITES.md) · [Earlier rule-identification test](../definition/IDENTIFICATION.md)

## 1. A criterion without a physical reconstruction procedure

Take finite-dimensional complex quantum theory. A candidate assignment to a whole must transform consistently when the whole is changed by a common unitary change of representation. In particular every unitary preserving the total data must preserve an individually determined object. If such a unitary exchanges two relationships, their unordered pair can still be determined.

This is a necessary test. A small symmetry group can leave many possible structures fixed. To prove uniqueness one must show that all realizations satisfying the same stated conditions agree. A calculation establishing that fact need not be performed by an agent inside the system. The algebraic treatment of tensor factors has [prior precedent in Zanardi, Lidar and Lloyd](https://arxiv.org/abs/quant-ph/0308043). We assume no physical measuring device or intervention.

**A bare subspace fails the test.** A single density or any mutually commuting set of densities has a common eigenbasis. Rephasing just one of those rays preserves the data. A family consisting of every density supported on K also has this symmetry as a set, by choosing a ray inside K. Here a real phase parameter denotes choices of coordinates, without an elapsed time.

No nontrivial tensor division can be preserved by every such phase. To see this, a continuous family fixing a division must preserve each factor algebra individually. The same holds for any finite unordered collection because a continuous permutation is constant. An infinitesimal generator preserving the first full matrix algebra must be of the form $H_A\otimes I+I\otimes H_B$. Indeed expand the generator using the identity and traceless basis elements on B. Commuting it with every operator on A forces every coefficient of a traceless B basis element to be scalar on A. The eigenvalues of the resulting local sum form a grid of sums of the two local spectra. Opposite corner sums agree on every rectangle. A rank-one projector has exactly one eigenvalue one and the rest zero, contradicting this identity when both factors have dimension at least two.

Thus even an entire support, with all of its inner products, cannot by itself specify a unique nontrivial division. This argument concerns the support alone. A family with additional restrictions has a potentially smaller symmetry group.

## 2. Even two named global constraints can leave the participants ambiguous

We strengthen the input to two specified orthogonal projectors, their intersection as an allowed space, and all densities supported there. The projectors need not commute. One private system A and even the three label projections of a shared system S can be held fixed. The issue is which coherent degrees of freedom belong to S and the other private system B.

In first coordinates the dimensions are 2, 3 and 2 in ASB order. Put $a_0=|0\rangle,\ a_1=|1\rangle,\ a_2=a_0+a_1$ and let $s_i$ be the three orthonormal shared labels. With X and Z the Pauli matrices define

$$
T=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
C=\operatorname{span}\{a_i\otimes s_i\}_{i=0}^2,
\quad
D_M=\left\{\sum_i s_i\otimes b_i:\ b_0+Zb_1+M b_2=0\right\}.
$$

Take the global projectors onto $C\otimes B$ and $A\otimes D_T$. For general M in the two choices below, the intersection has the form

$$
\psi_M(w)=a_0s_0 w+a_1s_1 Zw-a_2s_2 M^{-1}w,\qquad w\in\mathbb C^2 ,
$$

using juxtaposition for tensor products. This follows by equating the two A components of the right rule. Both local spaces separately admit product vectors, for example $a_0s_0$ and $(s_0-s_1)|0\rangle_B$.

Consider a change of tensor identification that flips the B coordinates only on the $s_2$ block. Write this unitary as $U=I_A\otimes(P_0\otimes I+P_1\otimes I+P_2\otimes X)$ with $P_i=|s_i\rangle\langle s_i|$. It preserves the first subspace and takes the second onto $A\otimes D_{TX}$. Equivalently keep the very same two global projectors and states on one Hilbert space, and pull back the second coordinate system's factor algebras by U. This is one set of operators with two candidate subsystem descriptions. No gate is applied. The complete A algebra, the joint SB algebra and the three S label projections agree. The individual B algebra and the off-diagonal S operators differ.

**In either division the local rules are unique given that division.** The three matrices $I,Z,M^{-1}$ are linearly independent for both choices of M. B contractions therefore span C. The A contractions span $D_M$ since they independently give the output triples $(w,0,-w)$ and $(0,w,-w)$ after multiplying the three components by $I,Z,M$. The two local dimensions are 3 and 4 and the joint dimension is 2. The intersection lower bound $2(3)+2(4)-12=2$ is attained. Enlarging either local space would increase the joint dimension. These are the [reduced-space and dimension tests](../definition/IDENTIFICATION.md).

**The conclusions about independence differ.** No nonzero joint vector factors A because its first two shared components have independent A directions. For B to factor, w must be a common eigenvector of Z and M.

* For $M=T$, the line $w=|0\rangle$ works, making SB independent in that state.
* For $M=TX$, neither eigenline of Z works. Every allowed state has both links informative. This includes mixed states by the [product-marginal criterion](../participation/PROOF.md#2-a-criterion-for-any-pair-of-support-restrictions).

The same global vector in the first bullet has B marginal rank two under the other identification. Existence of an independent link is invariant under local changes of coordinates, so the two answers cannot be explained by private basis changes or simply exchanging labels. The right local subspace considered as a bipartite object does change. Supplying its tensor geometry separately would add evidence beyond the two global projectors.

## 3. A positive result from the benchmark family

The [earlier calculation](../joint/PROOF.md#5-can-the-original-division-be-recovered) recovered a division assuming that both marginals must be constant. We can instead characterize **all** noncommutative unital matrix algebras, closed under adjoints, on which every expectation is constant across the family. This property is a mathematical test on the unordered set of alternatives.

Use the joint four-dimensional support. In display coordinates the full family consists of all densities with the two benchmark marginals $\operatorname{diag}(b,a)$ and $\operatorname{diag}(a,b)$, with $a=8/67,\ b=59/67$. The optional zero-exchange family additionally sets $\rho_{01,10}=0$. Let V be the real span of state differences and W its trace-orthogonal complement among traceless Hermitian matrices. A positive definite product belongs to both families, so all sufficiently small perturbations obeying the linear constraints occur. In Pauli coordinates W consists of the six local terms, with two extra terms $XX+YY$ and $XY-YX$ for zero exchange. V has dimension nine or seven respectively.

**No rank-one projector has constant expectation.** A projector of that type would have traceless part in W. Write its vector as $|0\rangle u+|1\rangle v$. No $Z\otimes\sigma_j$ terms occur in W, so $uu^\dagger-vv^\dagger$ is scalar. Its determinant is nonpositive, forcing that scalar to vanish. Then u and v are parallel and the vector is product. A pure product projector has a rank-one Pauli correlation matrix. The two extra terms above have a matrix of rank two for every nonzero combination and rank zero otherwise. This rules out the projector. Complements rule out rank three as well.

Consequently every nonzero proper projection in a constant algebra has rank two. The finite matrix block decomposition leaves only one possibility for a noncommutative algebra, a full two-by-two matrix algebra with multiplicity two. Its traceless Pauli representatives are Hermitian involutions with anticommuting partners.

Write one such involution as

$$
L=\mathbf v\cdot\boldsymbol\sigma\otimes I+I\otimes\mathbf w\cdot\boldsymbol\sigma
+u(XX+YY)+t(XY-YX).
$$

The two-factor terms of $L^2=I$ require $\mathbf v\mathbf w^{\mathsf T}=(u^2+t^2)e_z e_z^{\mathsf T}$. If either extra coefficient is nonzero, both local vectors are nonzero and parallel to z. Every such involution has $|00\rangle$ as an eigenvector, so two of them cannot anticommute. Nor can a purely local involution anticommute with one, since the opposite local vector would give a nonzero two-factor term in the anticommutator. If both extra coefficients are zero the involution is local to just one side. Two local anticommuting involutions necessarily lie on the same side and generate its full qubit algebra.

Hence the list comprises exactly **two** algebras. Their unordered pair is defined by the family alone. Swapping the two factors and flipping both local bit labels preserves the family while exchanging those algebras. Neither can be intrinsically named first. The projector onto opposite local spectral labels, and thus the [earlier p and Z](../necessity/README.md), are invariant under this exchange.

**Control without fixed weights.** Replace the specified marginals by the weaker condition that both are diagonal in the same respective local coordinates throughout the family, with diagonal probabilities free to vary independently. No actual weight is selected. The two local Z terms leave W. In either variant, with or without the extra exchange condition, a traceless constant involution can now only be local, since the z components needed by the displayed equation are zero. Any qubit factor whose marginal varies in at most one real direction must have two perpendicular constant Pauli directions. They anticommute and therefore generate an original factor. Both original factors meet this property. This alternative family again singles out an unordered pair. Requiring fixed local axes across the family is additional structure. Dropping even that pattern returns to the ambiguity of section 1 if all densities on the support are allowed.
