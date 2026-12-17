# A uniquely identifiable rule with a distinction that becomes constant

[Summary](README.md) · [Identification theorem](IDENTIFICATION.md) · [Exact code](check.py)

## 1. Local data

Use private qubits A,B and a three-level shared system S. A concrete counterexample suffices to test necessity. The numbers of levels are not proposed physical constants. Let $a_0=|0\rangle,\ a_1=|1\rangle,\ a_2=a_0+a_1$ on A. The last vector is deliberately unnormalized. Let $s_0,s_1,s_2$ be orthonormal on S. Define

$$
C=\operatorname{span}\{a_i\otimes s_i: i=0,1,2\},\qquad
D=\left\{\sum_i s_i\otimes b_i:\ \sum_i M_i b_i=0\right\},
$$

where the initial matrices $M_0,M_1,M_2$ are the Pauli matrices X,Z and the identity I, respectively. Thus $c=3,d=4$. Both rules separately allow products. For example $(s_0-s_2)\otimes |+\rangle$ belongs to D with $X|+\rangle=|+\rangle$.

The only product rays in C are the three generators. Any two contain independent private factors and independent S vectors, so a combination with two or more nonzero coefficients has rank two. Among these rays the third is uniquely characterized by having nonzero private overlap with each of the other two. Consequently the projection $P_2=|s_2\rangle\langle s_2|$ on S is defined by C up to changes of representation. No named measurement direction is part of this criterion. Define $p_2=\operatorname{Tr}(\rho_S P_2)$. The standalone C rule allows every value from zero to one.

## 2. A joint plane that determines both rules

Every joint vector has the form $\sum_i a_i\otimes s_i\otimes b_i$. The right rule requires

$$
M_0 b_0=M_1 b_1=-M_2 b_2=w.
$$

If all three matrices are invertible, w ranges over the whole two-dimensional private space. This gives

$$
Vw=a_0s_0 M_0^{-1}w + a_1s_1 M_1^{-1}w - a_2s_2 M_2^{-1}w ,
$$

where juxtaposition between different factors means tensor product. For the displayed matrices, $V^\dagger V=4I$ and the joint space K is two-dimensional.

