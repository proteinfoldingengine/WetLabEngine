# A single selected weak occurrence can expose its opening on two existing systems

## Result

An earlier loss process already owns a possible reference for the new weak occurrence. In its normalized loss branch, keep the old qutrit carrier together with the three-coordinate loss pointer **before** the controlled transport of PR 348. Select the inherited plane $P_0$ of the pointer as in PR 355. Apply one selected weak occurrence to that pointer. On the two systems that now exist, the first loss coordinate and the old carrier's original closure have **positive joint weight exactly when the fixed $P_1$ restriction opens from rank one to rank two**.

At the original diagnostic ray, the joint weight is $17/1320$ for the full closure. With its first $P_0$ filter alone the weight is $3/55$. Both are zero on every quiet ray. These are probabilities conditional on the preceding selections. No independently prepared copy of the event ray enters either read. Restoring the old carrier to its anchor, as in the completed PR 348 transport, eliminates the joint signal. A changed logical input can restore the precise PR 355 pointer prior before transport, with a different preparation probability. The table below keeps track of this change.

Two existing local operators suffice as a joint diagnostic. The tested code still supplies the selected weak event, acts on the pointer in the stipulated loss-coordinate frame and invokes the two readouts. Both read orders have identical joint probabilities. Identifying a native process that receives the two results and starts an interaction requires a further derivation.

