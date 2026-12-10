# What the archived pointer and carrier can reveal together

This paper calculation separates a conditional prediction from a causal response. It uses the qutrit channels, isometry, event projectors and ordered closure amplitude at scientific source `33710b92f7d89e6bdc73c31d49f0fe50c6010c38`. The interfaces occur in `predictive_consumer.py`, `record_dilation.py` and `relative_commutant.py`. Their composition into the test below and the choice to read both outputs are supplied. The prior [shared-thread probe calculation](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7573450287) identified the same symmetric qutrit effect as a test of coherence after a supplied repair. This calculation starts from the archived unconditioned channel and does not invoke that repair.

## Preparation and probe

The [prospective contract](CONTRACT.md) at `2e2bfd2d1498325b8b0ec17c43a41fe25d26f2ef` fixes the numerical and exact tests. The proof below also records analytical consequences, including a conservative nonzero-leakage bound. Exact verification files cover only the contracted cases.

All tensor products use pointer R first and carrier C second. Let \(\Delta\) remove off-diagonal entries in the coordinate basis, \(P_j=|j\rangle\langle j|\), \(u=(1,1,1)^T/\sqrt3\), \(A=|u\rangle\langle u|\), and \(T=I-A\). The archived third active qutrit event is \(T\). We call the complementary outcome \(A\) loss and the outcome \(T\) pass. These are labels for effects whose probabilities we calculate. Actual access to the complementary branch remains an operational premise.

For \(K_i=(I-P_i)/\sqrt2\), the archive's vertical stack realizes

\[
V=\sum_i|i\rangle_R\otimes K_i,\qquad
V|j\rangle=|v_j\rangle_R\otimes|j\rangle_C,\qquad
v_j=\frac1{\sqrt2}\sum_{i\ne j}|i\rangle.
\]

The isometry follows from \(\sum_i K_i^\dagger K_i=I\). Its joint state \(Z=V\rho V^\dagger\) has zero weight in the matching projector \(E=\sum_i|i,i\rangle\langle i,i|\). The two marginal states are

\[
Z_R=\sum_j\rho_{jj}|v_j\rangle\langle v_j|,\qquad
\sigma=Z_C=\frac{\rho+\Delta\rho}{2}.
\]

For the second equality, the distinct \(v_j\) have inner products \(1/2\).

The loss and pass input controls are prepared separately from the R read. Applying the archived sharp path at strength one to \(I/3\) gives unnormalized states \(A/3\) and \(T/3\), with probabilities \(1/3\) and \(2/3\) respectively. Their normalized states are \(A\) and \(T/2\), and their pooled state equals \(I/3\). Conditioning on these outcomes would consume a branch-selection resource. The primary input H below uses an unconditional channel.

## Exact carrier maps and the limit of conditioning

The symmetric vector overlaps every \(v_j\) by \(\sqrt{2/3}\). Consequently the carrier states, including their branch weights, are

\[
L(\rho)=\operatorname{Tr}_R[(A\otimes I) Z (A\otimes I)]
=\frac23\rho,\qquad
P(\rho)=\sigma-L(\rho)=\frac{3\Delta\rho-\rho}{6}.
\]

These linear identities hold on all matrix units, hence also on complex input states. For unit trace the branch probabilities are \(2/3\) and \(1/3\), independent of \(\rho\). The normalized carrier states are \(\rho\) and \((3\Delta\rho-\rho)/2\). Neither branch requires an old coordinate label. The state seen when outcomes are ignored is always \(\sigma\). This follows from the two formulas, and more generally the partial trace over R is invariant under every trace-preserving operation confined to R. Thus a local measurement of R cannot, by itself, change the unconditional carrier state.

When the same symmetric effect is also used on C, put \(x=\operatorname{Tr}(A\rho)\). The joint table in loss, pass order has rows for R and columns for C.

\[
\begin{pmatrix}
2x/3&2(1-x)/3\\
(1-x)/6&(1+x)/6
\end{pmatrix}.
\]

The loss probabilities are \(p_R=2/3\), \(p_C=x/2+1/6\) and \(p_{AA}=2x/3\). Their covariance is \((3x-1)/9\). Since the measurements act on separate factors, either order gives the same joint probabilities. Those probabilities alone cannot select a direction of influence.

