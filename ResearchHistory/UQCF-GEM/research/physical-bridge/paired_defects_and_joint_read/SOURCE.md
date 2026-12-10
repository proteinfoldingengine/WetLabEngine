# What the archived qutrit writer can produce and what a receiver can read

## Scope and evidence

This note records static code inspection and paper deductions for [contract 2e2bfd2](https://github.com/proteinfoldingengine/WetLabEngine/commit/2e2bfd2d1498325b8b0ec17c43a41fe25d26f2ef). The published run artifacts state which deductions were tested. The main scientific source is [33710b92f7d89e6bdc73c31d49f0fe50c6010c38](https://github.com/proteinfoldingengine/WetLabEngine/tree/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization). The bounded inventory consists of the 27 production modules in [PR #267's source index](https://github.com/proteinfoldingengine/WetLabEngine/blob/f3e3ab5e066817679f6bccbd81e530ae65f4dc82/ResearchHistory/UQCF-GEM/research/physical-bridge/native_capacity_access_audit/source_cache_index.json), its record-dilation diagnostics, the additional named verifier files below, and one separate historical controller. The inspection covers direct names and the specific call paths below. It cannot rule out an indirect or separate implementation elsewhere.

[Thread entry 7573450287](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7573450287) already shows that the third loss direction reads a coherent two-coordinate state after a supplied repair. [PR #267 comment 7572912319](https://github.com/proteinfoldingengine/WetLabEngine/pull/267#issuecomment-7572912319) identifies a separate historical controller. Both are prior evidence. Here the question concerns the joint output of the original record isometry itself.

## Existing interfaces

| Pinned file or caller | What the code does | What would need to be connected |
| --- | --- | --- |
| [record_dilation.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/record_dilation.py#L7-L58) | `coordinate_plane_instrument` builds three Kraus matrices. `isometry_from_kraus` stacks them in pointer-first order. `pointer_state` and `instrument_channel` return separate marginals. | Constructing a joint state from the returned isometry and making both factors accessible is an explicit operational choice. Neither marginal suffices to reconstruct the joint state in general. |
| [verify_record_dilation.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/verify_record_dilation.py#L20-L31) and [its tests](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/test_record_dilation.py#L31-L57) | The verifier passes the reduced pointer of the unbiased input to a Fourier read, then compares it with the dephased pointer. The first Fourier outcome has probabilities 2/3 and 1/3 respectively. | This read is established in the archive. The separate channel calculation uses an off-diagonal test matrix. No joint postmeasurement state reaches a carrier controller here. |
| [relative_commutant.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/relative_commutant.py#L15-L23) and [verify_relative_commutant.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/verify_relative_commutant.py#L30-L44) | The third event's complement is the first Fourier projector. The verifier conditions one factor of an independently declared maximally entangled state on a coordinate-plane outcome and traces it out. | That archived example demonstrates conditional steering for its own state. The example supplies its initial state and operation. Its input differs from the joint exclusion output. |
| [primitive_systemhood.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/primitive_systemhood.py#L36-L49) and [verify_primitive_systemhood.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/verify_primitive_systemhood.py#L65-L73) | `sequential_unnormalized` carries the same state through consecutive Lüders projections. The verifier sets the list to `[p1,p2,p0]` before invocation. | The existing executor takes the operator sequence as an argument. The caller chooses factors, order and invocation. |
| [atomic_actualization.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/atomic_actualization.py#L27-L54) and [record_tradeoff.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/record_tradeoff.py#L18-L24) | `minimal_face_path(P,1)` yields the sharp pair \((P,I-P)\), `apply_branch` applies one supplied amplitude, and `pinch` sums both projected branches. | A choice of projector, tensor embedding, strength and application must still reach those helpers. |
| [predictive_consumer.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/predictive_consumer.py#L22-L75) | The third component of `event_readings` computes the expectation of the rank-two complement of the uniform ray on a qutrit. Its own result packet starts from a supplied active block. | It can evaluate a conditioned carrier passed in by an experimenter. Its consumer interface contains no rule that reads the original pointer and dispatches that carrier. |
| [closure_descent.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/closure_descent.py#L70-L98) | The spectral helper groups equal eigenvalues of a normal matrix into projectors. `spectral_pinching` uses the whole family. | A caller must supply the normal matrix. A mathematical projector determined by the writer's Gram matrix need not be available from a single physical realization of an unknown state. |
| [writer_gauge.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/writer_gauge.py#L21-L47) and [verify_writer_gauge.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/verify_writer_gauge.py#L20-L44) | The archive already compares equal coordinate branch maps under three independent phase representatives against a fixed Fourier readout. | Any claim based on a coherent pointer port must specify the relative writer and reader calibration. |

The additional verifier blobs beyond the pinned PR #267 index are `82812ef95f3061a63a995d93865885b25ab881db` for the relative commutant, `37d26dabdacac6b81140d8ddd480e790dcba34a1` for primitive systemhood, and `b4f751629916f985e575fc859fdec6d00b7f74fc` for writer gauge, together with the [predictive-consumer verifier](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/verify_predictive_consumer.py), blob `4b936fc31e795d1dc5f2146ec71a85eda9db212d`, which simply calls the module's result packet.

## A concrete input from an archived unconditional channel

The [predictive consumer's absorbing channel and original caller](https://github.com/proteinfoldingengine/WetLabEngine/blob/33710b92f7d89e6bdc73c31d49f0fe50c6010c38/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_covariant_actualization/predictive_consumer.py#L112-L202) provide more than a test with a freely supplied coherent state. The source constructs the active contraction

\[
M=\begin{pmatrix}1/2&-1/3\\0&2/3\end{pmatrix}.
\]

The result packet lifts a block with rows \((0.19,-0.07)\) and \((-0.07,0.31)\), reads the lifted state, builds the absorbing channel, computes its complete output, and compares that output to the expected lift. There is no call from that routine to the record isometry. In the present audit the input choice \(I/3\) comes from the separate record-dilation baseline. The composition of the two interfaces is supplied for this test.

Using that baseline and summing every Kraus contribution gives the normalized state

\[
H=\left(1-\operatorname{Tr}(MM^\dagger)/3\right)\oplus MM^\dagger/3
=\frac{1}{108}\begin{pmatrix}79&0&0\\0&13&-8\\0&-8&16\end{pmatrix}.
\]

Only the survival amplitude contributes to the active block. All lost active weight goes to the anchor. In particular the \(-2/27\) coherence comes from the inherited contraction acting on the initially isotropic active block. This construction uses every outcome. The separate loss input \(A\) and pass input \((I-A)/2\) require conditioning the sharp instrument on their respective outcomes of probabilities \(1/3\) and \(2/3\). Pooling the two unnormalized outputs restores \(I/3\).

The prescribed later carrier effect is

\[
B_c^\dagger B_c=0\oplus M^\dagger M
=0\oplus\begin{pmatrix}1/4&-1/6\\-1/6&5/9\end{pmatrix},
\qquad B_c=P_0P_2P_1P_0 .
\]

The archived `event_readings` and `next_success_weight_from_readings` formulas apply together to this normalized real active-block family. A general qutrit with anchor-to-active coherence requires the direct effect. The ordered product is a selected branch, and its application to the carrier is an explicit diagnostic choice.

## A separate archived feedback example

The [v15.15 coherent-record implementation](https://github.com/proteinfoldingengine/WetLabEngine/blob/3b753e2501e210fe8c71f1e03821035693ce299f/ResearchHistory/UQCF-GEM/demos/v15.17-retained-motion/baseline/baseline/coherent_records.py#L48-L89), blob `fdf5367b11729fc1e2bfccd8d8daa2a0c7209049` at `3b753e2501e210fe8c71f1e03821035693ce299f`, contains real conditional feedforward on a joint memory and system. It constructs a memory-controlled system operator using the declared `READS` dependencies. The event gate applies the controller and writes a designated event bit by XOR. The encoding composes these operations on the same joint space. Its [initialization](https://github.com/proteinfoldingengine/WetLabEngine/blob/3b753e2501e210fe8c71f1e03821035693ce299f/ResearchHistory/UQCF-GEM/demos/v15.17-retained-motion/baseline/baseline/coherent_records.py#L107-L115) occupies only the zero-memory sector. The admissible schedule is an argument. Its echo in lines 150–154 inverts the whole encoding. This establishes a positive interface control in a four-qubit system with explicit memory, wiring and order. This source supplies no identification of that memory with the qutrit exclusion record.

## What a local pointer read can do

The following results are mathematical deductions for the stated calibration. Let \(u=(1,1,1)^T/\sqrt3\), \(A=|u\rangle\langle u|\), \(P=I-A\) and \(\Delta\) be coordinate dephasing. The writer gives \(V|j\rangle=|v_j\rangle_R|j\rangle_C\), where \(v_j\) has equal amplitudes on the two coordinates other than \(j\). For each basis input this is a product state. A pointer-only probability difference on that input cannot establish a change in the carrier.

For any input matrix \(X\), the pair's carrier marginal and selected carrier blocks obey

\[
\Lambda(X)=\frac{X+\Delta X}{2},\qquad
T_A(X)=\frac23 X,\qquad
T_P(X)=\frac12\Delta X-\frac16 X .
\]

The first formula follows from the overlaps of the \(v_j\). The second follows from \((\langle u|\otimes I)V=\sqrt{2/3}\,I\). The third follows by subtraction. On any density input the two weights are constant at \(2/3\) and \(1/3\). In particular, the \(A\) branch retains the entire initial carrier state once normalized. The branch probability contains no dependence on the original coordinate or density matrix.

For \(H\), these identities predict conditional later weights of \(533/3888\) and \(389/3888\) under the ordered carrier effect, separated by \(1/27\). The weighted mean is \(485/3888\), the same weight obtained from \(\Lambda(H)\) with no pointer read. The dephased input yields \(437/3888\) for each branch and their mean. The unconditional difference \(1/81\) between those two means is attributable to the input coherence retained by the carrier channel. It requires no pointer measurement.

The unconditioned output on C cannot change through a local, trace-preserving operation on R. Indeed, for any carrier observable \(B\) and any such operation \(\mathcal N\), the dual map gives

\[
\operatorname{Tr}[(I\otimes B)(\mathcal N\otimes\mathrm{id})(\sigma)]
=\operatorname{Tr}[(\mathcal N^*(I)\otimes B)\sigma]
=\operatorname{Tr}[(I\otimes B)\sigma].
\]

This includes local measurements with ignored outcomes. Selecting a branch requires an outcome, a later joint operation, or an explicitly conditioned observer. Even a perfect association between the two outcomes does not show that the pointer causes an unconditional response on the carrier. The order of projections on the separate factors can be reversed without changing their joint probabilities.

### Paper-only diagnostic of apparent activity

For input \(|j\rangle\), pinching R in the two sectors \(A,P\) gives subsequent coordinate match probability

\[
|\langle j|A|v_j\rangle|^2 + |\langle j|P|v_j\rangle|^2 = 2/9+2/9=4/9 .
\]

For arbitrary inputs the diagonal match observable on C removes all \(j\ne k\) cross terms, giving the same probability. The pointer operation alone can therefore create matches while leaving the carrier marginal unchanged. This calculation describes a subsequent measurement of the pinched joint state. It differs from the match probability of the freshly prepared state.

## Which relation can be certified in the writer output

With the additional coherent input \(X=A\), the output is \(V|u\rangle=\sum_{i\ne j}|i,j\rangle/\sqrt6\). It has zero coordinate match probability \(e\). Its joint probability \(c\) for the two uniform-ray probes is \(2/3\). These are alternative measurement settings on identically prepared copies. Resolving individual coordinate labels first would dephase the state. The coarser two-outcome test \(E,I-E\) alone leaves this already excluded state unchanged.

For any separable qutrit-pair state with \(e=0\), each pure product component \(x\otimes y\) with positive weight has \(\sum_j |x_j y_j|^2=0\). Its coordinate supports of sizes \(k,l\) are disjoint, so \(k+l\le3\). Cauchy–Schwarz bounds its coincidence probability by \(kl/9\le2/9\). Convexity gives the same bound for mixtures. Dephasing one factor of the prepared coherent pair attains \(2/9\). The larger coherent coincidence certifies entanglement under trusted qutrit factors and probe effects. It does not establish a Bell violation or disprove every classical account of a single measurement table.

The same product-support argument gives a stronger constraint at a saturated pointer read. With \(e=0\), the pointer probability for \(A\) is at most \(2/3\) in every product term. If the average reaches that value, each term must use exactly two pointer coordinates with aligned, equal amplitudes. Its carrier must occupy the remaining basis ray. Each term therefore has \(c=2/9\). The writer always attains the pointer saturation. For \(H\), the actual coincidence is \(2\operatorname{Tr}(AH)/3=46/243\), below \(2/9=54/243\). It is incompatible with a separable state under these ideal assumptions even though it meets the simpler upper bound.

An additional check uses the joint state description. Each distinct pair \(i,j\) gives a principal two-by-two submatrix of the partial transpose of \(VXV^\dagger\) on \(|i,i\rangle,|j,j\rangle\). Its diagonal vanishes by exclusion. Its off-diagonal elements are \(X_{ij}/2\) and its conjugate, up to ordering. The determinant is \(-|X_{ij}|^2/4\). For \(H\), the active-pair determinant is \(-1/729\). A separable mixture remains positive under a partial transpose because transposition preserves positivity on each product factor. The negative minor therefore certifies entanglement directly from the modeled joint density matrix.

For nonzero \(e\), a weaker continuous paper-only bound is \(c\le(1+\sqrt{3e})^2/4\) for separable states. For normalized vectors, put \(s=\sum_j|x_j y_j|\). Then

\[
|\textstyle\sum_j x_j|\,|\textstyle\sum_j y_j|/3
\le (\|x\|_1+\|y\|_1)^2/12
\le (1+s)/2,\qquad s\le \sqrt{3e}.
\]

The right side of the squared probability bound is concave in \(e\), so averaging over pure components preserves the bound. This paper inequality avoids using a floating value near zero as an exact zero.

For the input \(A\), the product of the two output marginals retains both single-system density matrices, but has \(e=1/3\) and \(c=4/9\). It diagnoses the loss of joint correlations. It cannot serve as an \(e=0\) reference. Conversely the pointer-dephased joint state keeps \(e=0\) while changing the pointer marginal. The binary shadow \((2/3) A\otimes A+(1/3)(P/2)\otimes(P/2)\) reproduces the full binary table and both marginals for that input but gives \(e=1/3\). The controls answer different questions.

A classical shared-variable account can reproduce both matched-setting tables if it need only supply outcomes for the settings actually measured. Draw a coordinate pair from the coordinate joint distribution and independently draw a binary pair from the binary joint distribution. Store the four outputs in one hidden variable. Each side returns its own entry for the selected setting. This reproduces both tables exactly. Mixed-setting correlations were not imposed. This construction allows response rules beyond a trusted local qutrit density matrix with the fixed coordinate and uniform-ray effects.

## Paper-only spectral calibration and the missing operational step

Use the writer's Gram matrix \(G=\operatorname{Tr}_C(VV^\dagger/3)=I/6+A/2\). Each diagonal entry is \(1/3\), while each off-diagonal entry is \(1/6\) from the one shared coordinate. Its eigenvalues are \(2/3,1/6,1/6\). The spectral projector for the simple eigenvalue is uniquely \(A=2G-I/3\). This calibration uses the unbiased writer reference, and the actual pointer marginal for \(H\) generally differs from \(G\).

A branch rephasing \(V\mapsto(D\otimes I)V\) carries that axis to \(DAD^\dagger\). At the archived root phases \(D=\mathrm{diag}(1,\omega,\omega^2)\), the coincidence on the input \(A\) drops to zero for a fixed reader, since \(1+\omega+\omega^2=0\). Co-rotating the pointer reader restores \(2/3\). The coordinate branch maps are unchanged. Thus the writer supplies a mathematical route to an aligned axis if the coherent writer is available. Its dephased unbiased pointer alone is \(I/3\), which has no unique rank-one spectral projector. The phase examples are part of the frozen comparison. The spectral derivation is supplementary.

The reviewed callers do not establish that the receiver has the coherent Gram matrix, can apply that axis to the joint object, or uses the outcome to drive a further operation on C. Establishing feedback requires a concrete path on which the outcome changes an allowed later operation without outside branch selection. A change in a conditional probability alone cannot meet that criterion.

## Paper-only follow-up on the minimum information needed for a specific prediction

The following deduction arose during source review after preregistration. It adds no numerical cases and is separate from the frozen execution. Its domain is the fixed, calibrated writer family \(Z=V\rho V^\dagger\). It does not extend to arbitrary joint states with the same marginal.

First distinguish exact knowledge of a density matrix from a single physical copy. The linear marginal map \(\Lambda(\rho)=\sigma\) has inverse \(L(\sigma)=2\sigma-\Delta\sigma\). With the model known, an exact description of \(\sigma\) therefore determines \(\rho\) and the entire modeled \(Z\). But the map \(L\) applied to \(A\) gives \(2A-I/3\), with two eigenvalues \(-1/3\). A state-independent quantum operation on the carrier alone cannot return the full selected carrier block \((2/3)\rho\) for every input. By linearity its action on the writer image would uniquely specify the nonpositive map \((2/3)L\) on the full matrix space. This follows because the density inputs span the Hermitian space and \(\Lambda\) is invertible.

The answer changes when the required outputs are only the two classical bits from the pointer read and a subsequent success test. Let \(X=B_c^\dagger B_c\). On the carrier space define

\[
F=\tfrac23(2X-\Delta X),\qquad G=X-F.
\]

Both vanish on the anchor. In the active block,

\[
F=\begin{pmatrix}1/6&-2/9\\-2/9&10/27\end{pmatrix},\qquad
G=\begin{pmatrix}1/12&1/18\\1/18&5/27\end{pmatrix}.
\]

Each active determinant is \(1/81\). Both diagonals are positive. Their traces \(29/54\) and \(29/108\) lie below \(2/3\) and \(1/3\), respectively. This proves that all four effects

\[
F,\quad (2/3)I-F,\quad G,\quad (1/3)I-G
\]

are positive and sum to the identity. This is a valid fixed four-outcome measurement on C. Since \(L\) is self-adjoint for the trace pairing,

\[
\operatorname{Tr}(F\sigma)=\tfrac23\operatorname{Tr}(X\rho),\qquad
\operatorname{Tr}(G\sigma)=\operatorname{Tr}(X\sigma)-\tfrac23\operatorname{Tr}(X\rho).
\]

The first equation gives the joint probability for pointer loss and downstream success. The second gives pointer pass and downstream success. The other two effects supply the corresponding failures. Thus a single specially chosen measurement on the unconditioned carrier can reproduce the **entire pointer and downstream success table** on this writer family for every density input. The simulated pointer label is a synthetic outcome of this measurement. No claim follows that it reads the actual historical pointer, recovers the conditional quantum states, or is available in the inherited code.

By contrast, a fixed carrier-only measurement reproducing the two symmetric probes' joint loss probability for **all** input density matrices would need the unique effect \((2/3)(2A-I/3)\), again by invertibility and linearity. That effect has two eigenvalues \(-2/9\). It is inadmissible. This proves a task-specific distinction between reproducing the prescribed success table and reproducing the full range of joint probe statistics with one copy of C. It does not rule out a single fixed-state classical simulation or a procedure given an external description of the input.
