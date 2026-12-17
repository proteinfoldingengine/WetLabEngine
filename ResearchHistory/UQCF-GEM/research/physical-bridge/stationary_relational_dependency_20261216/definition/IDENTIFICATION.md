# Which parts of a local rule can the whole determine?

[Summary](README.md) · [Explicit examples](EXAMPLE.md) · [Prior capacity bound](../origin/BOUND.md)

## 1. Three spaces and a reconstruction problem

Work on $A\otimes S\otimes B$. The two local rules admit vectors in subspaces $C\subseteq A\otimes S$ and $D\subseteq S\otimes B$. The joint space is

$$
K=(C\otimes B)\cap(A\otimes D)\ne0 .
$$

Admit every density supported in K. There is no state-selection rule. Ask which pair of local subspaces produces *exactly* K. Keep the given factors and the two local neighborhoods fixed throughout. No local ranks or preferred bases are known in advance.

Let $C_K$ be the span of all B contractions of all vectors in K, and let $D_K$ be the corresponding A contraction span. Equivalently,

$$
C_K=\operatorname{supp}\operatorname{Tr}_B P_K,\qquad
D_K=\operatorname{supp}\operatorname{Tr}_A P_K ,
$$

where $P_K$ is the orthogonal projector on K. This is the reduced-space construction used by [Chen et al., section III](https://arxiv.org/pdf/1112.0762#page=5). The projector is a mathematical way to count possibilities. It is not a prescribed density or a physical readout.

## 2. What unique inference forces

Every pair producing K must contain $C_K,D_K$ respectively. Conversely,

$$
K\subseteq(C_K\otimes B)\cap(A\otimes D_K)
\subseteq(C\otimes B)\cap(A\otimes D)=K.
$$

Thus the reduced spaces are the unique **least** pair under inclusion. Every choice between the least pair and the original pair gives exactly the same joint alternatives.

**Consequence.** If the original pair can be inferred uniquely among all pairs of subspaces, then $C=C_K$ and $D=D_K$. Otherwise one could remove the part never represented and leave K unchanged. This argument uses neither a persistent rule over time nor any assumption that one state occupies all directions.

The converse can fail. The least prescription is always available for a representable K. Choosing it is a reconstruction convention unless every enlargement is ruled out. Identifiability within a restricted class can also be weaker. For example, let C be the span of $|00\rangle$, $|10\rangle+r|01\rangle$, $|20\rangle+r|02\rangle$ on two three-level systems, with $r\ne0$. A second rule excluding level 2 of S kills the third generator. The first two still determine r within this one-parameter class. Inferring the missing generator from r relies on the given formula that repeats the coefficient.

## 3. Exact test against enlargement

Suppose $C=C_K,D=D_K$. Let $\pi:A\otimes S\to Q=(A\otimes S)/C$ denote the quotient and put

$$
W=(\pi\otimes I_B)(A\otimes D)\subseteq Q\otimes B.
$$

Enlarging C by a single line represented by $x\ne0$ in Q adds a joint vector precisely when W contains $x\otimes b$ for some nonzero b. Indeed, lifting such a tensor gives a new vector in the intersection, and any new vector maps to such a tensor. Therefore C cannot be enlarged without changing K exactly when this test succeeds for every nonzero x. Apply the exchanged test for D. These two conditions are sufficient together since any larger pair includes at least one such single-line enlargement, and every alternative presentation contains the least pair.

Write $a=\dim A,\ b=\dim B,\ m=\dim S,\ c=\dim C,\ d=\dim D,\ k=\dim K$. The map defining W has kernel K inside $A\otimes D$, so $\dim W=ad-k$. Taking independent x in Q requires that many independent tensors in W. Consequently unique inference requires

$$
a(m-d)\le c-k,\qquad b(m-c)\le d-k.
$$

A simple sufficient condition, in addition to recovery of both original spans, is

$$
k=bc+ad-abm.
$$

The right side is the dimension lower bound for the intersection of the two lifted subspaces. Enlarging either original rule raises that lower bound. This proves uniqueness in the [examples](EXAMPLE.md).

## 4. Implication for the earlier upper boundary

Let s count the directions of S actually spanned by the joint alternatives, so $m\ge s$. If $c,d\ge2$ and $s=(c-1)(d-1)+2$, then $m-d\ge(c-2)(d-1)+1\ge c-1$. The necessary inequality gives $a(c-1)\le c-k\le c-1$. Thus $a=1$ would be required. But then $s\le c$ whereas the proposed value of s exceeds c. The other side fails by the same argument. This result concerns uniqueness against arbitrary local subspaces, allowing alternative sizes. It does not invalidate the earlier capacity calculation.

## 5. A distinction can survive in the span and lose its variation

For a Hermitian comparison E on AS define its compression to K,

$$
T(E)=P_K(E\otimes I_B)P_K\big|_K.
$$

Its expectation can distinguish two allowed densities precisely when $T(E)$ is nonscalar. Its range is exactly the interval between the smallest and largest eigenvalues of $T(E)$. This is a property of the family. No measurement is required. Full recovery $C_K=C$ only excludes a nonzero **positive** E on C having zero compression, since that would put all of $C_K$ inside its kernel. It does not rule out a compression proportional to the identity.

All local comparisons on C that are nonscalar there retain some variation exactly when the real linear image of the partial trace of Hermitian operators on K spans all Hermitian operators on C. This follows by trace duality after subtracting constants. The necessary count $k^2\ge c^2$ can fail even when the rule itself is uniquely inferred. Extending *every individual local state* is still stronger. If C separately allows a product and every such state extends, there is necessarily a joint state with AS independent. The distinctions among these requirements matter for deriving a compulsory correlation.
