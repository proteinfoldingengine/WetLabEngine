# Two ways to force information on both sides

[Main answer](README.md) · [Shared-qubit theorem](PROOF.md) · [Exact checks](check.py) · [Symmetry checks](symmetry.py)

These controls distinguish the shared element itself from the extra relations that can make its participation necessary. Both controls use only static compatibility. Neither construction follows from the original 33-site rules.

## 1. Change only the size of the shared factor in the support theorem

Take private qubits A,B and one three-level system S. Use the AS and SB subspaces

$$
C=\operatorname{span}\{|00\rangle+\alpha|11\rangle,\ |12\rangle\},\qquad
D=\operatorname{span}\{|00\rangle,\ |10\rangle+\beta|21\rangle\}
$$

with any nonzero complex $\alpha,\beta$. Each side is separately consistent with independence. The only product ray in C is $|12\rangle$, since a nonzero coefficient on the first generator gives a nonzero two-by-two minor. The only product ray in D is $|00\rangle$ for the same reason. Independence on the left singles out level 2 of S and on the right level 0.

**Why this is enough.** In any dimension, suppose each side admits products along just one shared line. A product AS marginal has support $\operatorname{supp}\rho_A\otimes\operatorname{supp}\rho_S$. Every direction in the support of S would have to be a product direction for C. Hence S would be pure, which would force SB to be a product on that same line. If the two lines differ, neither link can be a product in any joint state. If they coincide, a fully product state works. This argument needs joint feasibility in the first case. Two incompatible subspaces alone prove nothing about physical participation.

In this example expanding the general vector of $C\otimes B$ gives

$$
(|00\rangle+\alpha|11\rangle)_{AS}\otimes u_B+
|12\rangle_{AS}\otimes v_B.
$$

The A=0 slice in D requires u proportional to $|0\rangle$. The A=1 slice then fixes v. The joint space has exactly one ray,

$$
|\psi\rangle\ \propto\ |000\rangle+\alpha|110\rangle+
\alpha\beta |121\rangle,
$$

in ASB order. Single-system ranks are 2, 3 and 2. Both pair ranks are 2, whereas a product of the corresponding marginals would have rank 6. At $\alpha=\beta=1$, both mutual informations are $\log_2 3$ bits. Nonzero coefficients can be arbitrarily small, so no universal positive magnitude is established. The ray and all occupation probabilities follow from the specified support rules. The rules themselves supply relational constraints.

### Matching local actions suffices to specify the two planes

With $E_{ij}=|i\rangle\langle j|$, the exact equations for C and D are respectively

$$
E_{00}^{A}\psi=E_{00}^{S}\psi,\qquad
\alpha E_{10}^{A}\psi=E_{01}^{S}\psi,
$$

$$
E_{11}^{B}\psi=E_{22}^{S}\psi,\qquad
E_{01}^{B}\psi=\beta E_{21}^{S}\psi .
$$

Applying them to the general coefficient arrays gives the two subspaces above. They show that three shared levels suffice even within local matching equations. Two shared levels cannot do this under the hypotheses of [section 4](PROOF.md#4-why-exact-matching-of-local-actions-is-even-more-restrictive). The four equations are constraints on allowed vectors. They do not assert that any transition occurs.

### How much relative alignment is being supplied?

For any two-dimensional AS plane with full three-dimensional S span and a product, the product ray is unique. Two independent products could span at most two directions of S. Choose private bases $u,a$ and $b,v$ and write such planes as

$$
C=\operatorname{span}\{a\otimes c,\ u\otimes x+a\otimes y\},\qquad
D=\operatorname{span}\{d\otimes b,\ z\otimes b+w\otimes v\}.
$$

The triples $(c,x,y)$ and $(d,z,w)$ are each bases of S. The lines of c and d come from the unique products. Those of x and w are found by contracting with a private functional annihilating a or b, respectively. Thus the lines are features of the two planes, independent of these display bases.

A joint vector is $(u\otimes x+a\otimes y)\otimes U+a\otimes c\otimes V$. If $U=0$, a nonzero solution requires c and d on the same line, yielding only the product. Otherwise the u slice $x\otimes U$ belongs to D, so x is parallel to d and U to b. Normalize $x=d$ and $U=b$. In the a slice $y\otimes b+c\otimes V$, V cannot be parallel to b, by independence of x,y,c. Its v component therefore forces c parallel to w. Conversely normalize $w=c$ and expand $z=r x+s y+t c$, with $s\ne0$. Then $V=(t b+v)/s$ solves the a slice uniquely. Thus there are exactly three possibilities.

| Relative positions | Result |
| --- | --- |
| c and d coincide as lines | One product ray |
| x and d coincide, and c and w coincide | One joint ray of ranks 2, 3 and 2 |
| Any other identification | No compatible state |

For the particular coordinate planes the script tests all six permutations of the right S labels for each of sixteen nonzero coefficient pairs. Each set has two product solutions, one case forcing both links, and three infeasible cases. These are exhaustive for permutations only. The proof treats general planes. A free unitary identification can always align a chosen pair of product lines. Sharing S alone never forbids that choice.

## 2. Keep all three systems binary and impose symmetry on the densities

On three qubits impose two rules.

* AS is supported on the symmetric subspace of the pair, and $[\rho_{AS},Z_A+Z_S]=0$.
* SB is supported on its symmetric subspace, and $[\rho_{SB},X_S+X_B]=0$.

X and Z are Pauli matrices. Each rule separately permits a product, for example $|00\rangle$ on AS and $|++\rangle$ on SB, where $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$. The equations restrict the marginal densities. They say more than merely specifying two allowed vector subspaces.

Both pair swaps must fix every vector in the joint support. These swaps generate all permutations of three systems. Therefore the joint density is supported on the fully symmetric subspace, of dimension four, and its three pair marginals are identical under the given identifications. In the symmetric basis $|00\rangle,(|01\rangle+|10\rangle)/\sqrt2,|11\rangle$, commuting with the collective Z makes the common pair state diagonal. Commuting with the collective X then equates consecutive diagonal entries. The same conclusion holds for any two nonparallel axes, since the second generator has nonzero matrix elements between adjacent levels in the first basis.

Every pair density is therefore $P_{\rm sym}^{(2)}/3$, with single-system states $I/2$. All pairs have mutual information $2-\log_2 3$ bits, about 0.415. Every conditional mutual information obeys

$$
I(A:B\mid S)=2\log_2 3-1-H(ASB)
\ \geq\ \log_2(9/8)\approx 0.170\ \text{bits},
$$

since $H(ASB)\le\log_2 4$. Relabeling gives the other two inequalities. No choice of a numerical occupation or amount of correlation was used.

The normalized symmetric projector $P_{\rm sym}^{(3)}/4$ attains the lower bound. Adding $(|000\rangle\langle111|+|111\rangle\langle000|)/8$ preserves positivity and leaves every pair marginal unchanged. Thus the rules do not even prescribe a unique global state. For parallel axes $|000\rangle$ in their common basis is allowed. Without the two commutator restrictions, the same product also satisfies both support rules.

These are static requirements on the symmetry of allowed densities. There is no assumed evolution under the displayed matrices. There is also no derivation here of why the two structures should impose these symmetries, or why their axes must differ.
