# Combination tests and proofs

## 1. The premise admits free combination

Given nonempty sets of alternatives $V_i$ for a finite family of distinct relationships, their Cartesian product realizes every combination and retains each distinction. A universal necessity claim must exclude this model by some further condition. For binary alternatives, even parity has exactly the same projections onto every proper subset as the full product. Any missing bit can complete parity. This works for arbitrarily many relationships. Even the parity rule is permutation invariant.

Sharing endpoints also allows a free model. On a set of items take every simple undirected graph. Any graph can even be realized by overlap of sets, using one distinct token per edge shared only by its endpoints and a private marker per item. This is a counterexample construction, not an assumption about available physical storage. On the full Boolean cube all square-free monomials are independent by triangular evaluation on subsets. Thus there is no further polynomial identity after reducing squares.

## 2. Equality and its exact rank

Write $s_{ij}$ for the truth indicator of equality of a common attribute, with no bound on its number of values. Replacing it by separation $1-s_{ij}$ preserves the polynomial spaces through any given degree. For three pair indicators $x,y,z$, transitivity yields $xy=xz=yz$. The two differences are linearly independent as formal multilinear polynomials. The inequality $x+y-z\le1$ and its rotations also exclude the three inconsistent patterns. Absence of affine equations does not imply absence of inequalities.

For $n$ items, each square-free monomial is the indicator that the partition into connected components of its edges refines the actual equality partition. Isolated items count as components. A partition with $j$ blocks needs at least $n-j$ edges and is attained by a spanning tree per block. The distinct refinement indicators are independent because their evaluation matrix on all partitions in refinement order is triangular with diagonal one. Thus the rank through degree $d$ is

$$R_d=\sum_{j=\max(1,n-d)}^n {n\brace j},$$

where the braces denote Stirling numbers of the second kind. Through degree two, only the three two-edge trees per triple duplicate a partition. Therefore the nullity is $2\binom n3$. For 33 items the 139,657 monomials give rank 128,745. This includes the constant. The code checks the small ranks modulo 1009 against these exact formulas.

## 3. Equations independent of participant names

A symmetric polynomial has constant coefficients on each graph shape. The sum over copies of a shape evaluates to a positive multiple of the sum of refinement indicators with its component sizes. Distinct size profiles give independent sums by section 2. Through two edges there are no repeated profiles. At three edges the triangle repeats the two-edge path profile. The four-item path and star share another profile. The remaining shapes, a two-edge path plus a separate edge and three disjoint edges, give new profiles when present.

Consequently a basis through degree three consists of the following differences set to zero, summing over ordered distinct indices in each line.

$$\sum_{i,j,k}s_{ij}s_{jk}(1-s_{ik})=0,$$

$$\sum_{i,j,k,l}(s_{ij}s_{jk}s_{kl}-s_{ij}s_{ik}s_{il})=0.$$

The second requires at least four items. In each summand of the second equation both products test agreement of all four items. In the first, every term is nonnegative, so the equation alone forces transitivity. The second adds no logical restriction. In unordered subgraph counts these tests read wedges equal three times triangles and paths of length three equal three times stars. Copies need not be induced.

## 4. Control with exactly two nonempty blocks

Let a linear combination of separation indicators be constant $k$ on all cuts. Singleton cuts give each weighted degree $k$. Doubleton cuts then give $2k-2c_{ij}=k$, hence every coefficient is $k/2$. The degree condition forces $k=0$ for $n\ge4$.

Represent the two sides by arbitrary signs, so $2s_{ij}-1=\sigma_i\sigma_j$. Through degree two the span is exactly the sign products on subsets of sizes 0, 2 and 4. They are orthogonal on the full sign cube by cancellation. For $n\ge6$ dropping the two constant sign vectors preserves independence. Any nonzero combination supported there would take the same value at both and have nonzero inner product with a size-six sign product, a contradiction. At 33 items the rank is $1+528+\binom{33}4=41,449$.

## 5. Extra equality specific to a single anonymous weighted division

This test forgets identities across divisions. Write $h$ for the smaller side size and $t=h(33-h)$ for the total separated pairs. The earlier family realizes every size 3 through 16. Unrestricted cuts also allow 1 and 2. Hence $t\ge90$ already distinguishes the families by an inequality.

Every permutation-invariant polynomial of degree at most $d$ on cut indicators restricts to a polynomial in $t$ of degree at most $d$. Indeed, summing a monomial over permutations counts assignments of its at most $2d$ vertices to the two sides. Each assignment contributes a constant times falling factorials of the two side sizes of total degree at most $2d$. The sum is symmetric under exchange of sides, hence even in $h-33/2$ and polynomial in $t$. Conversely powers of $t$ are available.

An equation valid on the weighted family but false on some unrestricted cut thus needs degree at least 14 because there are 14 distinct roots. The bound is attained by

$$\prod_{k=3}^{16}(t-k(33-k))=0.$$

This concerns extra symmetric equalities on one division, excluding identities already true on every cut. It does not reconstruct the weighted family or classify what several divisions together reveal.
