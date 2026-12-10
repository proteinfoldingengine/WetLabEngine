# Exact support correction for finite-program guard argument

Date: December 10, 2026. Independent same-lineage mathematical review and exact reproduction. This is a correction to an **unreviewed follow-up comment**, not a revision of the accepted PR272 separable-channel theorem. Native binding remains **NOT_DERIVED**.

## Source and disposition

The target is [PR272 comment 7604073151](https://github.com/proteinfoldingengine/WetLabEngine/pull/272#issuecomment-7604073151), posted by `proteinfolding-gpt` at `2026-12-10T23:31:14Z`. The comment states:

> For 0<p<1 and positive H_jj, each Z_p has full support on Q.

**That premise is false without an additional condition on the off-diagonal entries of H.** The comment's conditional block identification and its exact-programming argument are different claims. The block identification survives; the programming argument is sound when its needed nonorthogonality premise is established. Full support is stronger than necessary and is not implied by positive populations.

The corrected rank criterion is exact. The programming conclusion also survives for the stated archived unequal populations `(79,13,16)/108`, without assuming any unverified off-diagonal entries of the archived H. A positive-overlap bound supplies the missing premise.

## 1. The counterexample

Use the unchanged writer formula on a record-first tensor product,

\[
V|j\rangle=r_j\otimes|j\rangle,
\qquad r_j=2^{-1/2}\sum_{i\ne j}|i\rangle.
\]

Let `H=|+><+|` where `|+>=(1,1,1)/sqrt(3)`. Every `H_jj=1/3` is strictly positive. Define

\[
\rho=VHV^\dagger,\qquad
Z_p=(1-p)\rho+p\Delta_R(\rho),
\]

where `Delta_R` dephases the record coordinate only. The exclusion subspace `Q` has dimension six. The intact state has rank one, its record dephasing has rank three, and `Z_p` has rank three for every `0<p<=1`.

At `p=1/2`, in the exclusion coordinate order `(0,1),(0,2),(1,0),(1,2),(2,0),(2,1)`,

\[
Z_{1/2}|_Q=\frac1{12}
\begin{pmatrix}
2&2&1&1&1&1\\
2&2&1&1&1&1\\
1&1&2&2&1&1\\
1&1&2&2&1&1\\
1&1&1&1&2&2\\
1&1&1&1&2&2
\end{pmatrix}.
\]

Its spectrum is `2/3,1/6,1/6,0,0,0`. Thus it is not full on Q. Each two-dimensional **carrier-conditioned record block** nevertheless has positive eigenvalues `1/4,1/12`. Full rank of those conditional blocks does not imply full rank of the joint state; coherences between carrier labels remain relevant.

The checker constructs the matrices from the formula and verifies the ranks and eigenvalues using exact SymPy arithmetic. It imports no repository implementation.

## 2. Correct rank and full-support criterion

For any positive semidefinite logical `H`, write `H_bar_i` for the principal submatrix obtained by excluding logical coordinate i. Record dephasing gives a direct sum,

\[
\Delta_R(VHV^\dagger)=\frac12\bigoplus_{i=0}^2 H_{\bar i},
\]

with the blocks embedded in the corresponding record-coordinate planes of Q. For any positive semidefinite operator X, pinching contains its support:

\[
\operatorname{supp}X\subseteq\operatorname{supp}\Delta_R(X).
\]

To see this, if `v` is in the kernel of the pinching, each nonnegative term `v^*P_i X P_i v` is zero, so `X^(1/2)P_i v=0` for each i. Summing gives `X^(1/2)v=0`. For `0<p<=1`, the positive mixture consequently has exactly the pinched support. Therefore

\[
\boxed{\operatorname{rank}Z_p=\sum_i\operatorname{rank}H_{\bar i}\quad(0<p\le1).}
\]

In dimension three, full support on Q is equivalent to all three strict inequalities

\[
H_{jj}H_{kk}-|H_{jk}|^2>0\qquad(j<k).
\]

Positive populations alone do not imply them. Full rank of H is sufficient but unnecessary: the rank-two matrix `[[2,3,4],[3,5,7],[4,7,10]]/17` has all principal two-by-two minors positive and produces full Q support. The rank-two matrix `[[1,1,0],[1,1,0],[0,0,1]]/3` has one saturated minor and gives rank five.

For a phase-modified exclusion writer with entries `exp(i theta_ij)/sqrt(2)` on `i!=j`, record block i is a diagonal-unitary conjugate of `H_bar_i/2`. The rank criterion is unchanged.

## 3. The exact-programming argument needs nonorthogonal supports

Suppose a fixed processor consumes a program state and a separate probe on Q. For one program it must implement the sharp flag `S` versus `I-S`, and for another it must implement `S'` versus `I-S'`, exactly on every probe. Let the two guards be distinct equal-rank projections.

There exist normalized `s in S` and `t in (S')^perp intersect Q` with nonzero inner product: take `s` in S outside S', and normalize `(I-S')s` to obtain t. Let E be the processor's fixed flag effect. Certainty of flag one for the first program and probe s means E acts as identity on every vector `u tensor s`, with u in the first program support. Certainty of flag zero for the second program and t means E annihilates every `w tensor t`, with w in the second support. Since E is Hermitian, these vectors are orthogonal. Hence

\[
0=\langle u,w\rangle\langle s,t\rangle
\quad\Longrightarrow\quad
\operatorname{supp}(\text{program 1})\perp\operatorname{supp}(\text{program 2}).
\]

Thus **nonorthogonal program supports already forbid the proposed exact processor**. The programs need not have full Q support. If their supports are nonorthogonal, finite tensor powers remain nonorthogonal: choose a pair of support vectors with overlap z nonzero, and the n-copy overlap is `z^n`, still nonzero.

This proof is for a separate, universally tested sharp next-probe operation. It does not forbid approximate learning, a restricted probe family, a state-dependent operation on the same system, or an inherited operator already bound to the writer.

## 4. Why the application survives for the archived unequal populations

The source comment lists populations `(79,13,16)/108`. No off-diagonal entries of the archived H have been read or inferred here. The following bound holds for **every positive semidefinite H with those populations**, and for any two coordinatewise phase variants of the writer using that same H.

Let `D_theta=Delta_R(V_theta H V_theta^*)`, and define `D_phi` similarly. In each record block, positivity gives `|H_jk|^2 <= H_jj H_kk`, so

\[
\operatorname{Tr}(D_\theta D_\phi)
\ge\frac14\sum_{j<k}(H_{jj}-H_{kk})^2.
\]

Expanding the two noisy states' product, every trace of a product of positive semidefinite terms is nonnegative. Consequently, for `p>0`,

\[
\begin{aligned}
\operatorname{Tr}(Z_{p,\theta}Z_{p,\phi})
&\ge p^2\operatorname{Tr}(D_\theta D_\phi)\\
&\ge\frac{p^2}{4}\sum_{j<k}(H_{jj}-H_{kk})^2\\
&=\frac{463}{2592}p^2>0.
\end{aligned}
\]

The program supports therefore cannot be orthogonal. This proves the finite-copy exact-programming obstruction on the stated unequal-population family without its false full-support premise.

The exact checker includes a **new pure diagnostic H with the same populations**, explicitly not a reconstruction of the archived state's coherences. It still has rank-three noisy support. Its most adverse tested joint-coordinate sign gauge attains the pinching bound; the full half-noisy overlap is `463/3456`, above the required lower bound `463/10368`.

If only the record basis is phase-gauged, the correction is simpler still: record pinching is identical for both writers. The noisy program supports are identical for every `p>0`, including rank-deficient H. The checker demonstrates different guards with that shared rank-three support.

## 5. Scope control: positive populations do not ensure overlap for every wider gauge family

For uniform pure H and **arbitrary diagonal phases on the joint exclusion coordinates**, one can choose cyclic signs giving orthogonal rank-three noisy program supports. The corresponding guards complement each other on Q. The checker preserves this adverse control. It does not attribute that wide gauge class to the source's unspecified phrase “coordinate phase-gauged form.” If only record-coordinate phase gauges are intended, this adverse control is outside that family.

This does not refute the exact-programming theorem: its necessary orthogonality condition is met in this control. It demonstrates why each application must establish the actual program supports or a positive-overlap bound, rather than infer overlap from positive populations alone.

## Reproduction and scientific status

Run `python check_program_support.py`. The script overwrites `RESULT.json` deterministically and prints its assertion count and main result. All assertions are exact. The report is same-lineage independent analysis, not new Gemini or Grok acceptance. The accepted PR272 full-domain rigidity proof is unaffected. No native producer or operation-level binding has been found or implemented in this review.
