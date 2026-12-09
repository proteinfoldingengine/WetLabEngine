# Retained information can be used once by the existing writer

## Completed result

One common archived operation converts a distinction hidden by the current restricted readout into different next responses under that same readout. The active receiver starts identically in both cases. The operation, sector projector and invocation count are held fixed. No history reconstruction, new reader, new register or fresh sector is introduced in this test.

The two next record-sector weights are approximately 0.8738845000 and 0.8057612142, a difference of 0.06812328583. A control removing cross-sector coherence but retaining internal record structure still gives an exact difference of 1/20. Actual erasure of that structure removes the contrast.

This is a constructive conditional result inside the existing candidate model. The full carrier, cross-sector coupling, sector convention and invocation remain premises. It does not derive spontaneous occurrence or destination selection. Native bridge: NOT_DERIVED; physical result not claimed; scientific_breakthrough=false.

## 1. Why this is the next parsimony test

The user requires only enough retained information to influence another interaction. Permanent preservation of every earlier record is a stronger demand. Prior source reports already prove that reusing the handoff mixes an old record and that preserving every record needs additional capacity. We now test whether that same mixing can use the retained structure for one subsequent response.

Here, "use" or "consumption" means a retained distinction affects the interaction's result. It does not mean the full state loses information: the tested operation is unitary. The old sector record may change while information remains in the complete system.