[Frozen loss construction, PR 348](https://github.com/proteinfoldingengine/WetLabEngine/blob/723cf0df4e45890e206925fec0a52c5abb59d8b7/ResearchHistory/UQCF-GEM/research/physical-bridge/defect_custody_transport/README.md) · [Frozen preparation, PR 355](https://github.com/proteinfoldingengine/WetLabEngine/blob/1cb526840ef90b0f00dccafd82a09c64ae39c89d/ResearchHistory/UQCF-GEM/research/physical-bridge/rank_access_frontier/audit.py) · [Frozen selected writer, PR 358](https://github.com/proteinfoldingengine/WetLabEngine/blob/4fe6c981cc478a893e42cf1f5b21c020366b3249/ResearchHistory/UQCF-GEM/research/physical-bridge/joint_opening_continuation/paired.py) · [Earlier whole-packet review](https://github.com/proteinfoldingengine/WetLabEngine/pull/363).

## Trace of the source and reader

Write $z=e_0,x=e_1,u=e_2$ for the loss-coordinate frame. The initial selected pointer occupies $S=\mathrm{span}(x,u)$ and the target on that pointer is $P_1=I-|x\rangle\langle x|$. On the **old carrier**, the archived projectors have their own definitions. The original first filter is $P_0=I-|e_0\rangle\langle e_0|$, and $B=P_0P_2P_1P_0$ here denotes the original full closure on that carrier. The code requests its matrix directly from the pinned predictive consumer. Distinguishing the systems matters even when their coordinate names coincide.

In the surviving pointer coordinates $x,u$, the untransported old carrier holds respectively $n_2=(1,1,1)/\sqrt3$ and $n_0=e_0$. The raw joint density is supported on $|x,n_2\rangle,|u,n_0\rangle$, with positive weight $w_x$ on the first. The weak operator at strength $1/2$ is $K_q=(I+Q)/\sqrt2$, $Q=|q\rangle\langle q|$. Let $d_q$ denote its primary density. For any old-carrier Kraus matrix $H$ with $Hn_0=0$, on these two columns the applied coincidence matrix $(|z\rangle\langle z|K_q)\otimes H$ kills the second column and sends the first to $q_z\overline{q_x}|z\rangle\otimes Hn_2/\sqrt2$. Thus its conditional weight is

$$
p_H(q)=\frac{w_x\,|q_zq_x|^2\,\|Hn_2\|^2}{2d_q}.
$$

On $S$, the two columns of $(I-|x\rangle\langle x|)K_q$ in the $(u,z)$ rows have determinant $-q_z\overline{q_x}/2$ in column order $(x,u)$. Thus each of $H=P_0,B$ has a positive joint probability exactly on the rank openings. The $u$ component of $q$ is unrestricted. $\|P_0 n_2\|^2=2/3$ and $\|B n_2\|^2=17/108$ follow from the original projectors. At $q=(x+z)/\sqrt2$, $w_x=9/14$ and $d_q=55/56$. At the quiet ray $(u+z)/\sqrt2$, pairing independent draws from the same two marginals gives a false coincidence of about 1.62% for $P_0$ and 0.38% for $B$. The true paired probabilities there are zero.

The native readout on the old carrier alone changes. At the focus the selected weak event changes its mixture of $n_2,n_0$ from $(9/14,5/14)$ to $(9/11,2/11)$. The trace distance is $9\sqrt6/154$. The original $P_0$ reading changes from $3/7$ to $6/11$. The old closure weight changes from $17/168$ to $17/132$. The pointer's first coordinate had zero mass before the event, so the **joint** closure alternative was unavailable before it. The reverse-order calculation applies the old-carrier operation first, and commutation with the pointer operator gives the same joint weight. This is a concrete control for the question of a trigger. Separate laboratories could form the statistic after both reads.

## Preparation controls

Quantities in this table condition on the normalized defect of PR 348. Preparation probability means the success of the subsequent pointer plane selection. The logical input in the first two rows is $I_2/2$.

| Source | Preparation probability | Trace distance to archived pointer prior | Focus weight for joint full closure |
|---|---:|---:|---:|
| Original after controlled transport | $7/11$ | 0 | 0 |
| Original before transport | $7/11$ | 0.104579 | $17/1320$ |
| Adjusted logical input before transport | $7/(15-4\sqrt3)$ | 0 | $17/1320$ |

For derivation let $R=T(T^\dagger T)^{-1/2}$ as in PR 348, and let $A$ be its last two rows. They are independent. In the settled case the old carrier is fixed at $n_0$ and the pointer prior on the surviving plane is $\rho_*=\bigl(\begin{smallmatrix}9&-\sqrt{12}\\-\sqrt{12}&5\end{smallmatrix}\bigr)/14$. Before transport the surviving-ray overlap $h=\langle n_0|n_2\rangle=1/\sqrt3$ multiplies the pointer off-diagonal. At the same logical input the trace distance is $\sqrt{12}(1-h)/14$.

To match $\rho_*$ exactly, let $W$ equal $\rho_*$ with both off-diagonals divided by $h$. The input must be proportional to $A^{-1}WA^{-\dagger}$. Its normalized eigenvalues are approximately 0.14875 and 0.85125. Since $(AA^\dagger)^{-1}=\bigl(\begin{smallmatrix}5&\sqrt{12}\\\sqrt{12}&9\end{smallmatrix}\bigr)/3$, normalization fixes the probability to $7/(15-4/h)$. This establishes the mismatch for the specified raw writer even allowing a freely chosen normalized logical input. These probabilities omit the earlier probability of entering the defect sector. The original PR 355 numerical run initialized the pointer from the mixed density alone. It did not carry this old carrier into the weak call.

## What a remote prior record can reveal

For any prior extension $\omega_{CR}$ supported on $S\otimes R$, a selective writer on $C$ updates the unnormalized state on the untouched register $R$ to $\tau(q)=\operatorname{Tr}_C[(E_q\otimes I)\omega]$, where $E_q=(I+3Q)/2$. Consequently

$$
\tfrac12\omega_R\ \le\ \tau(q)\ \le\ 2\omega_R .
$$

The bounds follow by testing against every positive operator on $R$. Thus all conditional states on $R$ have exactly their prior support. A fixed local effect with zero prior weight keeps zero weight. The restricted rank of every fixed local transformation there is invariant. These statements apply to any nonsharp local event with a strictly positive bounded effect in finite dimension. The subsequent conditional state on $R$ is a postselected observable. Averaging over the outcomes preserves its original marginal.

There is also a sharper quiet control for this qutrit. Let $t=\|P_S q\|^2$, $v=P_S q/\sqrt t$ when $t>0$. Restricted to $S$, $E_q=tE_v+(1-t)E_z$. Hence $\tau(q)=t\tau(v)+(1-t)\tau(z)$. Normalization gives a convex mixture with the corresponding density-adjusted weights. Both $v$ and $z$ are quiet. At the focus these normalized weights are $41/55$ for $x$ and $14/55$ for $z$. No event on an untouched prior register can be exclusive to openings if it is quiet on every quiet ray. In the freely supplied purification control the reference trace distance between focus and prior is 0.150139. The two-system coincidence escapes the premise because its pointer factor participates in the weak event.

## Can the original selected operation also provide a separate reference while preserving the entire pair?

Consider exactly one use of the PR 358 Lüders operation on its nine-dimensional pointer, $X\mapsto9P_{\phi(q)}X P_{\phi(q)}$ per unit Haar measure, with arbitrary fixed completely positive processing, resources and success branches around it. The selected $q$ enters only through this slot. The original archived prior is fixed. Denote the desired unnormalized pair by $J_q=P_{\phi(q)}\otimes K_q\rho_*K_q^\dagger$. If the retained output on a reported success equals $f(q)J_q$ for every $q$, then **$f$ is constant**. In particular a separately delivered reference in product with the exact pair can only have a constant normalized state. To see this, apply any fixed effect to that reference and use the claim again. This also covers mixed references and variable heralded success. Correlations with the pair when only its unconditional marginal is specified are a distinct resource, as the earlier prior-register example demonstrates.

**Proof.** In vectorized matrix coordinates $\phi(q)=(6Q-I)/(3\sqrt3)$. On the circle $q=(a+e^{it}b)/\sqrt2$ for orthonormal $a,b$, its vector has Fourier modes through one. Its projector has modes through two. Any matrix entry of the output of one Lüders slot therefore has modes through four, including arbitrary fixed processing with discarded systems and success filters. For the original joint target, set $M=|b\rangle\langle a|$. At mode $+2$ the token projector has coefficient $|M\rangle\!\rangle\langle\!\langle M^\dagger|/3$. The carrier density has coefficient $\langle a|\rho_*|b\rangle M/8$. The fourth coefficient of the pair is their product. It is nonzero for generic frames.

With $w$ orthogonal to $a,b$, the matrix element on $|\mathrm{vec}(I)/\sqrt3\rangle\otimes w$ of the original pair equals $\langle w|\rho_*|w\rangle/18$, independent of $t$ and positive generically. The same entry of the reported output proves that $f$ is a real trigonometric polynomial on that circle. If $f$ had any positive mode, its highest one times the fourth coefficient of $J$ would exceed the bandwidth. Reality then makes $f$ constant on the circle. The exceptional frames have empty interior because the two analytic nonvanishing conditions hold together, for example at $a=(x+z)/\sqrt2,\ b=u,\ w=(x-z)/\sqrt2$. Continuity of $f=\operatorname{Tr}(\mathrm{output})/\operatorname{Tr}J$, with positive denominator, extends equality between opposite points to all frames. Every orthogonal pair occurs as opposite points, and any two qutrit rays share an orthogonal ray. This proves global constancy. An extra copy of $Q$ supplied separately gives fifth coefficient of magnitude $\sqrt6/672$ on the example circle. All of its rays are genuine openings. A conjugate-ray copy gives the same magnitude with swapped conjugate indices.

## Disturbing the pointer to obtain a reference

For a separate comparison, supply a new qutrit in $I/3$ and partially swap it with the conjugate factor of the vectorized token. Put $s=\sin^2\theta$. Expanding the swap unitary gives emitted state $(1-8s/9)I/3+(8s/9)\overline Q$. The retained token becomes $(1-s)P_\phi+s\,\tau_A\otimes I/3$, where $\tau_A=(8/9)Q+I/27$. Thus the reference distinguishes orthogonal rays at trace distance $8s/9$. The trace distance of the retained pair from the original is $s(55+15\sqrt{17})/162$. For this last identity the token Schmidt weights are $(25,1,1)/27$. The unique positive eigenvalue of $P_\phi-\tau_A\otimes I/3$ solves $\sum_i p_i/(t+p_i/3)=1$. In the quiet $q=z$ control the original PR 358 guard now clicks with probability $125s/2268$. The original guard line is the antisymmetric $u,z$ pair with the middle pointer factor fixed at $\bar x$. The replacement component contributes $(1/3)(1/2)(25/27)(5/14)$ on this input. This is a disturbance curve for the specified unitary, without a claim of optimality.

## Evidence and limits

[SCOPE.md](SCOPE.md) preserves the sequence of predictions. The source audit led to the raw-loss test after the first replay. The joint test was proposed after the raw-carrier replay. The remote support bounds and their numerical checks were added after observing the receiver shift. Run from this directory in the repository with assertions enabled and NumPy installed.

    OPENBLAS_NUM_THREADS=1 python reference.py
    OPENBLAS_NUM_THREADS=1 python upstream.py
    OPENBLAS_NUM_THREADS=1 python joint.py

[reference.py](reference.py) · [511 checks](result.json) · [upstream.py](upstream.py) · [36 upstream comparisons and output](upstream-result.json) · [joint.py](joint.py) · [162 joint configurations and both orders](joint-result.json). The tests use the unchanged pinned PR 358 script and helpers and the original PR 348 consumer. The controlled-transport output uses the proved block identity of PR 348. The tests assemble the untransported labels from the original projectors. The comparison uses the projected mixed state, all matrix entries of the prior-reference updates, the stock stacked writer and the full old closure matrix. The largest discrepancy including the inherited replay was $7.11\times10^{-15}$. Each program's JSON reproduced byte for byte locally.

**Scientific status.** The exact coincidence provides a source-derived relational reference in the specified precursor. It uses the same selected occurrence and two already populated systems. The role assignment of loss coordinates, preparation and selection, access to the joint statistic and enactment of the old closure are supplied. Both the idle process and the reverse read order are compatible with the demonstrated conditional law. The open target is an unchanged caller which consumes this particular two-system alternative and performs a subsequent operation on the same records. This author derivation awaits independent review. Native bridge status is NOT_DERIVED.
