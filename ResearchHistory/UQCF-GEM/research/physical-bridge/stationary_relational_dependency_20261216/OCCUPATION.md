# What does conservation require of two alternatives?

UQCF-GEM · December 17, 2026 (Arizona) · Exploratory mathematics, pending independent scientific review

[Parent study](IDENTITY.md) · [Questions and prior reasoning](IDENTITY_QUESTION.md) · [Checks](occupation_checks.py) · [Recorded output](occupation_checks.txt)

**Preserving information alone leaves the total occupation undetermined.** With the inherited unequal group weights, two distinct alternatives together occupy exactly two dimensions if and only if both have exactly one excitation. The issue is what fixes the dimension in the first place.

## 1. What is being conserved?

Keep the 16-site and 17-site groups from the [identification study](IDENTITY.md). Each group has a vacuum and one allowed excitation direction. In those logical bases every joint state considered here has marginals

$$
\alpha=\operatorname{diag}(b,a),\qquad \beta=\operatorname{diag}(a,b),
\qquad a=8/67,\quad b=59/67.
$$

In the order $00,01,10,11$ define $N=\operatorname{diag}(0,1,1,2)$, $K=\operatorname{diag}(0,1,-1,0)$ and $r=b-a$. The partial traces give

$$
\operatorname{diag}\rho=(d,b-d,a-d,d),\qquad 0\le d\le a,
\qquad \langle N\rangle=1,\quad \operatorname{Var}(N)=2d.
$$