The product control \(Z_R\otimes\sigma\) has the same two local states. Each normalized carrier branch equals \(\sigma\), giving zero covariance. Dephasing R in the coordinate basis also gives identical conditional carrier states \(\sigma\), because each diagonal element of \(A\) is \(1/3\). This latter control changes the R marginal and its loss probability to \(1/3\), so it answers a different question. Removing correlations by replacing Z with the product of its marginals can introduce matches.

Dephasing C changes both branch states to \(\Delta\rho\) after normalization, since \(\Delta\) is linear and commutes with maps acting on R. It leaves the marginal R unchanged. The input dephasing control \(\rho\mapsto\Delta\rho\) before V produces the same joint output as coordinate dephasing on C afterward. This follows immediately by expanding \(V|j\rangle\langle k|V^\dagger=|v_j\rangle\langle v_k|\otimes|j\rangle\langle k|\).

## An unconditioned archived input

The contraction in the active plane is

\[
M=\begin{pmatrix}1/2&-1/3\\0&2/3\end{pmatrix}.
\]

For input \(I/3\) the absorbing qutrit channel puts \(MM^\dagger/3\) in the active block. All missing trace goes to the anchor. No outcome is selected in this preparation. It gives

\[
H=\frac1{108}\begin{pmatrix}79&0&0\\0&13&-8\\0&-8&16\end{pmatrix}.
\]

For this state \(x=23/81\). The original matching weight is zero and \(p_{AA}=46/243\). The negative real coherence between the last two coordinates makes this joint probability smaller than \(2/9\). A test that only looks for excess joint loss would miss it.

The ordered qutrit amplitude from the predictive consumer has the form \(B=0\oplus M\). The success effect on C is

\[
B^\dagger B=0\oplus
\begin{pmatrix}1/4&-1/6\\-1/6&5/9\end{pmatrix}.
\]

For a carrier state of the same diagonal as H and real off-diagonal entry \(z\) in the active block, the success weight is \(437/3888-z/3\). The corresponding predictions are

| Condition on R | Carrier active coherence \(z\) | Probability of success on C |
| --- | ---: | ---: |
| Loss | \(-2/27\) | \(533/3888\) |
| Pass | \(1/27\) | \(389/3888\) |
| Ignore R | \(-1/27\) | \(485/3888\) |

The conditional difference is \(1/27\). Both the product and pointer-dephased controls give \(485/3888\) on each conditional branch. The same baseline applies without measuring R. Thus the conditional difference is accessible in joint statistics, whereas an autonomous consumer would still need a physical mechanism that has access to the outcome.

The linear formula from event readings in the archived predictive consumer assumes a real symmetric lifted state with zero anchor coherences. This hypothesis holds for the three H-derived states above. For arbitrary states, one should use the direct effect \(B^\dagger B\).

## Which classical accounts are excluded?

A single binary joint table can always be generated by a classical shared variable sampling its four entries. The extra information comes from the independently specified coordinate exclusion and the calibrated tensor-product effects \(A_R,A_C\). Coordinate exclusion and the symmetric probe are generally incompatible settings on the same subsystem and refer to ensembles prepared in the same state.

In fact, a classical simulation reproduces **all the tables tested here** if one does not impose those quantum measurement assumptions. For each fixed preparation draw a hidden tuple \((i,j,a,b,s)\) with probability

\[
p_{\rm coord}(i,j)\ p_{\rm binary}(a,b)\ p_{\rm success}(s\mid a).
\]

The coordinate setting returns \(i,j\). The binary setting returns \(a,b\). The binary R and later success setting returns \(a,s\). Marginalizing the same tuple reproduces each table, including the unconditional success rate. Values for a zero-weight conditioning event may be assigned arbitrarily. The construction supplies no claims for unmeasured cross-settings or for sequential disturbance beyond the named statistics. In the trusted quantum test the responses are restricted to those allowed by the calibrated local effects on a common state. This distinction is why a separability violation can coexist with this classical simulation.

Consider any separable state with \(e=\operatorname{Tr}(E Z)=0\). Every pure product term \(x_R\otimes y_C\) in a convex decomposition has zero matching weight by positivity. Its coordinate supports are disjoint. Let their cardinalities be \(k,l\). Then \(k+l\le3\), and Cauchy–Schwarz gives \(p_R\le k/3\), \(p_C\le l/3\) on this term. It follows by convexity that

\[
p_R+p_C\le1,\quad p_{AA}\le2/9,\quad p_R\le2/3.
\]

