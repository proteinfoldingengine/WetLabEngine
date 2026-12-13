# Which old records suffice for exact transmission?

**Genesis Pin · 13 December 2026 · author derivation and numerical controls · unreviewed**

[Revision 18](https://github.com/proteinfoldingengine/WetLabEngine/pull/357) asks what an occurrence makes accessible to a later response. [PR 360](https://github.com/proteinfoldingengine/WetLabEngine/pull/360) quantifies conditional costs. [PR 361](https://github.com/proteinfoldingengine/WetLabEngine/pull/361) excludes old records from future operations. We vary that boundary while leaving the unread carrier law fixed.

**Main result.** After at least three identical weak occurrences, a helper can enable perfect transmission of an unknown state on a heralded fraction of trials by returning one classical bit from an allowed subset of coherent records **if and only if the subset contains the first and last records**. A single joint test on those two suffices even with the entire middle unread. Across any hidden occurrence, successful record effects must themselves be entangled. Measuring the two records separately and comparing classical answers fails. These statements use the access model below.

For a qutrit at strength 1/2 and depth 11, the input is an unknown logical qubit in a known plane, possibly entangled with a reference. The percentages include every trial in the denominator.

| Information reaching the receiver alongside the carrier | Exact success | Scope |
|---|---:|---|
| Independent bit with the correct frequency | 0 | Same carrier marginal |
| One scalar-sector test on one register | 0 | Some reference entanglement survives with the bit |
| Separate first and last tests with classical processing alone | 0 | Middle unread |
| One joint first and last test | 0.212038% | Achieved, even for the entire qutrit |
| All individual scalar tests, one bit for unanimous success | 27.372991% | Restricted to these tests |
| Collective test on every record, independent of the plane | 31.572545% | Optimal for the entire qutrit |
| Collective test on every record, adapted to the plane | 35.849261% | Optimal for the known plane |

The first and last success probability is optimal **only** for direct identity on the full carrier before decoding. We have no optimality claim for more general decoders on that subset. Measurement of an environment with classical assistance has established precedents, including [Gregoratti and Werner, Quantum Lost and Found](https://arxiv.org/abs/quant-ph/0209025). No literature priority is asserted.

## What is supplied

* **Accepted input.** Grant a first occurrence, a finite ordered prefix of length $m$, an input isometry $E:\mathbb C^r\to\mathbb C^d$ with $2\le r\le d$, and an independent pure record for each writer call. Occurrence count is an index. No physical clock is derived.
* **Inherited.** Use the Haar weak-ray law of fixed strength $0<\eta<1$, the stacked pure dilation and the sharp two-outcome face at strength one. See [the frozen sources](https://github.com/proteinfoldingengine/WetLabEngine/tree/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization) and [the scalar test in PR 342](https://github.com/proteinfoldingengine/WetLabEngine/pull/342). Records are still quantum degrees of freedom before readout.
* **New assumption.** At the end a helper can perform a specified binary measurement jointly on a specified subset of the actual records. Only the classical answer goes to the receiver. There is no message, intervention or carrier bypass before completion, no auxiliary shared entanglement and no access to a purification of inaccessible records. The receiver may perform any conditional completely positive (CP) trace-nonincreasing decoder on the terminal carrier. A fresh isometric suffix gives no additional power. These rules differ from recovery using the old quantum records alone.
* **Success.** The sum over all successful branches must act as $p\,\mathrm{id}_r$ on all matrix units, preserving every reference. Thus the Choi matrix has rank one for $p>0$. Every positive contribution to it has that same support. A flag reports success after a supplied operation. No native initiation follows.

Write $D_t(X)=tX+(1-t)\operatorname{Tr}(X)I/d$. The elementary unread call is $D_\lambda$ with

$$
\lambda=1-\frac{(\sqrt{1+(d-1)\eta}-\sqrt{1-\eta})^2}{d+1}.
$$

Indeed, expand $K(q)=\sqrt{1-\eta}\,I+(\sqrt{1+(d-1)\eta}-\sqrt{1-\eta})Q$ with $Q=|q\rangle\langle q|$. Use $\int Q=I/d$ and $\int QXQ=(X+\operatorname{Tr}(X)I)/(d(d+1))$. Under composition coefficients multiply. Set $a=\lambda^m$, $b=(1-a)/d$. Use unnormalized Choi vectors $|A\rangle\!\rangle=\sum_i |i\rangle\otimes A|i\rangle$ and $P_A=|A\rangle\!\rangle\langle\!\langle A|$. The unread code Choi matrix is

$$
J=aP_E+b I_{rd}.
$$

It is strictly positive. Thus no nonzero decoder on the carrier alone can give perfect recovery. The positive replacement term already gives a separable reference and full-rank carrier, so every nonzero decoder transmits some of that term. An independent bit cannot change the argument.

## A hidden occurrence requires a joint quantum operation

Pick any single inaccessible writer and divide accessible records into earlier and later sets. For a particular reported bit let $B$ be its effect and fix the successful decoder. Replace the hidden channel by $D_0$, complete replacement. The original channel contains $(1-\lambda)D_0$, so every successful exact branch has only exact or zero output on this component. Conversely, $D_0$ has strictly positive Choi matrix and hence CP-dominates a sufficiently small positive multiple of $D_\lambda$. All wiring on either side is CP and linear in that slot. A nonzero success in the original circuit must therefore remain nonzero under replacement.

Feed half a maximally entangled state into the code. With replacement, the state just before reading the records factors as $\rho_{RL}\otimes\sigma_{TC}$ where $R$ is the reference, $L$ the earlier accessible records, $T$ the later accessible records and $C$ the terminal carrier. Inaccessible records have been traced out. The reported state on $R,C$ equals

$$
(\Phi_\rho\otimes\Psi_\sigma)(B^{\mathsf T})
$$

with CP maps $\Phi_\rho(X)=\operatorname{Tr}_L[(I\otimes X^{\mathsf T})\rho]$ and $\Psi_\sigma(Y)=\operatorname{Tr}_T[(Y^{\mathsf T}\otimes I)\sigma]$. This follows on product matrix units. The final decoder is also local. Local CP filters preserve positivity under partial transpose (PPT) and cannot increase Schmidt number, since they take each pure term of any decomposition to terms of no larger Schmidt rank. A maximally entangled logical pair is non-PPT and has Schmidt number $r$. Consequently every bit effect contributing positive exact success must be **non-PPT and have Schmidt number at least $r$ across each hidden cut**. The conclusion applies to each outcome even if one allows more messages.

If the first or last register is missed, one side of this cut is empty. This proves necessity. Even with both endpoints, separable measurements across a hidden cut fail, including adaptive local measurements with only classical communication. Neither claim excludes partial transmission, approximate recovery or a mechanism requiring much less than exact recovery.

## Two endpoints suffice

Take a Hermitian Hilbert–Schmidt orthonormal basis $F_0=I/\sqrt d,F_1,\ldots,F_{d^2-1}$ with the remaining elements traceless. A minimal endpoint Kraus family is $K_i=\sqrt{c_i}F_i$ where $\kappa=(1-\lambda)/d$, $c_0=d\lambda+\kappa$ and $c_i=\kappa$ otherwise. The physical pure record differs from this minimal record by an isometry on its populated subspace. Transport each endpoint effect by those isometries. This is a choice of readout on the actual writer.

For any matrix $H$ use the following row on the last and first record factors, in that order,

$$
w(H)_{ji}=\frac{\operatorname{Tr}(F_j F_i H^\dagger)}{\sqrt{c_jc_i}} .
$$

For any intervening Kraus word $M$, completeness gives

$$
\sum_{ji}w(H)_{ji}K_j M K_i
=\sum_i F_i H^\dagger M F_i
=\operatorname{Tr}(H^\dagger M) I.
$$

No middle label enters the measurement. Rows for $H=F_h$ are orthogonal, with squared norms

$$
L_0=\frac{c_0^{-2}+(d^2-1)\kappa^{-2}}{d},
\qquad L_1=\frac{d-2/d}{\kappa^2}+\frac{2}{d c_0\kappa}
$$

for the scalar and each traceless direction respectively. To check this Gram matrix, sum the unweighted inner products first. Completeness gives $d$ times the Hilbert–Schmidt inner product. Each slice with one index zero contributes $1/d$ times that inner product. Their intersection contributes only the scalar entry $1/d$. Reweight the slices by the inverse Kraus scales.

Project onto the span of the normalized bras, grouping all these rows into a single yes outcome. Their complement is the no outcome. The middle channel has coefficient $u=\lambda^{m-2}$. Summing its squared Kraus coefficients in each basis direction gives the exact success probability

$$
p_{\rm ends}=\frac{du+(1-u)/d}{L_0}
+\frac{(d^2-1)(1-u)}{dL_1}>0.
$$

It remains positive even for a completely replacing middle. The conditioned identity exploits correlations with both ends. The unconditional carrier remains $D_{\lambda^m}$, so the bit really must reach the receiver.

For direct identity on the full carrier, each successful row must take every $M$ to a scalar multiple of $I$ by rank-one Choi support. The middle spans all matrices for $m\ge3$. The maps $M\mapsto K_j M K_i$ form a basis of linear maps on matrices by vectorization. Thus the entire success space on the minimal records is exactly the $d^2$ rows above, one for every linear functional of $M$. Any successful effect is bounded by their orthogonal projector. This proves the stated limited optimality.

### Common and independent rotations

The projector is invariant under simultaneous conjugation on the endpoint operator spaces. The scalar and traceless weights are invariant and the span simply replaces $H$ by $UHU^\dagger$. It needs no preferred external axis. If the two conjugations are independent, the minimal record at each end has the inequivalent multiplicity-one scalar and irreducible traceless representations. The latter is irreducible because an invariant complex subspace is an ideal of the simple Lie algebra of traceless matrices, by differentiation. Independent averaging therefore yields a positive combination of the four product projectors onto those sectors. Every independently invariant effect on these two records is separable and fails the cut test. A common frame alone also permits the identity action and an idle receiver. Covariance permits the joint test without requiring it.

## How much can one bit do with all records?

For $2\le r\le d<2r$, the best total exact heralded probability over all binary record measurements and conditional decoders is

$$
p_* = a+\frac b r.
$$

**Achievability.** For input $EE^\dagger/r$ the complementary record has the nonzero spectrum of $J/r$, by the pure reference dilation. The unique leading record eigenline pairs with $|E\rangle\!\rangle/\sqrt r$. Projection onto that line gives success Kraus operator $\sqrt{p_*}E$ up to phase. The other Choi block is $b(I-P_E/r)$. Decoding by $E^\dagger$ suffices. The line is calibrated using the known code, without learning the unknown state.

**Why the two answers cannot both contribute.** Any binary measurement yields $J=J_0+J_1$ with positive blocks. Conversely such a split on the code is realizable on the pure records. In the Schmidt basis of a purification, use the transpose of $J^{-1/2}J_0J^{-1/2}$ as the first effect on its support and complete by the complement. If both bits permit nonzero success, choose one successful decoder matrix $F$ for the first and $G$ for the second. Each must have full row rank $r$ since it takes some supported Kraus operator to a nonzero multiple of $I_r$. For every Kraus matrix $A$ in the corresponding Choi support, $FA$ or respectively $GA$ is scalar by purity of successful logical Choi output.

Let $\Pi=I-P_{I_r}/r$ and $T_F=\Pi(I_r\otimes F)$ and define $T_G$ likewise. We must have $T_F J T_G^\dagger=0$ since the first term of the split is killed on the left and the second on the right. The signal part has rank at most one. The noise part is $b\Pi(I_r\otimes FG^\dagger)\Pi$. Put $h=\operatorname{rank}(FG^\dagger)>0$, since two $r$-dimensional row spaces cannot be orthogonal when $d<2r$. If $h=r$, the two projections leave rank at least $r^2-2\ge2$. If $0<h<r$, left multiplication by $FG^\dagger$ has a kernel containing a nonzero-trace matrix (a projector on a kernel vector). Restricting the input to traceless matrices retains the entire image. That image cannot contain the identity, so the output projection leaves rank $rh\ge2$. Cancellation is impossible.

**One winning bit.** Rotate the successful decoder Kraus family so that on some supported $A_0$ only its first matrix $F$ has a nonzero product. For every other supported $A$ choose $t$ so $F(A-tA_0)=0$. The difference has rank at most $d-r<r$. All other decoder matrices take the difference to scalars, necessarily zero by that rank bound. They therefore vanish on the entire support. The remaining $F$ is a contraction. From $pP_{I_r}\le(I_r\otimes F)J(I_r\otimes F^\dagger)$, testing the normalized Bell vector gives

$$
p\le a\frac{|\operatorname{Tr}(FE)|^2}{r^2}
+b\frac{\operatorname{Tr}(FF^\dagger)}{r^2}
\le a+b/r.
$$

**Dimension control.** At $d=2r$, use orthogonal embeddings $E,H$ with complementary images and $Q_A=I_r\otimes AA^\dagger$. Split into

$$
J_0=(a+b/r)P_E+b(Q_H-P_H/r),\qquad
J_1=(b/r)P_H+b(Q_E-P_E/r).
$$

Both are positive, sum to $J$, and give total $a+2b/r$ under $E^\dagger,H^\dagger$. At $d=4,r=2,a=1/2$ this is $0.625$ versus $0.5625$. We do not extend the optimum past its dimension assumption.

## A weaker task needs less access

The earlier scalar test on any one pure register has a yes operation $p_0\,\mathrm{id}$ with $p_0=\lambda+(1-\lambda)/d^2$. The normalized no operation is $D_{-1/(d^2-1)}$ by subtraction. For a Bell pair on the code the partially transposed normalized Choi matrix of $D_t$ on the embedded code has eigenvalues $(1-t)/(rd)\pm t/r$, and on the orthogonal carrier block just $(1-t)/(rd)$. A scalar no outcome is PPT. Further local channels preserve that property.

Test $k$ separate registers and send a bit for all yes. The yes probability is $p_0^k$, with conditional coefficient $\lambda^{m-k}$. All other histories are PPT, and their mixture is PPT. The flagged reference and carrier have negative partial transpose exactly for $\lambda^{m-k}>1/(d+1)$. This keeps both bit values. Any untested call precludes exact recovery for this separate scalar scheme. With all $m$ tested, only all yes can succeed exactly, with probability $p_0^m$.

For $d=3,\eta=1/2,r=2$, $\lambda=7/8$ and $p_0=8/9$. At depth 11 the unread coefficient is $0.23019113$. One correctly paired scalar flag yields $0.26307558$ on yes and total flagged negativity $0.00774849$. At depth 12 one flag no longer gives a negative partial transpose. If the depth-11 flag is correctly associated with probability $s$ and independently redrawn at the same frequency otherwise, the yes coefficient becomes $s\lambda^{10}+(1-s)\lambda^{11}$. The no mixture remains PPT. The precise crossing for this witness is

$$
s>\frac{1/4-\lambda^{11}}{\lambda^{10}-\lambda^{11}}=0.602378104\ldots
$$

This threshold applies only to the specified mixture. In the independent control the genuine answer is diverted and the received bit has the same frequencies. Averaging over the true answer leaves exactly the original carrier. For any signal with perfect identity on success, mixing in a positive fraction of the full-rank blind block also defeats exact transmission.

### Reading a classical history instead

If every continuous ray label was first dephased in its fine basis and only a finite classical message is allowed, every positive-probability message has full-rank Choi matrix. To see this, suppose a vector annihilates the Kraus products on the code for that message. Its squared overlap integrates to zero against a nonnegative response function, so the overlap vanishes on a positive-Haar-measure set of words. It is real analytic in the ray projectors and therefore vanishes identically on the connected product space. Fix all rays except the first. The remaining left factor is invertible and the first Kraus family spans all matrices, since rank-one projectors span them and the affine modification rescales scalar and traceless components by nonzero factors. Right restriction to $E$ spans every $d$ by $r$ matrix. The annihilating vector is zero. Thus even randomized finite messages cannot give exact success in this model. The argument does not apply to a discrete ray design or to infinite-precision reporting of the selected word.

## What was actually checked

[Scope and prospective supplements](SCOPE.md) record the order. The first analysis preceded the endpoint proposal. The resource audit was proposed after the endpoint replay. The assertions in the proofs carry the universal conclusions. Numerical controls cover the following finite cases.

| Replay | Executed checks | Largest residual |
|---|---|---:|
| [access.py](access.py) · [result.json](result.json) | 120 compact cases, 240 cross-block tests, 6 raw code or full qutrit cases through depth 3, dimension control and scalar flags | $1.15\times10^{-12}$ |
| [endpoints.py](endpoints.py) · [endpoint-result.json](endpoint-result.json) | 60 compact cases, 22,464 raw qutrit words at depths 3 and 4, 7 direct-space nullities, 5 association checks | $4.02\times10^{-15}$ |
| [cut.py](cut.py) · [cut-result.json](cut-result.json) | 12 complete-replacement cases and the depth-11 qutrit. Common rotations, negative partial transpose of the joint effect, independent averaging and reference states | $3.56\times10^{-14}$ |

Compact checks use $d=2,3,4,5$ and $\eta=1/4,1/2,3/4$. The first uses depths $1,2,3,11,20$, the endpoint study $3,4,11,20,100$. Raw prefixes use the four mutually unbiased qutrit bases with the original ray operator divided by $\sqrt{12}$. They reproduce the unread second moment. The tilted code is orthogonal to $(\sqrt3,\sqrt2,\sqrt6)/\sqrt{11}$. Larger depths use channel-equivalent Kraus arrays. No long raw history is claimed. Frequency matching is an exact product control and the partial mismatch uses a convex mixture. There is no sampled shuffle or noisy hardware trial.

Run in this directory with Python and NumPy, assertions enabled. The author used Python 3.12.16 and NumPy 2.3.5. Each replay was repeated with byte-identical JSON in that environment. Other numerical libraries may change the last digits. Tolerance for numerical equality is $10^{-9}$.

    OPENBLAS_NUM_THREADS=1 python access.py
    OPENBLAS_NUM_THREADS=1 python endpoints.py
    OPENBLAS_NUM_THREADS=1 python cut.py

The three helper files are exact Git blobs from the pinned source. Their identifiers are checked by the replays and listed in result.json. The cut replay imports the endpoint computations and checks them again.

## Implication for initiation

The same inherited writer admits all of the following continuations. The receiver can remain idle. A separate reader can reveal a little entanglement. A coherent joint reader can sometimes recover the unknown state exactly. Identical unconditional carrier behavior and identical answer frequencies can accompany zero recovery if the true bit goes elsewhere. No choice among these continuations follows from the rank opening or the covariance of the successful projector.

**Next falsifiable target.** Trace one unchanged consumer of the actual writer records across a missed occurrence. Calculate its induced effect on the two sides, with every routing, read and success signal attributed to its source. A PPT effect rules out this exact route. A non-PPT effect passes only a necessary test. It still has to be enacted on the same records, exclude idle and misrouted controls under the same premises, and produce a receiver response without an added trigger. An autonomous response need not recover an arbitrary input. Failure of this stringent test would leave weaker responses open.

**Status.** GPT-authored, pending independent review. No derivation of a native interaction, physical arrow, unique participant or provenance-bound P1 handoff. Native bridge status remains NOT_DERIVED.
