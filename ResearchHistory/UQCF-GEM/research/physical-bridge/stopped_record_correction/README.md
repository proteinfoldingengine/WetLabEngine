# The stopped receiver supplies the two operands of a quiet-state correction

**Author research, December 13, 2026.** Continue the [two-round false-response experiment](../repeated_quiet_receiver/README.md) on the frozen [PR 365 raw pair and calibrated coupling](../native_closure_entry/README.md). There is one weak occurrence. The same calibrated coupling and receiver then operate repeatedly. This study changes the output completion of the stopped receiver. It asks what receiver-side change is necessary, whether the existing record can perform it, and who invokes it.

**Result.** Exact second-round silence on the three tested quiet preparations forces the receiver to put its entire quiet plane onto its stationary anchor, if it retains the native anchor-outcome probabilities on that plane and the native opening effect. This holds for general local output instruments, extending the earlier conclusion for a specified absorber family. The old receiver determines the quiet plane and anchor from its own Kraus maps. Its existing coherent outcome register can carry the entire displaced quiet qubit. The original direct-rotation constructor implements the unique least-change isometry on the quiet code from two computable subspaces. A separate construction preserves all five original single-call outcome probabilities. These constructions retain the genuine $1/110$ focus response. Enacting the appropriate correction before recontact remains a supplied operation.

## Assumptions and notation

Use the original PR 365 logical preparation and the frozen two-qutrit coupling $U_{\rm cal}$. Let $z,x,u$ be the three coordinate vectors, $d=(x+u)/\sqrt2$, $D=\operatorname{span}(z,x)$, $T=\operatorname{span}(z,d)$, $S=\operatorname{span}(x,u)$ on the pointer, and $k=(z-x)/\sqrt2$. The three normalized quiet preparations use weak rays $x,d,(u+z)/\sqrt2$. On the first round *after coupling and before the receiver call* their combined support is
$$ (S\otimes D)\oplus\operatorname{span}(z\otimes k). $$
This comes from transporting the two active pointer labels' old-carrier plane into $D$, and transporting the anchor on the remaining label to $k$. Numerical checks use the actual correlated source. All click probabilities condition on its earlier preparation.

The prospective change acts on the old carrier and its fresh stopped record each round. It has no access to the loss pointer, previous record, previous fine ray or future test result. The record can be kept coherent while performing the change. The next round recontacts only the two surviving qutrits. Let $\mathcal H$ be the resulting local old-carrier channel with all outcomes summed. In the necessity result we require:

1. The original $K_2$ probability on all inputs. Its effect is $|u\rangle\langle u|/3$.
2. The probabilities of the resolved split $K_0$ versus all other outcomes on $D$. There its two effects are $|z\rangle\langle z|$ and $|x\rangle\langle x|$.
3. Silence on the specified quiet preparations through the second round of the same calibrated contact.

The constancy of the coupling and a running receiver are physical assumptions. The constructions below preserve the full $K_2$ branch, including its carrier output, which is stronger than condition 1.

## Why the original anchor becomes necessary

On the $S$ pointer labels, the input dark space of the next coupled $K_2$ read is $T$. On the $z$ label it is $D$. Thus silence on the second round requires $\mathcal H(D)$ to be supported in $T$ and $\mathcal H(|k\rangle\langle k|)$ to be supported in $D$. Here $\mathcal H(D)$ denotes the image of the plane projector. These conditions follow by summing the three quiet tests with positive weights and using their combined support. They do not presume separability of the post-weak pair.

For any corrected instrument retaining the two $K_0$-split probabilities, each Kraus row on $D$ kills either $x$ or $z$, by positivity of the corresponding rank-one effect there. Summing both classes gives
$$\mathcal H(\rho)=\rho_{zz}\tau_z+\rho_{xx}\tau_x\qquad(\rho\text{ supported on }D),$$
where $\tau_z,\tau_x$ are positive unit-trace outputs. The coherent input $k$ has equal nonzero populations. Its output has the full support of $\tau_z+\tau_x$. Consequently *both* states must lie in $T\cap D=\operatorname{span}(z)$. The restriction of $\mathcal H$ is precisely
$$\mathcal H(\rho)=\operatorname{Tr}(\rho)|z\rangle\langle z|.$$
Conversely, this reset suffices for indefinite silence: after any quiet round the old carrier is at $z$, and the same calibrated coupling sends a carrier at $z$ back into $D$ for every pointer state. This induction applies to the sum over outcomes and hence to all positive-probability quiet histories. An opening input still has its original first-call $K_2$ probability.

