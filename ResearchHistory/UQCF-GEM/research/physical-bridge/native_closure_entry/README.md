# When the old carrier must respond to an opening

**Continuation of PR 365, December 13, 2026.** Keep the same raw loss pointer and old carrier. A selected weak occurrence acts on the pointer. We ask whether a *single local branch of the old carrier's stopped closure* can become possible without reading the pointer label, obtaining an extra ray copy, passing a classical flag or supplying a ray to the receiver. We also test the unread weak writer, with no selected ray anywhere in that execution.

**Result.** A fixed coupling can deliver that response. More sharply, every unital channel on the two qutrits that passes four specified silence tests gives the **same local response probability on every opening**. The receiver branch is the third outcome $K_2$ of the archived stopped instrument. At the diagnostic opening its first-call probability is $1/110$. It is zero on every quiet ray and in reverse order on the exhibited calibrated coupling. With the coherent weak writer left unread it is $1/336$. Supplying a dissipative channel allows complete silence while retaining the old calibrated transfer. Selecting and running the required coupling and operating the closure remain physical premises.

## Existing source and operations

Use the normalized loss branch in [PR 348](https://github.com/proteinfoldingengine/WetLabEngine/pull/348), the selected coordinate plane of [PR 355](https://github.com/proteinfoldingengine/WetLabEngine/pull/355), the stocked weak isometry and selected operator of [PR 358](https://github.com/proteinfoldingengine/WetLabEngine/pull/358), and the two-system source traced in [the preceding study](../single_occurrence_reference/README.md). The [original stopped-branch algebra](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7673534322) supplies the outcome definitions. The study replays the pinned original functions for the projectors, closure matrix, canonical ray transport, weak operator and writer. The controlled matrices and the loop over complete stopped outcomes are explicit compositions. None of the named source functions calls this composition when handed the earlier joint branch.

Write $z,x,u$ for the three coordinate vectors. The original normalized loss isometry has its three label components along
$$c_z=|z,n_1\rangle,\quad c_x=|x,n_2\rangle,\quad c_u=|u,n_0\rangle,$$
where $n_0=z,\ n_1=(z+x)/\sqrt2,\ n_2=(z+x+u)/\sqrt3$. The original transport acts conditionally on those labels and takes each $n_i$ to $z$. In the main preparation the logical defect input is $I_2/2$. Selecting pointer plane $S=\operatorname{span}(x,u)$ leaves a state of full rank on $\operatorname{span}(c_x,c_u)$ with $w_x=9/14$ on $c_x$. PR 365's adjusted preparation gives the same $w_x$ and a different coherence. The main preparation has pointer-plane probability $7/11$ and a pointer-state distance of 0.104579 from the transported archived prior. Matching that prior before transport takes the adjusted input and changes the preparation probability to $7/(15-4\sqrt3)$. All probabilities below are conditional on this earlier preparation. The full unprojected precursor serves as a separate source calibration.

Use $K_q=(I+|q\rangle\langle q|)/\sqrt2$ on the pointer and its Born density $d_q$. For target $I-|x\rangle\langle x|$ the restricted rank opens from one to two exactly when $q_x q_z\ne0$. Quiet rays lie in $S$ or $x^\perp$. Put $d=(x+u)/\sqrt2$, $T=\operatorname{span}(z,d)$ and $D=\operatorname{span}(z,x)$. On the old carrier, write $P_i=I-|n_i\rangle\langle n_i|$, $Q_i=I-P_i$, and take the complete stopped instrument in its archived order
$$
(K_0,K_1,K_2,K_3,K_4)=(Q_0,Q_1P_0,Q_2P_1P_0,Q_0P_2P_1P_0,P_0P_2P_1P_0).
$$
Its third outcome has $K_2=|n_2\rangle\langle u|/\sqrt3$. Its probability is one third of the old carrier's population on $u$. Other than $K_4$, the other outcomes end in $D$ or, for $K_2$, in $n_2$. $K_4$ scales the surviving amplitude on $u$ by $2/3$. An initial state in $D$ is permanently quiet for $K_2$ under repetitions of the complete instrument.

## Why the probability is forced

Let $\Phi$ be a fixed, completely positive trace-preserving map from the two qutrits to the same two qutrits, with no new ray-dependent operand. Let
$$ F=\Phi^\dagger(I\otimes|u\rangle\langle u|). $$
For every input $\omega$, $\operatorname{Tr}(F\omega)/3$ is the local $K_2$ probability after coupling. Always $0\le F\le I$. If $\Phi$ is unital, meaning $\Phi(I)=I$, then $\operatorname{Tr} F=3$. This includes unitary and random-unitary couplings. The proof needs only this trace identity for the indicated effect.

Require zero probability on four inputs made from the original source. The first three are the selected post-event states for $q=x,(x+u)/\sqrt2,(u+z)/\sqrt2$. The fourth is the full normalized defect precursor *before* pointer plane selection, which the archived transport sends entirely to the receiver anchor. These are extra physical conditions on the prospective coupling. Each is independently testable.

1. Positivity implies that $F$ kills the support of each silent input. The ray $x$ gives $c_x,c_u$. The second quiet ray adds $|u,n_2\rangle, |x,n_0\rangle$ by subtraction. The third adds $|z,n_0\rangle$. These five directions span
$$ \mathcal Q_5=(S\otimes T)\oplus\operatorname{span}(|z,z\rangle). $$
Every quiet post-event input lies there, by applying $K_q$ to $x,u$ for either family of quiet rays.
2. The full loss precursor includes a nonzero $c_z$ component because its first loss row is nonzero and the input has full logical rank. Its other components are already in $\mathcal Q_5$. Removing those and the $|z,z\rangle$ component leaves $|z,x\rangle$. This fills the six-dimensional input space
$$ \mathcal Q_6=(S\otimes T)\oplus(|z\rangle\otimes D). $$
3. A positive contraction that kills $\mathcal Q_6$ acts within a three-dimensional complement. Trace three forces **$F=I-P_{\mathcal Q_6}$**. No assumption of preserved labels or a prescribed block-unitary form enters this argument. The sum of the four normalized test densities in the replay has exactly six positive eigenvalues, smallest 0.00337769.
4. In an arbitrary selected event the only occupied component surviving this projector is $|z,u\rangle$, from the $c_x$ source column. Its squared weight is $w_x|q_xq_z|^2/(6d_q)$. Therefore the probability of the old carrier's next local $K_2$ outcome is
$$ p_2(q)=\frac{w_x|q_xq_z|^2}{18d_q}. $$
It is strictly positive on every opening. At $q=(x+z)/\sqrt2$, $d_q=55/56$, so $p_2=1/110$. A trial can still give any permitted competing outcome.

The same reasoning sets a limit if one asks the entire rank-two old closure $K_4$ to stay quiet. Its local kernel has dimension one. On the two qutrits the preimage of that kernel under a unitary has dimension three. Even $\mathcal Q_5$ cannot fit there. This makes the choice of the existing rank-one loss outcome consequential.

## Which operations pass?

Let $R(a,b)$ be the pinned canonical transport taking a ray $a$ to a nonorthogonal ray $b$ in the given positive-overlap convention. Let $U_{\rm old}$ be the transport of PR 348, with blocks $R(n_1,z), R(n_2,z), I$ in pointer order $z,x,u$. Apply this existing construction *after* the weak call. Its old-carrier population on $u$ is
$$
\frac{w_x|q_xq_z|^2+|q_xq_u|^2}{6d_q}.
$$
To obtain this expression, take the $u$ row of each block. In the $z$ block it sees $n_2$ with amplitude $1/\sqrt3$ and kills $n_0$. In the $x$ block it sees $n_0$ with modulus $1/\sqrt3$ and kills $n_2$. In the $u$ block it sees $n_2$ with amplitude $1/\sqrt3$ and kills $n_0$. The last two populations sum with weights $1-w_x$ and $w_x$. Thus the archived coupling already responds at the opening. The quiet ray $(x+u)/\sqrt2$ gives a false response of $7/522$ for the original logical input.

A calibrated construction applies one further fixed controlled operation
$$ U_{\rm cal}=\big(|z\rangle\langle z|\otimes I+P_S\otimes R(d,x)\big)U_{\rm old}. $$
Both rays for this additional rotation are obtained by projecting the old $n_2,n_1$ into the old active plane and normalizing. The additional blocks fix the anchor $z$. Hence this construction agrees with the full earlier encoded transfer, including phases on every logical superposition. It maps $\mathcal Q_6$ onto the local dark plane times the pointer, in pointer-first order. It realizes the forced receiver effect. The additional controlled application is an authored composition.

| Coupling on original raw pair | First $K_2$ at the opening focus | First $K_2$ at the quiet in-plane control | First $K_2$ with the weak record unread |
|---|---:|---:|---:|
| Original PR 348 transport | $1/110$ | $7/522$ | $23/3024$ |
| Calibrated construction | $1/110$ | 0 | $1/336$ |
| Maximizes response with only post-event quiet required | $1/55$ | 0 | $1/168$ |
| Common rotation sending $d$ to $x$ on all labels | 0 | 0 | 0 |

The third row uses $R(d,u)$ on $z$ and $R(d,x)$ on the other labels. It maps the sole possible active component perpendicular to $\mathcal Q_5$ completely to a bright state. Its first-hit weight, $w_x|q_xq_z|^2/(9d_q)$, saturates the bound from $F\le I-P_{\mathcal Q_5}$. The last two rows fail the full-precursor silence condition. Thus dropping that particular calibration admits both zero response and twice the calibrated probability at the focus.

### Without supplying a selected ray

The unread run calls the stock isometry at strength $1/2$ on the pointer, applies it to the joint source, and takes the partial trace of its new record. This gives $7\omega/8+(I/3\otimes\omega_{\rm old})/8$. The prepared $\omega$ lies in $\mathcal Q_6$. For the replacement term only the $z$ label contributes, with relative weight $1/3$, and $\langle u|\omega_{\rm old}|u\rangle=w_x/3$. Thus the calibrated first-hit probability is $w_x/216=1/336$. The same number follows by integrating $d_q p_2(q)$ using $\mathbb E_{\rm Haar}|q_xq_z|^2=1/12$. This run uses no selected ray, matched flag, projection of the new record or sender's classical message. The weak writer itself is still applied.

For the raw input, reversing the order of the demonstrated calibrated coupling and weak interaction leaves the old carrier in $D$ even on selected outcomes. With the coupling omitted, conditional correlations may reweight the prior old carrier; the prior to the coupling itself already has support outside $D$. The zero baseline in the comparison is **the same calibrated coupling and closure with the weak writer omitted**. Feeding the same two marginals as independent systems gives false clicks, as shown for the alternative post-event optimum in result.json. This is stronger evidence of direction for a specified process than the commuting reads of PR 365. The operation order is a premise of the test.

### Repeated complete receiver operation

For receiver bright population $b$, the distribution of the first $K_2$ at call $j+1$, for $j\ge0$, is $b(4/9)^j/3$. Only $K_4$ can leave further bright population when $K_2$ has not occurred. Summing all competing histories gives eventual probability $3b/5$. At the calibrated focus this is $9/550$, and for the unread writer it is $3/560$. Given a hit, the old carrier is $n_2$, and its next five probabilities in archived order are $(36,18,12,25,17)/108$. These are distributions for an operating receiver. No theorem here starts the first invocation of the receiver or its repetitions.

## How much dissipation defeats the result?

If $\Phi$ passes the four silence tests but $\operatorname{Tr}F=t$ is free, its support still lies in $\mathcal Q_6^\perp$. The smallest eigenvalue there is at least $\max(0,t-2)$, since the other two are at most one. Thus $F\ge\max(0,t-2)(I-P_{\mathcal Q_6})$. For the given input family this lower bound is sharp for all $2\le t\le3$.

After $U_{\rm cal}$, allow transfer of $|z,u\rangle$ to $|z,z\rangle$ with probability $\gamma$, retaining the other components through the usual two-Kraus damping channel. This is trace preserving and fixes the complete original encoded action. The pulled-back effect is $I-P_{\mathcal Q_6}-\gamma|z,u\rangle\langle z,u|$ because the original $z$-label rotation fixes $u$. It has trace $3-\gamma$. The hit probability becomes $(1-\gamma)p_2(q)$. At full damping the very same prepared pair, past transport calibration and all four silence tests coexist with zero response for every opening. A larger closed system with an unused environment can realize this channel. Choosing the physical boundary around two qutrits therefore matters.

## Evidence and scope

[Prospective scope and amendments](SCOPE.md) · [Receiver replay](receiver.py) · [Receiver output](result.json) · [Calibration replay](calibration.py) · [Calibration output](calibration.json).

Run from this directory in the evidence tree with Python 3 and NumPy. The parent PR 365 code imports pinned stock helpers and replays its source controls. The canonical transport is checked at blob c1dd465dcf8e7cb9f4dacc4c3e7a798ae870185f. The first new program completed 6,104 comparisons, using 102 rays for each of three preparations with four candidate couplings and complete stopped outcomes. The calibration supplement completed 886 checks including ten complex label-mixing unitaries, their mixture and four damping strengths. Numerical residuals in the two new programs were below $1.8\times10^{-15}$. Both outputs were repeated byte for byte.

    OPENBLAS_NUM_THREADS=1 python receiver.py
    OPENBLAS_NUM_THREADS=1 python calibration.py

The initial reverse-order assertion incorrectly applied the raw-precursor zero baseline to a control that had already been transported. Reapplying the archived transport there has a nonzero baseline, $w_x/9$. The final script checks that baseline explicitly and confines the reversed-order zero claim to the appropriate preparations. The first scope supplement suggested dropping label conservation might allow idleness. The second, recorded before running the supplement, corrected that prediction after counting the sixth quiet dimension.

**Status.** A receiver-local alternative and its probability follow once the stated operation class, silence contract and running closure are granted. The original coupling fails one silence control. The calibrated construction supplies an additional controlled application. The source trace identified no unchanged caller imposing that contract and launching the process on this pair. This is a bounded interface result and awaits independent review. Native bridge status is NOT_DERIVED.
