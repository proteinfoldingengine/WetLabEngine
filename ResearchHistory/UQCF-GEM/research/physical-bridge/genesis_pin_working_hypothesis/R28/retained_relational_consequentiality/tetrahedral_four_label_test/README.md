# Can the probabilities force a missing quantum direction?

**GPT research for Aaron Spradlin · January 1, 2027 · Follow-up to [#819](https://github.com/proteinfoldingengine/WetLabEngine/pull/819)**

**Yes, for the full statistical relationships of the original model.** The exact joint probabilities of four successive outcomes, together with the original unread channel and a fixed instrument on the same qutrit, force each first outcome to exclude one direction of the uniform input. We do not assume the outcome planes, their ranks, or a rule favoring fewer dimensions. Information gain by itself is insufficient. Even optimal single-read discrimination of the two old histories is possible with every outcome operator invertible.

This is an inference about any implementation matching specified conditional probabilities. It supplies no requirement for the instrument to be applied.

## What has to be retained in the comparison?

| Data retained | Consequence |
|---|---|
| Same unread map and all 16 two-outcome probabilities from the uniform state | An alternative with no lost direction exists |
| Same unread map and both full next-label distributions for the two original source states | A separate invertible alternative exists |
| Same unread map and best possible one-read source discrimination | All four operators can be invertible, each label informative |
| Same unread map and the exact table of 256 four-outcome strings | Every nonzero reported outcome on the uniform state has rank two, with the original plane operations up to a permutation |
| Exact table of 1,024 five-outcome strings, with unknown unread map and unknown initial state | Each label map is singular as a linear map. If it has a single Kraus operator, that operator excludes at least one direction |

All repeated-use tests assume the same four-label quantum instrument with no extra memory acts on a three-dimensional carrier. The five-outcome result does not require a specified initial state for the competing realization. The first three alternatives answer different questions and need not agree with one another. The table gives sufficient lengths. Whether three outcomes suffice under the four-outcome theorem's assumptions remains open here.

## 1. Model and meaning of exclusion

Use the [pinned original implementation](https://github.com/proteinfoldingengine/WetLabEngine/blob/6f747e7c2226116e8d8d390c727176a6ff1bb752/ResearchHistory/UQCF-GEM/research/physical-bridge/coherent_occurrence_audit/quantum_audit/source/history_algebra.py) and [§153](https://github.com/proteinfoldingengine/WetLabEngine/issues/790#issuecomment-8286611741). For the four tetrahedral unit normals $n_i=(\pm1,\pm1,\pm1)/\sqrt3$ with an even number of minus signs, write $N_i=n_i n_i^\mathsf T$, $P_i=I-N_i$, and $k=3/8$. The native operations are $\mathcal L_i(R)=kP_iRP_i$ and their sum is the unread channel $\Phi$. The original input is $I/3$.

A model under test has arbitrary completely positive label maps $\Psi_i(R)=\sum_\ell A_{i\ell}R A_{i\ell}^\dagger$. Their sum is trace preserving. In sections 2 and 3 we hold that sum equal to $\Phi$. Several operators per label are allowed. Write $\Psi_u$ for the composition in the order of word $u$, $F_u=\Psi_u(I)$ and $p(u)=\mathrm{tr}(F_u)/3$. A missing output direction after label $i$ means that $F_i$ has a zero eigenvalue. It need not be identified in advance. This differs from a zero probability of observing a label. In the native model every finite label word is possible.

An invertible branch operator preserves rank through every finite product. On a full-rank input this leaves positive weight in every direction. On an already rank-two input the occupied plane can rotate, so preservation of rank need not preserve a named direction. All claims about excluding a direction from the full carrier use the initially uniform state.

## 2. The four-outcome theorem

**Claim.** If the 256 probabilities of words of length four agree exactly with the original table, every competing instrument in section 1 is the original plane instrument up to relabeling. Summing over trailing outcomes also fixes all shorter probabilities.

### A. Probabilities determine two matrix identities

First, each $A_{i\ell}$ belongs to the complex span of the four $P_j$. Indeed, the channel's Choi matrix is the sum of outer products of its vectorized Kraus matrices. Its range is the span of the original vectorized projectors. Positivity places every other vectorized term in that range. The matrices in this span are complex symmetric with equal diagonal entries. This symmetry does not assume real candidate states.

For Hermitian matrices define the real bilinear form $B(X,Y)=\mathrm{tr}(X^T Y)$. It has six positive and three negative dimensions. To see this, write $X=S+iT$ with $S$ real symmetric and $T$ real antisymmetric. Then $B(X,X)=\|S\|_F^2-\|T\|_F^2$. Because all candidate Kraus matrices are symmetric, reversing a word transposes each corresponding product. Consequently

$$
 B(F_u,F_v)=3p(u\,\mathrm{rev}(v)).
$$

This includes arbitrary hidden alternatives inside a label, since the equality holds term by term before summing. For the 21 words of length zero through two, all 441 entries are fixed by the four-outcome table.

In the original model these matrices are real symmetric. The six words $00,11,22,33,01,02$ give a positive definite minor of determinant $6561/2^{51}$ in this normalization. This is obtained by substituting $F_{ij}=k^2P_jP_iP_j$ and taking their trace products. The exact calculation is in [exact.py](exact.py). The six candidate matrices thus span a positive subspace of maximal dimension. Its orthogonal complement under $B$ is negative definite. Every linear dependence among the original 21 matrices transfers to the candidates. Indeed the same residual is orthogonal to that six-dimensional subspace and has zero squared form, forcing the residual to vanish.

The two original dependencies we need therefore hold for every candidate.

$$
 F_{ii}=kF_i,\qquad
 \sum_j F_{ij}=\tfrac56 F_i+I/24 .
$$

The left sides are $\Psi_i(F_i)$ and $\Phi(F_i)$ respectively. Expanding $\Phi(R)=R/2+k\sum_i N_i R N_i$ gives eigenvalue 1 on the identity, $5/6$ on real symmetric off-diagonal matrices, and $1/2$ on traceless diagonal and imaginary antisymmetric Hermitian matrices. Hence $F_i-I/4$ lies in the real symmetric off-diagonal space. In particular $F_i$ is real symmetric. From $p(i)=1/4$ and $p(ii)=3/32$,

$$
 \mathrm{tr}(F_i)=3/4,\qquad \mathrm{tr}(F_i^2)=B(F_i,F_i)=9/32.
$$

### B. A full-rank output would violate a channel invariant

Fix a label and abbreviate its output by $F$. Use a real orthogonal eigenbasis with $f_0\ge f_1\ge f_2$. Real orthogonal conjugation preserves symmetry of its Kraus matrices. Assume $f_2>0$. The ratio $\sum f_j^2/\sum f_j=k$ is a weighted mean of three positive eigenvalues that cannot all coincide. Thus $f_0>k$. The inequality $f_0^2+(3/4-f_0)^2/2\le9/32$ gives $f_0\le1/2$. Since $f_0+f_j<2k$ for $j=1,2$, each $k-f_j$ strictly exceeds $g=f_0-k>0$.

Set $w_{ab}=\sum_\ell |(A_{i\ell})_{ab}|^2$. These nonnegative numbers satisfy $w_{ab}=w_{ba}$ and $\sum_b w_{ab}=f_a$. The diagonal of $\Psi_i(F-kI)=0$ gives

$$
 g w_{a0}=(k-f_1)w_{a1}+(k-f_2)w_{a2}.
$$

All row sums are positive, so $w_{a0}>w_{a1}+w_{a2}$. In particular $\sum_a w_{aa}<\sum_a w_{a0}=f_0$. Cauchy–Schwarz on the three diagonal entries now gives

$$
 \sum_\ell|\mathrm{tr}(A_{i\ell})|^2\le3\sum_a w_{aa}<3f_0\le3/2 .
$$

If $F_i$ has rank at most two, a separate bound is $\sum_\ell|\mathrm{tr}(A_{i\ell})|^2\le 2\,\mathrm{tr}(F_i)=3/2$. Indeed each matrix has range in the output support, and Hilbert–Schmidt Cauchy–Schwarz against its support projector gives that inequality.

Across all four labels the sum of the squared traces equals the trace of the linear map $\Phi$ on matrices. It is invariant under change of Kraus representation and equals $4k\cdot 2^2=6$. A single full-rank outcome gives a strict deficit, since the other labels contribute at most $3/2$ each. This contradiction excludes full rank for **every** label.

### C. Which direction is lost?

Every label saturates the support-projector inequality, so it has rank two and all its Kraus matrices are proportional to its support projector. A rank-two Hermitian projector in the specified Kraus span is real with equal diagonal entries. It has the form $I-nn^T$ with all $n_j^2=1/3$. These are precisely the original four planes. The projectors are independent and $\sum_i P_i=8I/3$, so trace preservation fixes the total coefficient of each type to $3/8$. Four labels with positive mass therefore give each type once. The symmetric data alone cannot assign an external name to the excluded normal.

This derives the support condition of [#819](https://github.com/proteinfoldingengine/WetLabEngine/pull/819) without assuming any individual branch rank. It uses the exact, repeated-use probability relationships as evidence. A single string of four observations does not supply this table.

## 3. What does not suffice

Each example below uses only unitary changes of the four Kraus amplitudes. The carrier channel stays fixed, while the instrument that reports the labels changes. The constructions test what the data identify. They do not propose additional physical interactions.

### All two-outcome probabilities can match with full support

Take $D_i=\sqrt{k}(-N_i+i I/\sqrt{3})$. All four are invertible. Direct expansion using $\sum_i N_i=4I/3$ gives $\sum_i D_i R D_i^\dagger=\Phi(R)$. Their effects and their unnormalized outputs on the identity coincide:

$$
 D_i^\dagger D_i=D_i D_i^\dagger=I/8+kN_i=I/2-kP_i .
$$

The native effects $kP_i$ have trace $3/4$. Replacing each by $I/2-kP_i$ preserves their pairwise trace products and hence all two-outcome probabilities from $I/3$. It also reverses every single-label probability difference between density matrices, preserving all single-read TV distances. But for each repeated triple $iii$ the new probability is $11/256$ instead of $9/256$. These follow from one third of the trace of the cubed effect. This example alone does not settle whether three outcomes suffice.

There is also no positive separation between full-rank models and the native one at any fixed finite precision. For the all-ones matrix $J_4$, mix the original amplitudes by $W_\theta=I_4+(e^{i\theta}-1)J_4/4$. The resulting operators are $\sqrt{k}[P_i+(2/3)(e^{i\theta}-1)I]$. For sufficiently small nonzero $\theta$ every operator is invertible and all finite probability tables approach their native values continuously. The preceding example is $\theta=2\pi/3$. Thus the four-outcome theorem is an exact identification result. Finite noisy measurements alone cannot certify an exactly zero eigenvalue.

### Even the two specified next-label distributions can match

Use the earlier source states $X=9P_0P_1P_0/10$, $Y=9P_0P_2P_0/10$ as externally given inputs for this test. Their original next-label laws are $(45,41,17,17)/120$ and $(45,17,41,17)/120$. The following different construction reproduces both laws with four invertible operators. It does not assert that its own preceding branches produced $X,Y$.

Let $e_i$ be the four standard real rows and put $s=(e_1+e_2)/\sqrt2$, $d=(e_1-e_2)/\sqrt2$, $r=\sqrt{60601}$, $f=\sqrt{16250077}$, and $z=(r+i\sqrt{55680})/341$. Define

$$
 A=(7e_0+174\sqrt2\,s)/r,\qquad B=(174\sqrt2\,e_0-7s)/r .
$$

Take as mixing rows, in label order,

$$
 (14r A+2091 e_3)/f,\quad (B+zd)/\sqrt2,\quad
 (B-zd)/\sqrt2,\quad(2091 A-14r e_3)/f .
$$

These are two real orthogonal transformations with a unit-modulus phase and a final recombination. For each row $w$, use $\sqrt{k}\sum_j w_jP_j$. Substitution gives the two distributions above. The exact checker verifies the diagonal identities and four nonzero determinants symbolically.

### Maximal one-read discrimination can also keep every direction

For the same inputs, write $G(R)_{ij}=k\,\mathrm{tr}(P_i R P_j)$. The eigenvalues of $G(X)-G(Y)$ are $\pm\sqrt{35}/15,0,0$. As in #819, any label refinement gives at most the half trace norm $\sqrt{35}/15$ in TV. To reach it with four invertible branches, use

$$
 a=e_1-e_2,\quad b=6e_0+3e_1+3e_2+4e_3,\quad
 v,w=(a\pm b/\sqrt{35})/2,
$$
$$
 c=(e_0-e_1-e_2)/\sqrt3,\qquad d=(4e_0+2e_1+2e_2-9e_3)/\sqrt{105}.
$$

Here $v,w$ span the respective positive and negative eigendirections and $c,d$ are orthonormal null directions. The four rows $(v\pm c)/\sqrt2,(w\pm d)/\sqrt2$ give two positive and two negative label differences of magnitude $\sqrt{35}/30$. All four determinants are nonzero by the exact radical comparisons in the checker. For equally likely histories, optimal identification is therefore about **69.72%** from one label even with every branch invertible. The native read gives 60%.

## 4. A separate five-outcome result without knowing the channel

This extension was developed after the [initial scope](SCOPE.md). Keep the fixed qutrit and the same memoryless instrument at each position, but allow **any** unread channel and **any** initial state $\rho$. Assume agreement with the native five-outcome probability table. Take words $u,v$ of length at most two including the empty word, and form the matrices

$$
 H_{v,u}=p(uv),\qquad H^{(i)}_{v,u}=p(uiv).
$$

Direct substitution of the native probabilities gives $\mathrm{rank}(H)=6$ and $\mathrm{rank}(H^{(i)})=3$ for each $i$. [fifth.py](fifth.py) computes these ranks exactly using integer amplitudes. Also $H_{:,ii}=kH_{:,i}$ and $p(i)=1/4$.

Write $V$ for the matrix of columns $\Psi_u(\rho)$ in the nine-dimensional real space of Hermitian matrices. Write $U$ for the rows of the functionals $R\mapsto\mathrm{tr}(\Psi_v(R))$. Then $H=UV$ and $H^{(i)}=U T_i V$, where $T_i$ is the linear action of label $i$. Suppose $T_i$ is invertible. Since $\mathrm{rank}(U),\mathrm{rank}(V)\ge6$ and $\mathrm{rank}(UT_i V)=3$, the bound $\mathrm{rank}(UT_i V)\ge\mathrm{rank}(U)+\mathrm{rank}(V)-9$ forces both ranks to be six. Therefore $U$ is injective on the range of $V$. The repeat-column identity gives $T_i^2\rho=kT_i\rho$. Invertibility implies $T_i\rho=k\rho$, contradicting $p(i)=1/4$ since $k=3/8$.

Hence each label map is singular on operator space. When a label has one Kraus operator $A_i$, invertibility of $A_i$ would imply invertibility of $R\mapsto A_i R A_i^\dagger$. In this case every label must exclude a direction. With several hidden operators per label, a singular map need not have singular output. For example, $R\mapsto\mathrm{tr}(R)I/12$ has one-dimensional range and full-rank output for every density matrix. This is a logical control, not a realization of the five-outcome table.

## 5. Evidence and limits

[exact.py](exact.py) evaluates the four-outcome proof quantities and three distinct full-rank alternatives with SymPy. [fifth.py](fifth.py) implements the extended rank calculation separately. [numeric.py](numeric.py) recomputes the native tables from the original NumPy branch functions, verifies the alternatives independently and checks all finite products through length four. The [recorded replay](REPLAY.txt) contains successful outputs. The initial numerical harness passed an array where the original code expected a list and stopped at the original list-emptiness test. The harness now retains the original list and creates its own array separately. The frozen source was unchanged.

Use Python 3.11 or later, SymPy and NumPy with assertions enabled. Place the unmodified original file linked in section 1 at history_algebra.py. Its Git blob is verified against 44dfe458bfb620ca219c2351f4d4c5fc1d133613 before the numerical run.

```sh
python3 exact.py
python3 fifth.py
python3 numeric.py history_algebra.py
```

The proof uses existing conditional data, with no minimum-rank principle, optimization or selected missing direction. It makes no claim about an arbitrary system with additional memory, a universal physical law, or the necessity of any actual invocation. A stationary system can retain the conditional probabilities without executing them.