**Finite-error version.** In the equal quiet mixture let $a_v$ and $b_v$ be its diagonal weight on old $v=z,x$ within the $S$ and $z$ pointer sectors, respectively, immediately after first coupling. Under conditions 1 and 2 the second probability is exactly
$$ 3p_2=\sum_{v=z,x}\operatorname{Tr}\!\left[\big(a_v P_{(x-u)/\sqrt2}+b_v P_u\big)\tau_v\right]. $$
The smaller eigenvalue on the complement of $z$ is $\nu_v=(a_v+b_v-\sqrt{a_v^2+b_v^2})/2$, with both weights positive. Thus $3p_2\ge\sum_v\nu_v(1-\langle z|\tau_v|z\rangle)$. For the stock raw prior $\nu_z=0.00482035$ and $\nu_x=0.00399657$. Each individual coefficient is attainable by placing just that input's output on the corresponding least-sensitive ray and the other at $z$. The replay realizes both bounds while keeping all original outcome effects and the full $K_2$ branch. Small false rates alone constrain leakage only at the scale of those coefficients.

**Counterexample.** If only the $K_2$ law is protected, define the isometry $J:D\to T$ by $Jk=z,\ J((z+x)/\sqrt2)=d$. On $D$ emit record 0 and $J$ on the carrier, and on $u$ use exactly the original writer output $Vu$, which has no record-0 component. The resulting writer is isometric and preserves $K_2$ on every input. The $S$-label carrier lies in $T$ after correction, so it returns to $D$ after the next coupling. On the $z$ label $k$ goes to $z$ and the next coupling returns it to $k$. The induction gives indefinite quiet while the carrier carries a full coherent qubit on $D$. The probability of label 0 on $x$ has changed from zero to one. Thus the anchor-bit requirement rules out a physically distinguishable alternative.

## Recovering both operands from the unmodified stopped receiver

The native matrices in old-carrier coordinates are
$$
K_0=zz^\dagger,\quad K_1=(z+x)x^\dagger/2,\quad K_2=(z+x+u)u^\dagger/3,\quad
K_3=-z(x^\dagger/2+u^\dagger/3),\quad
K_4=x(x^\dagger/2-u^\dagger/3)+2uu^\dagger/3.
$$
The instrument has a unique proper invariant line and plane. If a common invariant subspace contains a vector with nonzero $u$ component, applying $K_2$ produces $n_2=(z+x+u)/\sqrt3$. From that vector $K_0$ and $K_1$ give $z$ and $n_1=(z+x)/\sqrt2$. These three vectors span the entire qutrit. Inside $D$, any vector with nonzero $x$ component generates both $n_1$ and $z$. The only nontrivial proper invariant spaces are therefore $\operatorname{span}(z)$ and $D$. These depend only on the Kraus span of the original channel. Each unread call multiplies its $u$ population by $5/9$. On $D$ the $x$ population is halved. The only stationary density is the anchor projector $P_z$.