If \(p_R=2/3\), each term must saturate the individual upper bound, forcing \(k=2,l=1\), \(p_C=1/3\) and \(p_{AA}=2/9\). More generally, each term obeys

\[
2p_R-3p_{AA}\le2/3.
\]

Indeed if \(k=1\), then \(p_R=1/3\) and \(p_{AA}\ge0\). Otherwise \(l=1\) forces \(p_{AA}=p_R/3\). The inequality extends linearly to mixtures. The H preparation gives \(62/81\), exceeding \(2/3\) by \(8/81\). This rules out separable states obeying these trusted quantum measurement constraints. It establishes no device-independent Bell test, dynamical initiation, or exclusion of arbitrary classical simulations.

### Tolerance for nonzero matching weight

Here is one conservative bound for possible imperfect exclusion. For any separable state,

\[
2p_R-3p_{AA}\le\frac23+\frac{11}{3}\sqrt{3e}.
\]

For one normalized product term write \(X_i=|x_i|\), \(Y_i=|y_i|\), \(d=X^T Y\), \(s_X=\sum_{i<j}X_iX_j\), and similarly \(s_Y\). Then \(d\le\sqrt{3e}\). The product value \(p_R(2-3p_C)\) is at most \((1+2s_X)(1+2s_Y)/3\) by bounding interference terms in absolute value. The maximal eigenvalue of \(XX^T+YY^T\) is \(1+d\), so evaluating its quadratic form at the all-ones vector yields \(2+2(s_X+s_Y)\le3(1+d)\). In three coordinates each unordered pair of distinct indices overlaps every other pair. Therefore

\[
s_Xs_Y\le\sum_i X_iY_i
\Big(\sum_{j\ne i}X_j\Big)
\Big(\sum_{k\ne i}Y_k\Big)\le2d.
\]

Combining the bounds gives the stated inequality for each product and concavity of the square root extends it to mixtures. For the nominal H witness value alone, exclusion leakage below \((8/297)^2/3\) suffices. This threshold assumes the witness value itself is exact, with no allowance for measurement uncertainty, drift or calibration error.

## Additional analytical checks

Let \(G=\operatorname{diag}(1,w,w^2)\), where \(w\) is a primitive cube root of unity. Rotating R by G leaves all coordinate probabilities unchanged. With the R effect fixed at A, the new unnormalized loss state on C is \(G\rho G^\dagger/6\), because \(\langle u|Gv_j\rangle=-w^j/\sqrt6\) for zero-based j. For \(\rho=A\) this gives zero joint loss, since \(1+w+w^2=0\). Carrying the effect along to \(GAG^\dagger\) recovers the original carrier branches and binary table by unitary covariance of the partial trace.

The unbiased pointer \(\sigma_R=\operatorname{Tr}_C(VV^\dagger/3)=(I+3A)/6\) has a simple largest eigenvalue \(2/3\), with complementary eigenvalue \(1/6\). Hence \(A=2\sigma_R-I/3\) selects the same ray directly from this reference state and transforms covariantly under rephasing. This is an algebraic calibration statement. It does not implement a physical measurement of an unknown state, or establish that a receiver has the reference and uses it.

For input \(\rho=A\), the two conditional C states are \(A\) and \((I-A)/2\), with orthogonal supports. The two symmetric binary probes agree perfectly. The separable comparison

\[
Z_{\mathrm{binary}}=\frac23 A\otimes A+
\frac13\left(\frac{I-A}2\right)\otimes\left(\frac{I-A}2\right)
\]

has the same local states and the same binary table. Its matching probability is \(1/3\). The coherent preparation has zero matching probability, so the exclusion test separates them.

For the entire image \(V\rho V^\dagger\), separability is equivalent to \(\rho\) being diagonal in the coordinate basis. A diagonal input gives a mixture of \(|v_j\rangle\otimes|j\rangle\). Conversely each nonzero \(\rho_{ij}\), \(i\ne j\), produces a principal two-by-two block of the carrier partial transpose on \(|i,i\rangle,|j,j\rangle\) whose diagonal entries vanish and whose off-diagonal magnitudes are \(|\rho_{ij}|/2\). Its determinant is negative. A separable state has positive partial transpose, since each transposed local density matrix remains positive and the decomposition is convex. This establishes the characterization. Some coherences cancel in \(x\), so the particular symmetric probe need not witness every entangled state in this family.
