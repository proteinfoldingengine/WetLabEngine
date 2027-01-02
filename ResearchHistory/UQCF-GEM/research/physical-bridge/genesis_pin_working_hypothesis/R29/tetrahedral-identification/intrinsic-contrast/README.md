# Which side of a quantum distinction does the geometry favor?

**R29 Supplement G · Research follow-up · 1 January 2027, Arizona**  
Aaron Spradlin directed the research. GPT developed the argument and the checks. [Parent supplement](../README.md) · [Earlier selection question](https://github.com/proteinfoldingengine/WetLabEngine/pull/829) · [Scope](SCOPE.md) · [Replay](REPLAY.txt)

**There is a compulsory geometric asymmetry.** Hide one of the four original planes. The differences among the remaining three recover the hidden plane. For every nonzero real contrast among those three, its squared action along *any* unit direction in the hidden plane is between two and three times its squared action along the complementary line. An alternating comparison of two independent contrasts is supported exactly on that plane and vanishes on the line.

**The reported preference remains undetermined.** The same geometry and all the same pair probabilities admit opposite responses to the plane and its complement. Recovering the original outcome effects as matrices is possible. Requiring those matrices to govern the reports is a separate step.

## 1. Reconstruct one plane from the other three

Let $v_i$ be the four sign vectors $(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)$. Put $n_i=v_i/\sqrt3$, $N_i=n_i n_i^T$ and $P_i=I-N_i$. Write $H_i$ for the range of $P_i$. This is the same three-dimensional carrier as in [the archived source](https://github.com/proteinfoldingengine/WetLabEngine/blob/6f747e7c2226116e8d8d390c727176a6ff1bb752/ResearchHistory/UQCF-GEM/research/physical-bridge/coherent_occurrence_audit/quantum_audit/source/history_algebra.py). The identities in sections 1 and 2 use only the given geometry.

For each $i$, take the other three indices $j,l,m$ in any order. Define the commutator $[A,B]=AB-BA$ and form

$$
C_i=[P_j-P_l,\ P_j-P_m].
$$

**Identity.** Using no copy of the missing $P_i$ on the left,

$$
\boxed{C_i^\dagger C_i=\frac{16}{27}P_i.}
$$

The left side is independent of the order of the three inputs. Replacing all the projectors by their complementary projectors negates both differences, leaving even $C_i$ unchanged. In particular this construction recovers the planes from the normal lines as well. The calculation uses no outcome history, external comparison axis or physical clock. The commutator compares products in the algebra. It does not assert that either product occurred.

**Proof.** Let $M(x)$ denote the real symmetric zero-diagonal matrix with entries $(23,31,12)$ equal to $(x_1,x_2,x_3)$. Then $P_i=2I/3-M(v_i)/3$. Direct multiplication gives $[M(x),M(y)]z=(x\times y)\times z$. Here $x=(v_l-v_j)/3$ and $y=(v_m-v_j)/3$ are perpendicular to $v_i$. Each has squared length $8/9$, and their dot product is $4/9$. Thus $x\times y$ is parallel to $n_i$, with squared length $16/27$. The squared action of its cross-product matrix is exactly $(16/27)P_i$.

The support is independent of which two independent contrasts we use. Write

$$
\mathcal T_i=\left\{\sum_{j\ne i}c_j P_j: c_j\in\mathbb R,\ \sum_{j\ne i}c_j=0\right\}.
$$

This space has dimension two. Any change of basis multiplies the commutator by the determinant of that change. Dependent contrasts give zero. All independent pairs have the same support. In fact every nonzero matrix changing sign under each transposition of the other three roles has this support. To see this, use the signed frame in which $n_i=(1,1,1)/\sqrt3$. Coordinate permutations implement those exchanges. A transposition fixing one coordinate forces its diagonal entry to vanish. The three swaps force opposite off-diagonal entries to be negatives, and cyclic permutations equate the cyclic entries. Only a scalar multiple of the cross-product matrix remains.

A separate check uses squares alone. With $S=\sum_{j\ne i} P_j=(5/3)I+N_i$,

$$
\sum_{j<l,\ j,l\ne i}(P_j-P_l)^2=3S-S^2=\frac{20}{9}P_i+\frac89N_i.
$$

The omitted plane is the larger-eigenvalue subspace. The next result removes any dependence on equal weighting of these three terms.

### Can the four roles be recovered without supplying the planes by name?

The fixed unread map of Supplement G is $\Phi(X)=(3/8)\sum_i P_iXP_i$. If this map is given as a mathematical object, its three-dimensional Hermitian eigenspace at $5/6$ is $\mathcal V=\{M(x):x\in\mathbb R^3\}$. Equivalently $\mathcal V$ is the real span of the differences of the original projectors. The other eigenspaces have eigenvalues 1 and $1/2$ and dimensions one and five.

Exactly four **unoriented** lines of nonzero matrices in $\mathcal V$ have a repeated eigenvalue. Such a matrix is proportional to $I-3nn^T$ for a real unit vector $n$. Zero diagonal forces all three $n_j^2=1/3$. The four resulting lines are the spans of $P_i/2-N_i$. Within $\mathcal V$, each line's Hilbert–Schmidt orthogonal complement is precisely $\mathcal T_i$. Thus the construction can start with the fixed map and recover the entire family without assigning names or signs. The uniform state $I/3$ by itself does not specify that map or those directions.

## 2. Every relative contrast of the other three is stronger in the plane

Take $0\ne X\in\mathcal T_i$ and $h=\operatorname{tr}(X^2)$. For every unit vector $u$ in $H_i$, including complex vectors,

$$
\boxed{2\|Xn_i\|^2\le\|Xu\|^2\le3\|Xn_i\|^2.}
$$

This compares individual directions, so counting two dimensions for the plane cannot explain the inequality. Both bounds are attained for each nonzero $X$. The quantity compared is the squared norm of a contrast acting on a vector. It is not a frequency of outcomes.

**Proof.** Write $X=M(x)$ with $x\cdot v_i=0$. Changing coordinate signs to make $n_i$ uniform gives a zero-diagonal matrix whose three off-diagonal entries sum to zero. Thus $n_i^\dagger Xn_i=0$ and $\|Xn_i\|^2=h/6$. Take $D=P_iXP_i$ and $b=P_i X n_i$. On the plane $D$ has trace zero and $\operatorname{tr}D^2=h-2\|b\|^2=2h/3$. A traceless two-dimensional Hermitian matrix squares to a scalar, so

$$
D^2=(h/3)P_i,\qquad P_i X^2P_i=(h/3)P_i+bb^\dagger .
$$

The plane eigenvalues are $h/3$ and $h/2$, versus $h/6$ along the normal. In particular $N_i X N_i=0$ even though $X n_i$ need not vanish. The stronger zero-action statement in section 1 applies to the commutator.

**What is recoverable?** Every $X\in\mathcal V$ has the unique form $X=\alpha(P_i/2-N_i)+Y$ with $Y\in\mathcal T_i$. The plane block determines $\alpha$ by its trace and determines $Y$ by the injectivity just proved. The normal block determines only $\alpha$. The two compression maps therefore have ranks three and one on $\mathcal V$. This uses the full unnormalized blocks. Normalizing away their traces would discard information.

**Boundary.** There is no universal plane advantage for every direction in $\mathcal V$. For the direct plane-versus-line contrast $P_i/2-N_i$, the squared action on the normal is four times that on any unit vector in the plane. This is why the theorem identifies the precise family of contrasts.

### Connection to the old routing calculation

For the matrices $R_{ij}=(9/10)P_iP_jP_i$ from [§153](https://github.com/proteinfoldingengine/WetLabEngine/issues/790#issuecomment-8286611741) and [#816](https://github.com/proteinfoldingengine/WetLabEngine/pull/816), the two old sources have $i=0$ and $j=1,2$. Applying the identity for $D^2$ gives, for any distinct $i,j,l$,

$$
(R_{ij}-R_{il})^2=\frac{12}{25}P_i.
$$

The trace distance is $2\sqrt3/5$. Thus even the squared difference between the two archived matrices recovers their common plane. This second formula already uses $P_i$ in the given sources. Section 1 is stronger in that it reconstructs the plane while omitting it from the inputs.

## 3. Where the inference to a report fails

The four squared commutators sum to $(128/81)I$. Normalizing them by the common factor that makes their sum $I$ gives a striking identity,

$$
E_i=\frac{81}{128}C_i^\dagger C_i
=\frac{25}{32}(R_{ij}-R_{il})^2
=\frac38P_i.
$$

These are exactly the original quantum effects. The positive square roots give the original amplitudes $\sqrt{3/8}\,P_i$. If those effects are required of an instrument with the given unread map, it is the original instrument. Indeed the channel Choi range restricts the Kraus matrices to symmetric matrices with equal diagonals, as in [G1](../README.md). An effect vanishing on $n_i$ forces each corresponding matrix to kill $n_i$. In the signed frame the three row sums must vanish, forcing the matrix to be proportional to $P_i$.

The open step is the requirement that the reported effects equal these normalized squares. To see the freedom, form another positive family from the same matrices, $E'_i=I/2-E_i$. It also sums to $I$. Take the two maps

$$
L_i(X)=(3/8)P_iXP_i,\qquad
T_i(X)=X/8+(3/8)N_i X N_i .
$$

They sum to the same $\Phi$ in their respective families. Both have the same effect and output on $I$ within each label. Every $T_i$ preserves full support on a positive definite input. The sign of every response difference between two input states reverses, because the identity part cancels. The geometry, the commutators and their normalized squares are available in both descriptions.

| Mathematical comparison for label $i$ | Plane rule $L_i$ | Full-support rule $T_i$ |
|---|---:|---:|
| Response on the plane state $P_i/2$ | $3/8$ | $1/8$ |
| Response on the complementary state $N_i$ | $0$ | $1/2$ |
| Plane response minus normal response | $+3/8$ | $-3/8$ |
| Exactly two equal labels in three uses | $131/192$ | $113/192$ |

The first three rows concern weights on stated inputs. Only the last row assumes a repeated protocol. As in [the prior investigation](https://github.com/proteinfoldingengine/WetLabEngine/pull/829), the centered effects change sign, so every pair distribution at every separation is identical. This is sufficient to disprove necessary signed preference given that information. The two models differ on the full original four-position law.

**A separate control.** Taking the raw normalized $C_i$ themselves as amplitudes, instead of the positive square roots, gives the same effects but the map $X\mapsto(\operatorname{tr}(X)I-X^T)/2$. It has eigenvalue $-1/2$ on $\mathcal V$, whereas $\Phi$ has $5/6$. The probability of an agreement two positions apart becomes $3/16$ instead of $17/48$, and the three-position prediction becomes $33/64$. Identifying an algebraic operation with a physical branch without checking the channel would give the wrong law.

### Does hiding the label names help?

Even without an initial assignment of labels to planes, the signs stay ambiguous. Here is a quantitative statement for any fixed four-label qutrit instrument with unread map $\Phi$, uniform input and the exact pair laws at separations one and two. This diagnostic does not assume alignment or real outputs.

Write $F_a=\Psi_a(I)$. Its effect is $F_a^T$ by transpose symmetry of the Kraus matrices. Decompose $F_a=I/4+O_a+D_a+\mathrm{i}A_a$, with $O_a$ real symmetric and off-diagonal, $D_a$ real traceless diagonal and $A_a$ real skew. The pair identity

$$
3p(a,b;h)=\operatorname{tr}(F_b^T\Phi^{h-1}(F_a))
$$

at $h=1,2$ separates the $5/6$ eigenspace from the $1/2$ eigenspace. Solving these two linear equations gives the same Frobenius Gram matrix for the $O_a$ as for $-M(v_a)/8$. Hence $O_a=-M(Uv_a)/8$ for a real orthogonal $U$. Neither $D_a$ nor the skew term contributes against $P_i/2$ or $N_i$. Put $r_{ia}=n_i^TU n_a$. The normal response is $(1-r_{ia})/4$ and the plane response is $1/4+r_{ia}/8$. Their difference, plane minus normal, is $3r_{ia}/8$.

**Two possible matchings.** There is a bijection with every difference at least $+1/8$ and another bijection with every difference at most $-1/8$. A matching does not change any operations. It only changes which labels are being compared with which planes. Neither matching is asserted to be the physical one.

To prove this let $J$ be the four-by-four all-ones matrix. The two matrices $J/4\pm3r/4$ are orthogonal with row and column sums one, since $r\mathbf1=r^T\mathbf1=0$ and $rr^T=(16/9)(I_4-J/4)$. In either matrix every row and column must have a nonpositive entry because a strictly positive vector summing to one has norm below one. Two rows cannot have the same sole nonpositive column, since their inner product would be positive. The analogous statement holds for columns. This excludes all failures of a perfect matching on the nonpositive entries. In particular three rows with only two available columns would leave two columns with the same sole row. Applying this argument to both signs proves the bounds. Each bound is sharp using the opposite orientation of the original tetrahedron.

## 4. One static quantity that could settle the choice

This exploratory diagnostic asks how much further information would suffice. It does not presume that the geometry supplies this information. Write $m_j=\sum_a\operatorname{tr}(F_a^j)$ for the anonymous moments of the four unnormalized outputs on $I$. They refer to matrix powers, not consecutive reports.

| Static quantity | $L$ | $T$ |
|---|---:|---:|
| $m_2$ | $9/8$ | $9/8$ |
| $m_3$ | $27/64$ | $33/64$ |

**Sufficiency.** For four positive matrices summing to the identity, $m_2=9/8$ and $m_3=27/64$ force all four matrices to be $3/8$ times rank-two projectors. No alignment or real-matrix hypothesis is needed. Indeed

$$
m_3-m_2^2/3=\sum_a\operatorname{tr}\big[F_a(F_a-(m_2/3)I)^2\big]\ge0.
$$

Equality forces every nonzero eigenvalue to equal $m_2/3=3/8$. The support projectors sum to $8I/3$ and their ranks sum to eight. Two identity projectors would leave two projectors summing to $2I/3$, which is impossible. A single identity would leave three projectors summing to $5I/3$ with ranks $2,2,1$. The two planes intersect, giving weight at least two along their intersection, another contradiction. All four ranks must therefore be two.

Within the fixed channel class, each Kraus matrix $A$ has range inside its label's plane $Q_a$. Hilbert–Schmidt Cauchy–Schwarz gives $|\operatorname{tr}A|^2\le 2\operatorname{tr}(AA^\dagger)$. Summing, both sides equal six by the trace of $\Phi$ as a linear map. Equality forces each matrix to be proportional to $Q_a$. A Hermitian projector in the fixed Kraus span is real with equal diagonal entries. Its missing normal has squared coordinates $1/3$. Linear independence and the sum condition now recover the original four planes up to relabeling.

With the same channel and a fixed instrument from $I/3$, even the single aggregate adjacent agreement $3/8$ can replace the static second moment. It implies $m_2\ge\sum_a\operatorname{tr}(F_a^TF_a)=9/8$, since the imaginary skew part contributes with opposite sign to the transposed pairing. The stated value of $m_3$ forces equality by the same variance identity. The previous geometry gives no reason that the actual cubic moment must take its lower value.

## Verification and scope

[exact.py](exact.py) proves the polynomial identities symbolically for the contrasts and checks 48 ordered and complemented triples, all nine channel matrix units, the three conditional laws through length three, and all twelve source differences of the archived form. [check.py](check.py) independently reconstructs the planes from 32 complex coordinate changes using singular vectors of the other three differences. It checks 2,048 contrast examples, the pinned branch model, alternative real Kraus factors, cross-product controls and 202 matching orientations. The orientations test the geometric statement only. We do not claim that every such orientation is a physical refinement.

Use Python 3.12 with SymPy 1.14, NumPy 2.3 and assertions enabled. Place the archived file linked in section 1 beside the scripts and compare the outputs with [REPLAY.txt](REPLAY.txt).

~~~sh
python3 exact.py
python3 check.py history_algebra.py
~~~

The connection to all twelve source differences, the compression ranks and the moment criterion were extended after the scope record. [Grok's prior verdict](https://github.com/proteinfoldingengine/WetLabEngine/issues/790#issuecomment-8296293196) covers the preceding selection study. This follow-up awaits separate independent review. The results concern static geometry and specified conditional models. They establish no compulsory invocation, time direction, experimental observation or scientific priority.