Let the stock stack be $V=\sum_j |j\rangle\otimes K_j$. With $a=(|1\rangle-|3\rangle)/2$ and $b=(|1\rangle+|4\rangle)/2$,
$$ Vz=|0,z\rangle,\qquad Vx=a\otimes z+b\otimes x . $$
Use the projector $P$ onto $V D$ and the projector $Q$ onto $(I\otimes P_z)V D$. These are two-dimensional. Projection onto the anchor has singular values $1,1/\sqrt2$ there, so the principal angles are zero and $\pi/4$. The unchanged $\texttt{direct_rotation}(P,Q)$ accepts these operands. The resulting unitary takes $Vz$ to itself and $Vx$ to $\sqrt2 a\otimes z$. It fixes the entire label-2 sector. The factory supplying the two operands in this replay is a new composition of existing functions. [Pinned rotation source](https://github.com/proteinfoldingengine/WetLabEngine/blob/1cb526840ef90b0f00dccafd82a09c64ae39c89d/ResearchHistory/UQCF-GEM/research/physical-bridge/rank_access_frontier/subspace_holonomy.py)

**Minimum displacement.** For an isometry $W$ on $D$ with old output anchored, minimize $\|(W-V)|_D\|_{\mathrm{HS}}^2$ by maximizing the real trace overlap with the anchor projection of $V|_D$. In its two singular directions the real overlaps are bounded by $1$ and $1/\sqrt2$, with simultaneous equality only at the polar isometry. Both singular values are positive. Thus the unique action on the quiet code is the one returned by the stock direct rotation. Its squared displacement is $2-\sqrt2$. The unitary on the full fifteen-dimensional space has additional freedom outside the code. This is a minimum for the declared Hilbert–Schmidt criterion.

On quiet input $x$ this correction changes the five outcome weights from $(0,1/2,0,1/4,1/4)$ to $(0,1/2,0,1/2,0)$. The $K_0$ bit and full $K_2$ branch survive. Dephasing the record **before** the correction defeats the cancellation. The quiet in-plane second-call probability then becomes approximately $0.005029$.

**Native caller and fixed point.** The archived $\texttt{loop_holonomy}([P,Q])$ returns the identity, since the closing step is the inverse rotation. Any closed loop based at $P$ preserves its range. The stock $\texttt{sequential_projection}$ onto $Q$ succeeds on $Vx$ with probability $1/2$ and on $Vz$ with probability one. Neither caller implements the deterministic one-way transfer. The record-dilation verifier uses a supplied three-coordinate instrument and Fourier basis. The archived global writer receives a caller-supplied target block. No inspected caller derives the new two operands from the completed stopped receiver and enacts the open step. [Record verifier](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/verify_record_dilation.py) · [Target-block writer](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/event_commutant_handoff.py)

If the corrected instrument is used as input to the same construction, its quiet range already equals its projection onto the anchor. The rotation becomes identity. Its $u$ population has the same unread decay since the correcting rotation acts only within old $z,x$. Its unique stationary state is $P_z$, and its only proper invariant plane remains $D$. Any alternative plane with a $u$ component must contain $z,n_2$ by the unchanged $K_0,K_2$. The corrected fourth-index operator on $n_2$ has unequal $x,u$ amplitudes and lies outside that plane. For example its $u$ amplitude stays $2/(3\sqrt3)$, while the original $x$ amplitude $1/(6\sqrt3)$ decreases: the rotation sends the equal superposition of $\sqrt2 a\otimes z,\sqrt2 b\otimes x$ to the first direction, and both original components along those directions on $Vn_2$ are positive. After correction labels 2 and 4 expose the same dark kernel. This fixed point describes recomputing a writer operation. It does not start a receiver call.

## One coherent record mode, or preservation of all resolved effects

Restrict to one unitary controlled on one rank-one projector of the native output record, with identity elsewhere. To anchor every quiet input, the control must span $\hat b=\sqrt2 b$, since the unwanted $x$ amplitude of $Vx$ occurs exactly there. The conditional old-carrier ray is $p=(z+2x)/\sqrt5$. The original canonical transport $R(p,z)$ on that mode does the job. It preserves the original $K_2$ branch. A common change of Kraus phases also changes the record basis for the mode.

This single-mode solution cannot also preserve all five original outcome effects. In the symmetric/antisymmetric basis of labels 1 and 4, write $M_\pm=(K_1\pm K_4)/\sqrt2$. Under the mode-controlled unitary $L$, the new label-1 operator is $(L M_++M_-)/\sqrt2$. Since $K_1u=0$, preserving its zero probability there requires $L(-x+2u)=(-x+2u)$. But the modulus of the normalized overlap of that vector with $p$ is $2/5$ and with $z$ is zero. Such a unitary cannot carry $p$ onto $z$.

Two original label controls suffice, even if their record has already been dephased. Apply the original $R=R(n_1,z)$ on label 1 and $R^2$ on label 4. They send $n_1$ and $x$ respectively to $z$, while leaving the whole label-2 branch untouched. All five effects $K_j^\dagger K_j$ are retained on every input. The post-branch carrier transformation of the survivor changes. The minimum squared quiet-code displacement among coherent writers preserving all those label weights is $3/2-1/\sqrt2$. Indeed, the maximum real overlap on the $z$ column is one. On the $x$ column, label 3 contributes at most $1/4$, label 1 at most $1/(2\sqrt2)$, and label 4 contributes zero because its original output is orthogonal to $z$. These bounds are attained together by the displayed rotations. The one-versus-two count is specific to identity outside the named record controls; it is not a circuit complexity bound for unrestricted operations.

Extending the PR 348 original loss transports to the corresponding stopped labels, with its survivor left alone, gives a quiet in-plane false response of $7/2088$ on call two. The original unmodified receiver gives $7/1044$. Both calculations account for every outcome.

**Where is the information?** On the quiet plane each of the three successful corrected coherent writers acts as a record isometry tensored with the same anchor carrier. No additional environment beyond the existing coherent outcome register is needed for this construction. An unknown logical qubit, including its entanglement with a reference, can be exactly recovered from that register if it is accessible. Dephasing the original labels after the correction makes the two phase partners $(z\pm x)/\sqrt2$ indistinguishable in these implementations. This establishes a change of access with a specified readout. Excluding later coherent recontact remains a physical assumption.

## Evidence

[Scope and prospective supplements](SCOPE.md) · [Main replay](record_correction.py) · [Main results](result.json) · [Necessity and adverse controls](necessity.py) · [Bounds and counterexample](necessity-result.json) · [Archived-caller replay](fixed_point.py) · [Fixed-point output](fixed-point-result.json).

Run the programs from this directory on the evidence branch with NumPy and assertions enabled.

    OPENBLAS_NUM_THREADS=1 python record_correction.py
    OPENBLAS_NUM_THREADS=1 python necessity.py
    OPENBLAS_NUM_THREADS=1 python fixed_point.py

The three new programs completed 534, 265 and 10 checks. They use the original stopped matrices and stock stack, direct rotation and canonical transport. All three outputs repeated byte for byte. The largest new residual was $7.55\times10^{-15}$. The first necessity replay stopped on a list-versus-scalar subtraction in an assertion helper. Converting the list to a NumPy array resolved that check. No numerical outputs from the interrupted run were used.

**Status.** Supplemental author research, independent verdict pending. The assumptions specify an operating receiver, the calibrated incoming coupling, reliable first-round instrument effects and permanent quiet through recontact. They determine the required old-carrier action on the quiet plane. The source supplies a feasible geometry and the constructor, but each successful execution here still invokes the correction. Native bridge status is NOT_DERIVED.