The prior [PR263](https://github.com/proteinfoldingengine/WetLabEngine/pull/263) proved that some matched histories have identical COMPLETE outputs, which no common later operation can distinguish. The present inputs have equal RESTRICTED outputs but unequal complete states. Their different later behavior is therefore consistent with PR263. We do not recover information after it has actually been erased.

The input pair was introduced in [PR111 follow-up 7568016783](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7568016783). The new test uses one common subsequent writer and the same readout; it does not select different writers according to the preparation.

## 2. Source and fixed operation

Source parent: 33710b92f7d89e6bdc73c31d49f0fe50c6010c38. Exact source identities appear in results.json.

- [defect_handoff.py](../genesis_covariant_actualization/defect_handoff.py): `handoff_isometry`, `record_projector`, and `apply_channel`.
- [event_commutant_handoff.py](../genesis_covariant_actualization/event_commutant_handoff.py): `local_writer_fixed_order`.

The inherited closure is

\[
M_0=\begin{pmatrix}1/2&-1/3\\0&2/3\end{pmatrix},\qquad
V_0=\frac1{\sqrt{53}}\begin{pmatrix}7&-2\\2&7\end{pmatrix}.
\]

In one fixed [record,active] ordering, the original function constructs

\[
L=\begin{pmatrix}
\sqrt{I-M_0M_0^\dagger}&M_0\\
-V_0M_0^\dagger&V_0\sqrt{I-M_0^\dagger M_0}
\end{pmatrix}.
\]

The test applies exactly this L to BOTH states using the source's `apply_channel((L,),state)`. The common readout is the already stipulated scalar record weight and full active block. We compute its predicted expectations from the density matrix; no single-copy tomography or actual measurement outcome is claimed.

The source's differently ordered `handoff_unitary` must be followed by the input-sector swap to obtain L. The replay checks this convention explicitly.

## 3. Matched present readouts and different next responses

Starting from the common active input rho=diag(4/5,1/5), construct two original-family handoffs using

\[
M_1=\operatorname{diag}(\sqrt{7/8},\sqrt{2/3}),\qquad
M_2=\operatorname{diag}(\sqrt{1/2},\sqrt{11/12})
\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\]

These are supplied test preparations in the existing strict-contraction family, not claimed recovered primitive event histories. The source gives complete states

\[
H_j=\begin{pmatrix}C_j&F_j\\F_j^\dagger&D\end{pmatrix},
\]

with

\[
C_1=\operatorname{diag}(7/10,2/15),\quad
C_2=\operatorname{diag}(1/10,11/15),\quad
D=\operatorname{diag}(1/10,1/15),
\]

\[
F_1=\operatorname{diag}(\sqrt7/10,\sqrt2/15),\quad
F_2=\operatorname{diag}(1/10,\sqrt{11}/15).
\]

Their current restricted records are exactly equal: Tr(C1)=Tr(C2)=5/6 and the whole active block D is identical. Nevertheless, with the same Q_R=diag(I2,0),

\[
p_j=\operatorname{Tr}(Q_R L H_jL^\dagger)
\]

gives different next weights:

| Quantity | Preparation 1 | Preparation 2 |
|---|---:|---:|
| Current scalar record weight | 5/6 | 5/6 |
| Current active block | diag(1/10,1/15) | diag(1/10,1/15) |
| Next scalar record weight | 0.873884500038 | 0.805761214211 |
| Next active weight | 0.126115499962 | 0.194238785789 |

The difference is exactly

\[
\Delta p=\frac1{20}
+\frac{(23+6\sqrt{11})(\sqrt7-1)}{60\sqrt{43+12\sqrt{11}}}
+\frac{2(16+6\sqrt{11})(\sqrt2-\sqrt{11})}{135\sqrt{43+12\sqrt{11}}}>0.
\]

The independent verifier establishes positivity with rational interval bounds on the radicals, rather than relying on a floating-point sign. Its certified enclosure is

\[
0.068123285826734017118 < \Delta p < 0.068123285826734302124.
\]

The active matrices also differ, with Frobenius gap about 0.10725650. The exact difference of their traces is minus the expression above. The calculation changes the receiving state as well as the scalar weight.

## 4. What the controls establish

The controls distinguish a surviving internal distinction from information that has actually been removed.

| Control | Next record-weight difference | Interpretation |
| --- | ---: | --- |
| Original coherent handoff states and common L | 0.06812328583 | The existing operation makes the hidden distinction affect the next response. |
| Remove only the cross-sector blocks F | Exactly 1/20 | Internal record structure C alone suffices for this witness. |
| Replace each full state by its restricted representative | Exactly zero | The operation cannot recover a distinction actually erased from the complete input. |
| Replace L by the identity | Exactly zero | The currently identical readouts remain identical without the mixing operation. |

In the dephased control the two next record weights are exactly 7/12 and 8/15. The corresponding active-block difference is

\[
\Delta D_{\rm dephased}=
\begin{pmatrix}
187/1060&2/265\\
2/265&-12/53
\end{pmatrix},\qquad
\operatorname{Tr}\Delta D_{\rm dephased}=-1/20.
\]

The complete erasure control applies

\[
E_{\mathcal A}(H)=\frac{\operatorname{Tr}C}{2}I_2\oplus D.
\]

Both full inputs then become identical. The control is a supplied diagnostic intervention, not a proposed native erasure mechanism. Merely having a restricted readout does not establish that this physical erasure occurs.

The executable additionally checks the fixed sector order, verifies the source bytes before importing them, and rejects a deliberately mutated source through the same hash-verifying function. L and the readout are constructed once and applied to both preparations.

## 5. The mathematical lesson: sufficient for which next operation?

The presently accessible algebra is

\[
\mathcal A=\mathbb C I_R\oplus M_A.
\]

Two states agree on this algebra exactly when their scalar record masses and full active blocks agree. For any fixed unitary U, this restricted description determines every next restricted response for every input state if and only if

\[
\boxed{U^\dagger\mathcal A U\subseteq\mathcal A.}
\]

For a single next scalar response Q, the corresponding condition is only

\[
U^\dagger Q U\in\mathcal A.
\]

The complete necessity-and-sufficiency proof, including positive density-matrix counterexamples when the condition fails, is in [PRINCIPLE.md](PRINCIPLE.md). It does not depend on the finite numerical sample.

For the archived writer and record projector, the pulled-back effect is

\[
B=L^\dagger Q_RL=
\begin{pmatrix}
I-M_0M_0^\dagger&\sqrt{I-M_0M_0^\dagger}\,M_0\\
M_0^\dagger\sqrt{I-M_0M_0^\dagger}&M_0^\dagger M_0
\end{pmatrix}.
\]

This is outside the current algebra. Consequently the current scalar-plus-active description cannot predict the next response by itself. The fuller retained state contains a distinction the writer can use.

For this one next probability, one mathematical expectation, Tr(BH), is sufficient. This is not a claim that one physical bit stores the whole useful record, that the expectation is readable from the current restricted state, or that a new expectation register should be added. The existing evolution uses the relevant distinction without first reconstructing its history.

For normalized complete states Tr(C)=1-Tr(D), so the scalar record weight is already determined by the full **subnormalized** active block. It is not an additional independent storage coordinate. Normalizing D and discarding its weight would discard information. We do not claim a globally minimal quantum realization or reduce the inherited four-dimensional carrier in this audit.

The general argument is standard observability and reduced-dynamics reasoning. [RELATED_WORK.md](RELATED_WORK.md) identifies primary literature. The contribution here is its explicit application to this source, using a matched-current-readout pair, a common existing writer, an exact response difference, and controls for actual erasure. It is not a new general law of quantum mechanics.

## 6. Parsimony checkpoints

| Checkpoint | Outcome | What remains |
| --- | --- | --- |
| Necessity | A permanent archive and reconstruction of the original event word are unnecessary for this one next response. | Global minimality of the state space and assumptions is not proved. |
| Emergence | The response follows from the unchanged archived writer and unchanged readout; no additional record sector or reader is introduced. | The full carrier, sectors, coupling, preparations and invocation are inherited or supplied. Their physical origin is not derived. |
| Sufficiency | A distinction retained in the full state suffices to change the receiving block under one common operation. | The current restricted state alone is insufficient. Autonomous invocation and destination selection remain unresolved. |

Thus the necessity checkpoint passes for the narrowed one-use objective. The emergence and sufficiency checkpoints pass conditionally inside the existing model, but do not close the complete Genesis objective.

This also explains why the older permanent-record and finite-capacity obstructions remain correct. A useful record can be altered during its next use; the present objective does not require it to remain in its old form for every later event. No indefinite recurrence, fresh capacity, or exact unitary power dilation of a strict contraction is claimed.

## 7. Verification and review

The [prospective contract](CONTRACT.md) was committed as c8a243f87d70207d93a7201d0cb32a2e5bdcb32e before the numerical campaign. It disclosed the existing input pair and already obtained analytical predictions, including the rational dephased control. The result is not presented as a blind discovery of those predictions.

- **Source-import replay:** [replay.py](replay.py), [results.json](results.json), and [execution.log](execution.log). Python 3.12.16, NumPy 2.3.5. Both source modules are byte-verified against pinned Git blobs before use.
- **Independent exact reconstruction:** [verify_exact.py](verify_exact.py), [exact_results.json](exact_results.json), and [exact_execution.log](exact_execution.log). SymPy 1.14.0; no production imports. The verifier reconstructs positive square roots and states, proves the exact response formulas and controls, and certifies a strictly positive rational interval for the coherent gap.
- **Separate mathematical/source review:** [REVIEW.md](REVIEW.md), with the inspected file identities and model limits. This is a separate agent in the same session, not external peer review.

The frozen numerical campaign contains all 96 cases at seed 20261209. They are valid four-dimensional states with identical current restrictions. All 96 sampled pairs have a next scalar difference greater than 1e-10 in absolute value. This sample outcome does not mean every possible hidden distinction affects this one scalar.

| Numerical control over the frozen domain | Largest recorded error |
| --- | ---: |
| Heisenberg-effect prediction | 1.8041e-16 |
| Joint state/writer/projector conjugation covariance | 5.2736e-16 |
| Next-state difference after complete restriction erasure | 0.0 |

All specified gates passed. Two preliminary exact-verifier runs were interrupted during unnecessarily expensive symbolic simplification. No scientific assertion failed in those attempts. The final equivalent block-identity calculation completed, and both interruptions are recorded in the exact execution log.

This scoped audit does not establish complete inherited-stack CI, external peer review, merge, or post-merge closure. It is a completed local result submitted as a draft research contribution. The file manifest records the exact published artifact bytes.

## 8. The remaining physical junction

The positive experiment requires the full state to remain available and the archived cross-sector writer to be an allowed next operation. If the state is actually erased to its restricted representative, the positive effect vanishes. If the current algebra is a permanent superselection restriction on every allowed physical operation, this writer is outside that restriction and needs independent justification.

We therefore cannot infer the writer's physical availability from the fact that it successfully consumes a hidden record. The inherited model supplies that availability. Neither the experiment nor the operator-algebra theorem tells the system to invoke L or derives which physical sectors are coupled.

The next decisive target is the existing full-state operation's native availability: identify an inherited rule that selects and invokes the coupling from the state, or prove which additional premise is indispensable. Adding another decoder or increasing archive capacity would not address that remaining issue.

## 9. Reproduction

From a checkout containing this directory and the unchanged sibling genesis_covariant_actualization source:

```bash
python -m pip install -r ResearchHistory/UQCF-GEM/research/physical-bridge/record_consumption_sufficiency/requirements.txt
python ResearchHistory/UQCF-GEM/research/physical-bridge/record_consumption_sufficiency/replay.py
python ResearchHistory/UQCF-GEM/research/physical-bridge/record_consumption_sufficiency/verify_exact.py
```

The replay prints the full results by default; --output can save them. It accepts --source-dir for a separate checkout of the two pinned modules. The exact verifier writes exact_results.json beside itself. Both executables reject Python's -O mode, which would disable the assertion gates.

**Final scientific status:** one-use consumption demonstrated in the existing conditional candidate; native initiation and destination **NOT_DERIVED**; no physical Genesis mechanism claimed.
