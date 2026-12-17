# One rule, several tests, and the limits of necessity

[Overview](README.md) · [Reproduction](check.py)

## 1. A test with no prescribed encoding

Let Ω be the possible configurations before a constraint and C a nonempty proper subset allowed by it. A second condition D is required exactly when $C\subseteq D$. In that case $C\cap D=C$. This rules out a logically independent additional restriction but leaves open whether there is a distinct weaker implication $C\subsetneq D\subsetneq\Omega$.

An intrinsic condition on a configuration must be invariant under relabelings preserving all the data. An invariant subset is a union of orbits, where an orbit consists of configurations interchanged by such relabelings. A strictly weaker nontrivial invariant implication exists exactly when the excluded configurations have at least two orbits. One can then add one excluded orbit to C and still exclude another. Conversely any intermediate invariant D splits the excluded set. This is an existence statement about invariant predicates. Exchanging the orbits under a larger group can invalidate a specific choice.

With only Ω and C given, arbitrary permutations within each class preserve the input. There is one excluded orbit. No further nontrivial intermediate invariant predicate is necessary. No physical encoding, dimension, named participant, probability, phase or time enters. A new relation on combinations of configurations requires that those combinations have meaning in the background structure.

## 2. A collective dependency with only one affine equation

Consider all unordered divisions of n elements into two nonempty groups, with group sizes k and $n-k$ where $2\le k<n/2$. Put $e_{ij}=1$ when i and j are separated and zero otherwise. Every pair can have either value. The sum is $k(n-k)$.

Suppose $\sum_{i<j} b_{ij} e_{ij}$ is constant on these divisions, with coefficients written symmetrically. Fix distinct i and j. Compare the two k-subsets consisting of a common $(k-1)$-set T and either i or j. Equality implies

$$
\sum_{\ell\ne i,j}(b_{i\ell}-b_{j\ell})=
2\sum_{\ell\in T}(b_{i\ell}-b_{j\ell}).
$$

Exchanging one member of T shows all differences on the left are equal to a constant q for that i,j. Thus $(n-2k)q=0$. The sizes are unequal, so every q is zero and every coefficient is the same. The count is the only affine relation up to scaling. The comparison of subsets is a proof, with no operation assumed to occur.

For $n=5,k=2$, the feasible and excluded divisions each form one permutation orbit among nonempty bipartitions. Thus even the stronger predicate test of section 1 gives no second condition. Other types of data or nonlinear expressions can have other algebraic identities. The rank calculation specifically addresses affine equalities on pair indicators.

## 3. Recovering a single weight rule from the earlier alternatives

For the 6,585 assignments let $x_i$ mark membership in the smaller group by cardinality. This orientation is intrinsic because the number of elements is odd. All smaller groups have between 3 and 16 elements. We use common incidence across assignments. Without that incidence, even asking about one pair across alternatives has no meaning.

Form the matrix with rows $(1,x_1,\ldots,x_{33})$. The program solves a null vector from independent rows by rational elimination and verifies it on every row. Its rank is 33. The only affine equality, up to scale, is

$$
\sum_i w_i x_i=X,\qquad
\{w_i\}=\{1^2,2^2,\ldots,33^2\},\quad X=1496.
$$

The displayed labels order the recovered weights. Permuting the input columns only permutes the solution. All 33 smaller-side membership counts are distinct as a separate check of distinguishability. The weight pattern is encoded by the earlier assignment family, which was itself constructed using these weights.

Let $Y=11033$ be the other total and $h=Y-X=9537$. Then

$$
\sum_{i<j} w_iw_j e_{ij}=XY,\qquad
R_i=\sum_{j\ne i}w_j e_{ij}-X=h x_i .
$$

The first expression is the product of the two side totals. Conversely for any genuine division with those weights, the two totals have given sum $X+Y$ and product $XY$. They must be X and Y, up to exchange. Hence this one equation already specifies the accepted assignments within that domain.

## 4. Forty-five additional equations

For each pair define the affine expression

$$
B_{ij}=R_i+R_j-h e_{ij}=2h x_ix_j,
$$

using $e_{ij}=x_i+x_j-2x_ix_j$. The following are consequences of the assignment structure.

* For 38 pairs $w_i+w_j>X$, so $B_{ij}=0$.
* Six further pairs have a nonnegative remainder that cannot be filled by a subset of the other distinct weights. They are $(20,32),(20,33),(21,32),(22,30),(23,30),(23,31)$ in recovered weight order. Exhaustive enumeration certifies $B_{ij}=0$ for these too. This forbids joint membership in the smaller group. Both can still be in the larger group.
* The number of odd squares on the smaller side is divisible by four since squares modulo four are zero or one and $1496$ is divisible by four. If weight $33^2$ is present, the remaining capacity is 407. The smallest seven other odd squares sum to 455. Therefore exactly three other odd weights must occur. This gives

$$
\sum_{i=1,3,\ldots,31}B_{i,33}-6R_{33}=0 .
$$

For the 61 qualifying assignments, the three companion identities are not prescribed. The condition is a relation involving different combinations of distinctions. It has no temporal interpretation.

## 5. Why the count is exact

Let M have one row $(1,(e_{ij})_{i<j})$ per assignment and 529 columns. The previous 46 affine equations give 46 coefficient vectors annihilated by M. Elimination modulo the prime 1009 gives rank 46 for these vectors, proving independence over the rationals and reals. Hence $\operatorname{rank} M\le483$.

For the reverse inequality, use the integer matrix with columns $1,x_i,x_ix_j$. Over the rationals its column span equals that of M. One inclusion follows from the expression for $e_{ij}$. The other follows from the formulas for $R_i$ and $B_{ij}$. The lifted matrix has rank 483 modulo two by exact bit elimination, so its real rank is at least 483. We do **not** divide by two in the binary field. Only the rational spans are equated before drawing the rank conclusion.

Thus M has real rank exactly 483, its rows span an affine space of dimension 482, and there are exactly $529-483=46$ independent affine equalities. The extra equalities could reject a table of arbitrary real pair scores that passes the first equation. They cannot reject another genuine division already satisfying the weight rule. No probabilistic independence or additional physical postulate follows from a count of linear equations.
