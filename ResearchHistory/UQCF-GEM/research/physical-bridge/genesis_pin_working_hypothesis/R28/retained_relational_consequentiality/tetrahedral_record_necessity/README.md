# When do the tetrahedral relationships require a record?

**GPT research for Aaron Spradlin · 1 January 2027 · follow-up to [#817](https://github.com/proteinfoldingengine/WetLabEngine/pull/817)**

The original relationships are consistent with the carrier remaining unchanged and no further event occurring. Even granting the full unread operation on the carrier leaves the classical record undetermined. A sharper statement follows if each outcome must exclude at least one direction of the initially uniform carrier. That premise alone forces the four original kinds of outcome, up to splitting a label into identical types. Their directions and probabilities need not be prescribed separately.

| What is given | What follows |
|---|---|
| The original state and possible operations | The state can remain fixed with no new label |
| The full unread carrier operation | It admits four perfectly uniform labels, even for different inputs |
| The same operation implemented by an isometry with the whole complementary output retained | That output distinguishes every pair of distinct input density matrices in principle |
| The same operation and a proper output subspace for each reported outcome on an initially uniform carrier | The original plane records are forced up to relabeling and splitting |
| The original labelled instrument, when applied | The label law is specified by the instrument itself |

The last four rows are conditional. Neither an application nor a label register can be inferred merely from the availability of the original matrices.

## 1. Static carrier and the missing premise

Use the [original qutrit source](https://github.com/proteinfoldingengine/WetLabEngine/blob/6f747e7c2226116e8d8d390c727176a6ff1bb752/ResearchHistory/UQCF-GEM/research/physical-bridge/coherent_occurrence_audit/quantum_audit/source/history_algebra.py) of [§153](https://github.com/proteinfoldingengine/WetLabEngine/issues/790#issuecomment-8286611741). The four unit vectors $n_i$ have components $\pm1/\sqrt3$ with an even number of negative signs. Put $N_i=n_i n_i^\mathsf T$, $P_i=I-N_i$, $H_i=\mathrm{ran}(P_i)$, $k=3/8$ and $M_i=\sqrt{k}P_i$. The original labelled branch sends $R$ to $M_i R M_i^\dagger$. Summing over labels gives the unread operation

$$
\Phi(R)=k\sum_i P_i R P_i=\frac12 R+k\sum_i N_i R N_i
$$

because $\sum_i N_i=4I/3$. The two hidden histories of [#816](https://github.com/proteinfoldingengine/WetLabEngine/pull/816) give $X=9P_0P_1P_0/10$ and $Y=9P_0P_2P_0/10$. With the native labels the two probability vectors differ by $(0,1/5,-1/5,0)$. Their total variation distance (TV) is $1/5$.

A countermodel to compulsory occurrence keeps the qutrit at its given state, retains these matrices as possible operations, and contains no later use of them. For example $I/3$ is stationary both under no operation and under $\Phi$. The complete conditional probability table is still defined. For any words $u,v$ with products $K_u$ (first factor on the right), let $p(u)=\mathrm{tr}(K_uK_u^\dagger)/3$ and $R_u=K_uK_u^\dagger/(3p(u))$. The adjoint identity $K_{\mathrm{rev}(v)}=K_v^\dagger$ gives

$$
p(uv)=3p(u)p(v)\,\mathrm{tr}(R_u R_{\mathrm{rev}(v)}).
$$

That static table specifies what a call would do. No ordered string is asserted to have occurred. No null outcome is added to the instrument. If one instead postulates an already populated outcome string, a record has been put into the premise. The uniform marginal cannot distinguish absence from unread action. On a general state the identity operation and $\Phi$ differ.

**No independent commuting register is hiding on this qutrit.** Any matrix commuting with all $P_i$ must preserve every normal line. Any three normals are independent, and their sum equals minus the fourth. Linearity forces one common eigenvalue. Thus the commutant is scalar. This rules out a nontrivial sharp commuting record of all four relationships on this carrier. It does not exclude a noncommuting distinction already present in $X$ or $Y$.

An even stronger nondisturbance test uses a common operation that leaves the four single-face states $P_i/2$ fixed individually. Every Kraus matrix $A$ must take each $H_i$ into itself, since positive output terms cannot cancel population outside a plane. Then $A^\dagger$ preserves all four normal lines and is scalar. This operation must be the identity, with source-independent probabilities in any refinement. This argument concerns new records from a common operation, with no pre-existing access to the source label. Fixing just the uniform average is weaker.

## 2. The same unread action allows zero classical record information

Take $z=(1+i\sqrt{15})/4$ and $U_i=P_i+zN_i$. These are unitary. For every input matrix,

$$
\frac14\sum_i U_i R U_i^\dagger
= \left(1+\frac{2(\mathrm{Re}\,z-1)}3\right)R+\frac{|z-1|^2}{4}\sum_i N_i R N_i
=\Phi(R).
$$

The four operators $U_i/2$ give probabilities $1/4$ for every density matrix. This is equality of the full unread map, including its action with a spectator. It changes the labelled operations. The native label statistics in §153 still distinguish the two inputs.

No extra branch direction is needed in the algebra. With $J$ the four-by-four all-ones matrix, the amplitude lists are related by

$$
W=\frac{(1-z)I_4+(3z/8)J}{2\sqrt{k}},\qquad
U_i/2=\sum_j W_{ij}M_j.
$$

On the constant line and its orthogonal complement the numerators have eigenvalues $1+z/2$ and $1-z$, both of modulus $2\sqrt{k}$. Thus $W$ is unitary. The four labels in the alternative description carry no source information, even over repeated uses of this particular instrument. Each label remains equally likely for every conditional state.

As a separate demonstration, a uniformly mixed four-level control and a controlled $U_i$ realize exactly this map. The control marginal stays uniform on all inputs, the full joint map is reversible, and the uniform-control plus uniform-carrier state stays fixed. Correlations can depend on other inputs. This auxiliary control is a counterexample under an implementation hypothesis and is not proposed as an ingredient of the original stationary qutrit.

## 3. What any complete coherent implementation must retain

The branch Gram matrix $G(R)_{ij}=\mathrm{tr}(M_i R M_j^\dagger)$ is defined algebraically. It becomes the complementary output of the isometry $\psi\mapsto\sum_i M_i\psi\otimes |i\rangle$ when that isometry is physically implemented. Every isometric implementation of the same carrier channel with the complete complementary system retained has the same Gram matrix up to an isometric embedding. To see this, vectorize the Kraus matrices into the four columns of $L$. They are independent, and the Choi matrix is $LL^\dagger$. Any other factorization $BB^\dagger=LL^\dagger$ has $B=LC$ with $CC^\dagger=I_4$, by equality of ranges and a left inverse for $L$. This only changes the complementary output by an isometry.

The $P_i$ span the complex symmetric matrices with equal diagonals, including $I$ and $S_{ij}=|i\rangle\langle j|+|j\rangle\langle i|$ for distinct coordinate indices. The products $S_{ij}S_{jh}$ for three different indices give the off-diagonal matrix units. The squares give pairwise diagonal sums, spanning all diagonals. Hence $P_jP_i$ span the full matrix algebra and $G$ is injective on all input matrices. This means different density matrices give different complementary density matrices. It does not imply perfect discrimination, a physical recovery channel or a realized outcome.

For the source pair,

$$
15[G(X)-G(Y)]=
\begin{pmatrix}
0&3&-3&0\\
3&3&0&2\\
-3&0&-3&-2\\
0&2&-2&0
\end{pmatrix}.
$$

The difference has eigenvalues $0,0,\pm\sqrt{35}/15$. Its trace distance is $\sqrt{35}/15$. Every finite labelled refinement gives TV at most that value, by taking diagonal entries of the embedded difference and grouping labels. The upper endpoint is attained by reading its eigenbasis. The lower endpoint zero is attained in section 2. Continuous unitary changes of basis give every intermediate value. Thus for equal priors the best source identification from a **single** label ranges from 50% to about 69.72%, with 60% for the native read. The [long-record result in #816](https://github.com/proteinfoldingengine/WetLabEngine/pull/816) uses many applications.

The whole complementary output in this result includes any purification of an initially mixed environment. The mixed control in section 2 is only part of that complete system.

## 4. When proper outcome supports force the original records

Consider any finite quantum instrument with the same unread $\Phi$. Allow an arbitrary number of Kraus matrices $A_{b\ell}$ per reported label $b$. For the uniform input, put

$$
B_b=\frac{1}{3}\sum_\ell A_{b\ell}A_{b\ell}^\dagger,\qquad p_b=\mathrm{tr}(B_b),\qquad r_b=\mathrm{rank}(B_b).
$$

Ignore zero-probability labels. These are dimensions of conditional output supports on the original qutrit. They do not count memory bits.

**Theorem.** The probability-weighted mean $\sum_b p_b r_b$ is at least two. If every label has $r_b<3$, all labels must have rank two and their operations, after grouping identical types, are precisely $R\mapsto (3/8)P_i R P_i$ for the original four planes.

*Proof.* The scalar $\sum_{b,\ell}|\mathrm{tr}(A_{b\ell})|^2$ depends only on the channel. It is the quadratic form of its Choi matrix on the vectorized identity, equal here to $4k\cdot 2^2=6$. For the projector $F_b$ onto the range of $B_b$, positivity gives $F_b A_{b\ell}=A_{b\ell}$. Cauchy–Schwarz for the Hilbert–Schmidt inner product gives

$$
6=\sum_{b,\ell}|\mathrm{tr}(F_b A_{b\ell})|^2
\le\sum_{b,\ell}r_b\,\mathrm{tr}(A_{b\ell}^\dagger A_{b\ell})
=3\sum_b p_b r_b .
$$

If every support is proper, the mean is at most two, so equality holds throughout. All nonzero labels have rank two. Equality forces each $A_{b\ell}$ to be a scalar multiple of the same $F_b$ for that label. By the Choi range argument above, each $F_b$ is symmetric with equal diagonals. A Hermitian symmetric projector is real. A rank-two such projector is $I-nn^\mathsf T$ with all $n_j^2=1/3$. Up to sign these are exactly the four tetrahedral normals, without prescribing any face for a label. The four projectors are independent, so trace preservation fixes the grouped coefficients to $3/8$. Splitting a type between labels in fixed proportions gives no extra source information.

For such a refinement the original [#817 bound](https://github.com/proteinfoldingengine/WetLabEngine/pull/817) applies, and its actual unread change of $5/36$ on the indicated principal line is already fixed by the carrier channel. The proper-support condition is an additional premise. The four unitaries disprove its necessity from $\Phi$ alone.

### The full equality case when individual labels may have rank three

If only the mean equals two, the same equality argument allows $F_b$ to be one of $I,N_i,P_i$. Group equal types. Exactly one scalar $0\le t\le1$ describes every possible set of grouped operations.

| Type of output | Operation for each type | Number of types before omitting zero weights |
|---|---|---:|
| Plane $i$ | $tk P_i R P_i$ | 4 |
| Normal line $i$ | $(1-t)k N_i R N_i$ | 4 |
| Full carrier | $(1-t)R/2$ | 1 |

For a proof, let the coefficients of the three rows be $c_i,b_i,a$. Expand the Choi matrix in the independent vectorized $N_i$ columns, using $I=(3/4)\sum_i N_i$. Each off-diagonal coefficient for distinct $j,h$ must satisfy

$$
\frac9{16}\left(a+\sum_i c_i\right)-\frac34(c_j+c_h)=\frac9{32}.
$$

Hence all $c_i=c$ and $a=1/2-4c/3$. Comparing diagonal entries gives $b_i+c=k$. Nonnegativity gives $t=c/k$ in the unit interval. Conversely the table realizes $\Phi$ by the identity in section 1. A label merging different types need not attain equality, since its output support can grow.

**Information consequence.** For any pair of input density matrices with difference $\Delta$, the full-carrier label has zero probability contrast and $\mathrm{tr}(N_i\Delta)=-\mathrm{tr}(P_i\Delta)$. Thus the TV for every equality case is $k\sum_i|\mathrm{tr}(P_i\Delta)|/2$, precisely the native TV. For $X,Y$ this is $1/5$. No preference for minimum mean dimension is assumed. The bound describes possible instruments.

## 5. Checks and scope

The source, predictions and controls are recorded in [SCOPE.md](SCOPE.md). [exact.py](exact.py) uses SymPy to compare the maps on all nine matrix units, determine ranks, test the linear family, reject incorrect alternatives and verify the signal for every ordered pair of distinct previous faces sharing a current face. [numeric.py](numeric.py) checks the independently evaluated original branch functions, the unitary change of basis, maximal and silent readouts, and the controlled realization. It solves the coefficient system using the channel's matrix representation instead of the Choi coefficients.

Use Python 3.11 or newer with assertions enabled, SymPy and NumPy. At the source commit linked in section 1, save the unmodified file as history_algebra.py. Its Git blob must be 44dfe458bfb620ca219c2351f4d4c5fc1d133613. The numerical checker verifies that identifier before loading the file. Run the following in the evidence directory.

```sh
python3 exact.py
python3 numeric.py history_algebra.py
```

[Local replay](REPLAY.txt) contains the successful outputs. During development, the initial exact comparison of the line-plus-identity endpoint failed because Python divided two integers into a floating 0.5. The result had 0.666666666666667 in place of the exact 2/3. The endpoint now uses an exact rational 1/2. No tolerance was introduced in the symbolic test.

The derivations address the finite qutrit model. They do not demonstrate a new physical law or compel the appearance of an outcome. There is no assumption of an initially blank record in the static argument. The controlled example and complete complementary output are explicitly conditional implementations.