The B contractions span all of C because $X,Z,I$ are linearly independent. The A contractions span D. Indeed, they supply the tuples with outputs $(w,0,-w)$ and $(0,w,-w)$ which together span the kernel condition. The lower bound on the intersection dimension is attained, $2=2(3)+2(4)-12$, proving uniqueness by [section 3](IDENTIFICATION.md#3-exact-test-against-enlargement).

Nevertheless every joint vector has squared weights on the three shared directions in the ratio $1:1:2$. Therefore **every** allowed density has $p_2=1/2$. This includes all mixtures and coherences on K. The joint possibilities determine the comparison itself, but its value cannot tell those possibilities apart.

For example the two vectors $V(1,\pm i)^{\mathsf T}/(2\sqrt2)$ are orthogonal. Both S marginals are $\operatorname{diag}(1/4,1/4,1/2)$. This follows because both input vectors have zero X and Z means. A distinction between these alternatives survives globally while the entire shared state is identical.

## 3. A matched control with all global distinguishability preserved

Change only the relative identification of S on the right. Mix the three matrices by a real orthogonal transformation,

$$
M_0=uX+vI,\qquad M_1=Z,\qquad M_2=-vX+uI,\qquad u^2+v^2=1 .
$$

This preserves the right rule up to a unitary on its own S. C is unchanged. For $u^2\ne v^2$ all matrices are invertible. Their inverses are independent because the two-by-two adjugate is an invertible linear map on matrices and the determinants are nonzero. The preceding reconstruction and uniqueness proof still applies.

Use the two unit X eigenvectors for w. Their joint images are orthogonal since $V^\dagger V$ is diagonal in that basis. The compression of the weight on $s_2$ is diagonal there too. The two normalized weights are

$$
p_2^\pm=\frac{2/(u\mp v)^2}{1+1/(u\pm v)^2+2/(u\mp v)^2}.
$$

At $(u,v)=(3/5,4/5)$ the extrema are $25/662$ and $1225/1262$. At $(1,0)$ both are $1/2$. This compares the *entire ranges*, independently of how states are matched between the planes. At intermediate angles the range can be arbitrarily narrow while still nonzero.

For clarity, the real dimension of the linear image of Hermitian global matrices under reduction to S is four when $uv\ne0$ and $u^2\ne v^2$, and three at $(1,0)$. The matrices determining the S entries include I and X and the two adjoint off-diagonal terms proportional to $Z(uI+vX)$ and $(uI+vX)Z$. For nonzero u,v they span I, X, Z and the missing imaginary Pauli direction after taking Hermitian combinations. At $(1,0)$ only I,X,Z remain. Trace normalization subtracts one in each case. Thus all logical density differences affect S in the tilted case, while one independent difference is invisible in the other. Linear injectivity does not guarantee a physical inverse or equality of trace distances.

An inner-product-preserving identification can send the normalized two extrema of the tilted plane to the orthogonal pair with identical S states in section 2. It extends to a unitary on the same twelve-dimensional space, even preserving $C\otimes B$ as a subspace, since both planes lie there. This preserves every global inner product and trace distance. No environment, dynamical law or occurrence of that unitary is assumed. The two planes have different relative embeddings of the right rule. A symmetry preserving the entire joint family and transporting the comparison covariantly would preserve its range automatically.

## 4. Why both links must remain informative under full recovery

Consider **any** relative unitary identification of S, including complex choices. The $M_i$ then form another basis of the span of $I,X,Z$, the complex symmetric two-by-two matrices. For any nonzero vector b, $\operatorname{span}_i M_i b$ is all of B. Otherwise b would be a common eigenvector of X and Z. Likewise the images of any two of the three matrices span B. If they did not, both would be rank-one symmetric matrices with the same image and hence proportional.

In any joint vector the common output w lies in $T=\bigcap_i\operatorname{im} M_i$. For every vector in the recovered right space $D_K$, each individual output lies in T. But the original D allows each output to range over its whole image because the other two images span B. Consequently $D_K=D$ forces every matrix to be invertible. This proves the result without choosing a relative orientation.

Every nonzero joint vector then has independent private A components on $s_0,s_1$. A B factor would require all three $M_i b$ to be collinear, also impossible. If an allowed density had a product AS marginal, the support of that marginal would contain $a\otimes\operatorname{supp}\rho_S$ for any nonzero a in the A support. Tensoring a with any nonzero vector in the SB support would give a joint vector factoring A. The analogous argument applies to B. Thus every allowed state has both links informative.

An identification that sacrifices recovery can restore independence. At $u=v=1/\sqrt2$ the two singular images meet only at zero. K is spanned by $a_0s_0|-\rangle$ and $a_2s_2|+\rangle$. Its dimension is still two, but each recovered pair span has dimension two. An additional [rational control](check.py) starts from $3I,4X,Z$, mixes the first two matrices by rows $(4,3)/5,(-3,4)/5$ and leaves the last fixed. The resulting joint space retains all three shared directions and all of C while recovering just three dimensions of D. It contains a product. Preserving the common span alone does not settle this example.

## 5. Unique rules can also permit complete independence

Use dimensions $(2,2,3)$ on A,S,B. On AS exclude just the basis cell $(1,1)$. On SB exclude just $(0,2)$. Both local spaces are recovered by contraction and their dimensions are 3 and 5. There are seven allowed global cells, attaining $7=3(3)+2(5)-12$. Thus both local spaces are uniquely determined. Yet $|0\rangle\langle0|_A\otimes\rho_S\otimes|0\rangle\langle0|_B$ is allowed for **every** shared qubit density. Unique identification constrains representation of the rules and cannot universally require correlations.
