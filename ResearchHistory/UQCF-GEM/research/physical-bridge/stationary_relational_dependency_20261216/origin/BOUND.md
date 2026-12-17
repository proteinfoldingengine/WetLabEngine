# How many shared directions can an independent solution retain?

[Overview](README.md) · [Exact enumeration](check.py) · [Results](results.txt)

## 1. The data are subspaces of alternatives

Let $C\subseteq A\otimes S$ and $D\subseteq S\otimes B$ have dimensions $c,d\ge2$. The spaces are complex and finite. The physical states tested are densities on

$$
K=(C\otimes B)\cap(A\otimes D)\ne0.
$$

Define $S_K$ by spanning all contractions of vectors of K against arbitrary private linear functionals on A and B. Write $s=\dim S_K$. This is equivalently the support of the S reduction of the projector onto K. That projector is a way of computing the count. There is no assumption that a maximally mixed state is prepared. Define $C_K$ by contracting B alone and $D_K$ by contracting A alone, always taking spans. These spaces can be smaller than C and D.

The baseline bound is $s\le \dim C_K\dim D_K\le cd$. It is a case of [Cadney, Huber, Linden and Winter, theorem 1](https://arxiv.org/pdf/1308.0539#page=4), applied to the normalized projector with S as the common system. The following proof also works after taking quotients.

Choose a basis of $C_K$ from individual contractions of joint vectors against B. For each such vector its rank across the cut A versus SB is at most $\dim D_K$, since it belongs to $A\otimes D_K$. Contracting B cannot increase that rank. Thus each basis vector of $C_K$ spans at most $\dim D_K$ directions on S. The union of those spans generates $S_K$, proving the bound.

## 2. The loss of one direction

Suppose an allowed state has AS product. Put $U=\operatorname{supp}\rho_S$ and $k=\dim U\ge1$. For every nonzero a in the support of its A marginal, $a\otimes U\subset C$. Also D contains a nonzero vector of $U\otimes B$ from the SB support. These follow from the support of a product density and positivity of reduced states.

Project S to the vector-space quotient $S/U$. This is a count of independent vectors, with no physical discarding operation. At least k dimensions of C and one dimension of D go to zero. Exactly k dimensions of the joint shared span disappear since $U\subseteq S_K$. Applying the baseline bound to the image of K gives

$$
s-k\le(c-k)(d-1),\qquad
s\le 1+(c-1)(d-1)-(k-1)(d-2).
$$

The last term can only reduce the bound. Exchanging sides gives the same ceiling $1+(c-1)(d-1)$ for a product on either link. The proof needs no assigned spectrum, rank of an actual state or equality between $C_K,D_K$ and the original subspaces.

Now suppose only that both C and D separately contain products, say $a\otimes u$ and $v\otimes b$. Quotient S by the span of u and v. Each local dimension decreases by at least one, while s decreases by at most two. Therefore

$$
s\le 2+(c-1)(d-1).
$$

If u and v are parallel the right side improves by one. This proves the exact separation between the two ceilings. When a local subspace has dimension one and permits a product, it fixes a product pair directly. That degenerate case is outside the count.

## 3. What saturation costs

Assume equality in the second ceiling. Every choice of the two product directions must give independent lines. Both lines lie in $S_K$ and the two quotient kernels on C and D are just the respective product lines, since all dimension inequalities must be tight. The map to the projected joint space $K'$ is injective. Indeed a joint vector disappearing under this map must belong to both $(a\otimes u)\otimes B$ and $A\otimes(v\otimes b)$, which meet only at zero.

Both original pair spaces are recovered. If $C_K$ were proper, quotienting only by v would reduce the shared count by at most one and leave left and right dimensions at most $c-1,d-1$. This contradicts saturation. The other side follows by exchange.

Write $c'=c-1,d'=d-1$. In the projected problem the shared span has size $c'd'$. Every inequality in the baseline basis proof must be an equality. In particular the projected left basis vectors each have rank $d'$ with mutually direct shared spans. Every nonzero linear combination has rank at least $d'$ because a linear projection onto any contributing shared summand recovers a nonzero multiple of the corresponding basis vector. The right version gives rank at least $c'$.

Every nonzero vector of $K'$ now has private ranks $d',c'$ respectively. For example a nonzero B contraction requires A rank at least $d'$ and membership in $A\otimes D'$ gives the matching upper bound. Thus its slices span both entire projected spaces. Its A support is always the same space of dimension $d'$, namely the A support of the projected left space. Consequently $K'$ is a linear space of square maps from the dual of that fixed A support to the projected right space, in which every nonzero member is invertible. Two independent members would give a nonzero singular combination by the existence of a complex eigenvalue. Hence $\dim K'=\dim K=1$.

This conclusion concerns the entire maximal joint space for fixed rules and identification. It does not assert that different identifications give the same global vector.

## 4. Both bounds are sharp

Take a table with d rows and c columns. Assign independent private vectors $a_i,b_j$ to the rows and columns and an independent shared vector $s_{ij}$ to each present cell. Missing cells contribute zero. Let C be the span of the columns $\sum_i a_i\otimes s_{ij}$ and D the span of the rows $\sum_j s_{ij}\otimes b_j$. No orthogonality, rotation angle or numerical occupation is required. A joint vector is

$$
\psi=\sum_{(i,j)\ {\rm present}} a_i\otimes s_{ij}\otimes b_j .
$$

Its slices recover C and D. Each cell can carry an arbitrary nonzero coefficient absorbed into its shared vector. Extra unused dimensions play no role. The two structures can even be distinguished by their unequal dimensions when $c\ne d$.

* Include all cells $i,j\ge1$ and only $(0,0)$ on the border. Then $s=(c-1)(d-1)+1$. The isolated cell gives a fully product solution in addition to the interior solution.
* Keep the interior, remove $(0,0)$ and include only $(0,1)$ and $(1,0)$ on the border. Then $s=(c-1)(d-1)+2$. Column zero and row zero still separately allow products. A joint state exists, and section 2 forces both links to be informative for every identification retaining this many directions.

**Independent enumeration rule.** For a table, a left product exists exactly when a column has one entry. Indeed a linear combination of columns has rank equal to the number of different rows they collectively touch, by independence of the shared labels. The analogous test holds for a row. In a joint vector, each label forces its own row and column as the two private indices. Its amplitude must agree with every amplitude in the same row or column. Hence there is one independent coefficient per connected component of the incidence graph. A component confined to one row or one column allows a product link. Conversely any pure vector with a private factor can use only cells with one private row or one private column. A mixed state with an independent AS link would imply a private-factor vector in K by the [product criterion](../participation/PROOF.md#2-a-criterion-for-any-pair-of-support-restrictions). This proves the enumeration rule independently of the two bounds.

## 5. More than one global alternative

A different argument requires fewer surviving directions. For C call a line an independence direction if C contains $a\otimes s$ on that shared line. Consider **all** private functionals f for which $(f\otimes I)C$ is a single nonzero shared line x. If f is nonzero somewhere on the joint space, then contracting that joint vector with f produces $x\otimes b$ in D. Thus x must be an independence direction of D. This uses a linear test for presence of a direction. No measurement or selected physical filter is being assumed.

Take two copies of the three-cell pattern in separate subspaces of the same three systems. For $i=1,2$, use independent private vectors $u_i,a_i$ on A and $b_i,v_i$ on B. Let $x_i,y_i,z_i$ across both groups be six independent shared vectors. Use the spans of these generators for C and D, respectively,

$$
u_i\otimes x_i+a_i\otimes y_i,\quad a_i\otimes z_i,
\qquad
x_i\otimes b_i,\quad y_i\otimes b_i+z_i\otimes v_i .
$$

The only shared product lines on the left are the two $z_i$ lines. On the right there are exactly two product lines, displayed as $x_i$. This follows by expanding any combination in the independent shared vectors. The private functional selecting $u_i$ extracts only $x_i$ on the left.

Now allow any relative identification of the right S space. If both left $u_i$ directions survive somewhere in the joint space, the two right product lines must be exactly the two $x_i$ lines in some order. None can coincide with a left product line. A product AS density would require every line of its S support to be a left product direction. A space of dimension at least two contains infinitely many lines, so S would have to be pure. This would require a common product line, impossible. The argument for SB is identical. The two functionals are intrinsic as an unordered pair of lines on the private dual support. A functional nonzero on any $a_i$ produces at least two shared directions. A functional vanishing on all $a_i$ and nonzero on both $u_i$ also produces two.

The displayed identification admits the two independent vectors

$$
\psi_i=u_i\otimes x_i\otimes b_i+a_i\otimes y_i\otimes b_i+a_i\otimes z_i\otimes v_i .
$$

They span K by the table rule. The two normalized alternatives give different S supports. Orthogonal choices of the displayed vectors even give perfectly distinguishable shared alternatives. Here $c=d=4$ and $s=6$, below the numerical ceiling of eleven. No state must occupy both groups. The survival condition concerns the set of possible states. Other identifications that erase private directions can permit independence. Global distinguishability by itself has not been shown to forbid such erasure.

The exact permutation checks compare the table rule to direct rational matrix ranks for all six permutations of one group and all 720 permutations of the two-group example. They sample discrete identifications only. The linear argument above applies to every relative unitary satisfying the stated survival condition.