The [earlier joint study](https://github.com/proteinfoldingengine/WetLabEngine/blob/e28ba1cde55cf2fccd1497e54e7d2a3da8b0d585/ResearchHistory/UQCF-GEM/research/physical-bridge/stationary_relational_dependency_20261216/joint/PROOF.md) used the intrinsic weight $p=2d$. It is the weight on the kernel of K. The group marginals identify that subspace through their nondegenerate eigenvectors. They leave its weight free. We call the total sharp when $d=0$. Positivity then removes the 00 and 11 rows and columns.

A common isometry V preserves a whole family by representing every alternative $\rho_i$ as $V\rho_iV^\dagger$, with $V^\dagger V=I$. It preserves the dimension of the span of all their supports. Specifying no input family leaves that dimension open. The identity preserves every compatible state, including the independent product $\alpha\otimes\beta$ at $d=ab$. This comparison requires no physical evolution.

### Every mixed sharp spectrum has a nonsharp realization

Write $M(d,z,w)$ for the displayed diagonal with additional entries $\rho_{00,11}=z$, $\rho_{01,10}=w$ and their adjoints, all other entries zero. A sharp state has a single occupied block with diagonal $(b,a)$. Its smaller eigenvalue s satisfies $0\le s\le a$, since the smaller eigenvalue cannot exceed either diagonal entry. For every $0<s\le a$ take

$$
U_s=M(0,0,\sqrt{(a-s)(b-s)}),\qquad
V_s=M(d,d,\sqrt{(a-d)(b-d)}),\qquad d=s/2.
$$

The occupied block of $U_s$ has trace one and determinant $s(1-s)$. Both parity blocks of $V_s$ have determinant zero, with traces s and $1-s$. Thus both spectra are $(1-s,s,0,0)$. At $s=a$, the probabilities of totals zero, one and two are $(0,1,0)$ and $(4,59,4)/67$. Matching the spectrum of one state allows this ambiguity. It does not establish a single isometry matching two entire families.

The coherence between 00 and 11 in $V_s$ violates $[\rho,N]=0$. Under this added symmetry any $d>0$ requires at least three dimensions, one for each total with positive probability. Thus number symmetry together with rank at most two forces sharpness. Symmetry alone allows even the distinct full-rank states $M(ab,0,cab)$ for $c=1/4,1/2$. Their middle blocks have determinant $a^2b^2(1-c^2)>0$.

## 2. When do two alternatives together occupy two dimensions?

Use the [two-qubit spin flip of Wootters](https://arxiv.org/abs/quant-ph/9709029). Let $Jv=(Y\otimes Y)\overline v$ with Y the Pauli matrix, and write $J(\rho)=J\rho J^{-1}$. Each single-qubit Pauli term changes sign and every two-qubit Pauli product stays fixed. The marginal terms in the Pauli expansion therefore give

$$
\rho-J(\rho)=\tfrac r2(Z\otimes I-I\otimes Z)=rK.
$$

**Theorem.** For distinct compatible states $\rho,\sigma$ and $r\ne0$,

$$
\operatorname{rank}(\rho+\sigma)=2
\quad\Longleftrightarrow\quad
\rho,\sigma\text{ both have sharp total one}.
$$

**Proof.** Let $S=\operatorname{ran}(\rho+\sigma)$, the span of both supports by positivity. If $\dim S=2$, the nonzero traceless Hermitian difference $\Delta=\rho-\sigma$ has both signs and range contained in S. Hence its range equals S. Subtracting the spin-flip identities gives $J(\Delta)=\Delta$, so J preserves S. Both $\rho$ and $J(\rho)$ are supported there. Their difference $rK$ has range $\operatorname{span}\{|01\rangle,|10\rangle\}$, forcing S to equal that plane. Conversely two distinct sharp states occupy that plane together, since a single ray admits only one normalized density.

At balanced weights $a=b=1/2$, the two pure alternatives $(|00\rangle\pm|11\rangle)/\sqrt2$ have identical marginals and together span two dimensions. Neither has any weight at total one. The unequal marginal weights supply the nonzero operator that selects the plane in the proof.


## 3. Overlap and shared support are different questions

Use the support of a state to mean its range. A common direction is a nonzero vector belonging to both ranges, whether or not it is an eigenvector of either state. Two subspaces can meet only at zero and still be nonorthogonal. We use root fidelity $F=\|\sqrt\rho\sqrt\sigma\|_1$ and trace distance $D=\|\rho-\sigma\|_1/2$, in the convention of [Watrous, chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/). These quantify different aspects of the pair.

**Unavoidable overlap.** The spin flip from section 1 gives a lower bound for every pair with the inherited marginals.

$$
\operatorname{Tr}(\rho\sigma)=r^2+\operatorname{Tr}[\rho J(\sigma)]\ge r^2,\qquad
F\ge\|\sqrt{\rho}\sqrt{\sigma}\|_2=\sqrt{\operatorname{Tr}(\rho\sigma)}\ge r=\frac{51}{67}.
$$

Here $\operatorname{Tr}(\rho K)=r$, the trace of the product of positive matrices is nonnegative, and the trace norm dominates the Hilbert–Schmidt norm. The bound needs no assumptions about purity, rank or number symmetry. The numerical value comes from the given local spectra and the inherited two-level supports.

**Attainment without shared support.** For any $0<d<a$ take unnormalized vectors

$$
e_\pm=\sqrt d (|00\rangle\pm|11\rangle),\qquad
o_\pm=\sqrt{b-d}|01\rangle\pm\sqrt{a-d}|10\rangle,\qquad
\rho_\pm=|e_\pm\rangle\langle e_\pm|+|o_\pm\rangle\langle o_\pm|.
$$

The two even rays are orthogonal. The two odd rays are independent and have inner product $b-a$. Each density has trace one, the required marginals, and rank two. The two ranges have zero intersection. In the two orthogonal blocks the singular values contributing to root fidelity are 0 and $r$. Both bounds are sharp. In particular, minimizing root fidelity alone allows fluctuating totals. Maximizing trace distance in this particular model has a different [equality condition](PRESERVATION.md).

Relative signs compare alternatives on the same quantum system. The result is invariant under any common change of basis. If each alternative may be rephased independently, this sign pair need not define distinct individual equivalence classes. The zero-intersection counterexample survives even that objection. Choose $d=1/67$ for the plus state and $d=3/67$ for the minus state. The even rays still differ and the odd rays remain independent. The spectra now differ, so even separate basis changes cannot identify the states. Their root fidelity is about 0.762316. No ability to measure these quantities is assumed.

**What must be preserved.** Define the maximum common positive weight

$$
q(\rho,\sigma)=\max\{\operatorname{Tr}T:0\le T\le \rho,\ T\le\sigma\}.
$$

If $T$ is nonzero, its range is contained in both supports. Conversely any shared unit vector $v$ permits $T=\epsilon|v\rangle\langle v|$ with $\epsilon$ the smaller of the least positive eigenvalues of the two states. Thus $q>0$ exactly when there is a common direction. This is a statement of matrix order. It does not require a particular physical decomposition into ensembles.

For any common positive trace-preserving map, the image of a feasible $T$ is feasible with the same trace. Thus $q$ cannot decrease. If there is also a common recovery map on the pair, applying the inequality in reverse proves equality. A common isometry even preserves the dimension of the intersection. This is a test of proposed equivalent descriptions. It assumes no physical encoding event, interaction or time. A map chosen separately for each alternative would supply its identity.

**An exact diagnostic.** For arbitrary finite-dimensional density matrices with ranks $m,n$,

$$
\operatorname{supp}\rho\cap\operatorname{supp}\sigma=\{0\}
\quad\Longleftrightarrow\quad
\operatorname{rank}(\rho-\sigma)=m+n .
$$

Write $\rho=XX^\dagger,\ \sigma=YY^\dagger$ using the minimal numbers of columns. For $L=[X\ Y]$ the difference is $L\,\operatorname{diag}(I_m,-I_n)L^\dagger$. If L has full column rank, multiplication by its left inverse and the adjoint of that inverse recovers the invertible middle matrix. Otherwise the rank of the difference falls short. Full column rank is equivalent to zero intersection. The actual intersection dimension is $m+n-\operatorname{rank}(\rho+\sigma)$. In the rank-two examples below the determinant of the four-dimensional difference suffices to detect whether it is zero. The rank test works without choosing an ambient dimension. Exact zeros require care with noisy data.

## 4. Matching the obvious diagnostics

Set $s=4/67$, $d=s/2$ and choose any $0<D\le 4/67$. The following three pairs consist of mixed states. Every individual spectrum is $(1-s,s,0,0)$ and every pair has trace distance D. All have the same two group marginals. The signs are simultaneous within each expression.

$$
P_\pm=M\left(0,0,\sqrt{(a-s)(b-s)-D^2/4}\ \pm iD/2\right).
$$

Define a second family with $0\le x\le D$,

$$
R_\pm(x)=M\left(
d,\sqrt{d^2-x^2/4}\ \pm ix/2,
\sqrt{(b-d)(a-d)-(D-x)^2/4}\ \pm i(D-x)/2
\right).
$$

The square roots are real in the stated interval. The P states are positive definite on the odd plane. For R the even and odd blocks each have rank one with traces s and $1-s$. The two distances contributed by these orthogonal blocks are x and $D-x$. Let

$$
F_0=s+\sqrt{(1-s)^2-D^2},\qquad
x_*=\frac{2sDF_0}{D^2+F_0^2}.
$$

| Pair | Joint dimensions | Common dimensions | Root fidelity |
|---|---:|---:|---:|
| P | 2 | 2 | $\sqrt{1-D^2}$ |
| A, using $R_\pm(0)$ | 3 | 1 | $F_0$ |
| B, using $R_\pm(x_*)$ | 4 | 0 | $F_0$ |

**P against A.** The signed differences coincide entry by entry. The two differences are supported on the odd plane. The common even term in A cancels in subtraction, although it contributes an additional direction to the sum. The individual spectra and equal signed differences imply equal Hilbert–Schmidt overlaps via $\operatorname{Tr}(\rho-\sigma)^2$. Root fidelity distinguishes these pairs. For P, the two-dimensional formula $F^2=\operatorname{Tr}(\rho\sigma)+2\sqrt{\det\rho\det\sigma}$ on the odd plane follows by squaring the sum of the two singular values.

**A against B.** The occupation probabilities now agree too. For a rank-one block of weight w contributing trace distance t, its root fidelity is $\sqrt{w^2-t^2}$, by the two-vector formula. These contributions add across orthogonal blocks. For A the two vectors of contributions to distance and fidelity are $(0,s)$ and $(D,F_0-s)$. Reflect both in the line through their sum $(D,F_0)$. Their lengths and sum are preserved. The reflected first vector has entries $x_*$ and $s(F_0^2-D^2)/(D^2+F_0^2)$. Here $F_0>D$ and $F_0>2s$, so $0<x_*<D$ and both second coordinates are positive. This gives exactly B.

In A, the only common direction is the even ray $(|00\rangle+|11\rangle)/\sqrt2$ of weight s, hence $q=s$. In B both even and odd rays differ, hence $q=0$. The difference determinants are 0 and $x_*^2(D-x_*)^2$ respectively. This remains true for arbitrarily small positive D. The intersection changes discontinuously at exact coincidence. A tiny computed determinant cannot establish a physical zero.

### A further distinction between A and B

The complete pair carries information beyond these matched quantities. For $0<p<1$ consider the mathematical diagnostic $\|p\rho-(1-p)\sigma\|_1$. There is no assumed physical prior. At $p=1/2$ it gives D. For every other interior weight the value for **A exceeds B**, even though A has the common component. This rules out a common reversible equivalence. Operational interpretation of the diagnostic would require the additional setting of [binary state discrimination](https://cs.uwaterloo.ca/~watrous/TQI-notes/TQI-notes.20.pdf).

To see the ordering, set $c=|2p-1|$. In a rank-one block the weighted norm is the Euclidean length of $(t,c\sqrt{w^2-t^2})$, by the trace and determinant of the weighted block difference. Thus we compare sums of two lengths after scaling the vertical coordinates above by c. The resultant is the same for A and B, and the absolute determinant of the two scaled vectors is $h=csD$. Their dot product g is larger for B by $(1-c^2)x_*(D-x_*)$. The square of the sum of lengths is the squared resultant length plus $2(\sqrt{g^2+h^2}-g)$. For $0<c<1$ this correction is strictly decreasing in g. The conclusion follows. Preservation under one common reversible comparison must also preserve every such norm.

## 5. Scope and replay

The inherited group states require overlap. Neither a common occupied ray nor the sharp sector is mandatory. A relationship that must be preserved once present need not be present in all compatible states. No operation, interaction, preferred prior or transition law follows. The whole-family isometry and the common recovery tests are conditional notions of preservation. Equal scalar diagnostics cannot replace either test.

The [script](occupation_checks.py) uses deterministic cases, seed 16122705 for general complex matrices and tolerance $10^{-10}$. The [record](occupation_checks.txt) includes 64 isospectral comparisons, 64 mixed examples attaining the overlap bound, 32 matched distances, 99 diagnostic weights, a pair with unequal spectra and 256 complex pairs. The formulas give the continuous statements. The runs are finite checks. Ranks are computed on the inherited four-dimensional support. No assumption of a four-dimensional universe or additional storage is needed.

Reproduce the three local studies from this directory using Python 3.12 and NumPy 2.3.5.

```bash
set -eo pipefail
for study in blind_checks identity_checks occupation_checks
do
    python -B "$study.py" | diff -u "$study.txt" -
done
```

The two preceding CONSISTENCY scripts reproduced their recorded outputs before these comparisons. The common-direction question was added during the investigation. The reflection and unequal-weight checks are exploratory. These proofs and runs await independent scientific review.
