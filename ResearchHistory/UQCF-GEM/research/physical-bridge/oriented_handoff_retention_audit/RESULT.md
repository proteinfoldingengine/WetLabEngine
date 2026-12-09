# What the existing common-transport handoff retains

## Finding

For a maximally mixed active input, the archived common-transport handoff carries no process-history information beyond the output operator T=MM†. Two ordered histories with the same T produce exactly the same complete coherent handoff state, including its off-diagonal sector blocks. The equality is exact, and the archived implementation reproduces it.

This closes a specific proposed route to recovering an erased event-relative operand. It does not undermine sufficient predictive retention: two identical retained states should have the same future statistics under the same instrument. Recovering the complete history is not the objective.

The source audit also found no implemented chain in the eight inspected modules that obtains a live event-relative operand, writes it, and uses it to choose or launch the next interaction. The existing writer accepts a process matrix or explicit destination arguments. Native bridge remains **NOT_DERIVED**; physical result not claimed; `scientific_breakthrough=false`.

## 1. Source and prior context

Parent: [PR #225](https://github.com/proteinfoldingengine/WetLabEngine/pull/225), scientific commit `33710b92f7d89e6bdc73c31d49f0fe50c6010c38`, an open draft candidate rather than a verified physical derivation.

The inspected implementation [defect_handoff.py](../genesis_covariant_actualization/defect_handoff.py) defines the common-transport complement, full coherent isometry, accessible restricted state, and qutrit channel. [event_commutant_handoff.py](../genesis_covariant_actualization/event_commutant_handoff.py) supplies explicit record and target blocks. The full function-level evidence is in [source_audit.md](source_audit.md); exact byte identities are in [source_manifest.json](source_manifest.json).

The preceding [weak-history result](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7566720570) established equal retained state/weight with unequal actual last-event invariants. A [follow-up](https://github.com/proteinfoldingengine/WetLabEngine/pull/111#issuecomment-7567244579) showed that three weak events are the shortest such collision at fixed strength from I/d. This audit executes the source and examines the full handoff, rather than assuming an additional record survives there.

## 2. Exact theorem for the existing writer

Let M be an invertible strict contraction on an r-dimensional active space. Write its polar decomposition as M=VA, where A=(M†M)^(1/2). The implemented writer is

\[
N=V\sqrt{I-A^2},\qquad W_M=\begin{pmatrix}M\\N\end{pmatrix}.
\]

Put T=MM†. Functional calculus gives M=sqrt(T)V and N=sqrt(I-T)V. Therefore

\[
W_M=\begin{pmatrix}\sqrt T\\\sqrt{I-T}\end{pmatrix}V,
\]

and for the common input rho*=I/r,

\[
\boxed{W_M\rho_*W_M^\dagger=
\frac1r\begin{pmatrix}
T&\sqrt{T(I-T)}\\
\sqrt{T(I-T)}&I-T
\end{pmatrix}.}
\]

Every block depends only on T. In particular, inaccessible cross-sector coherence does not secretly carry a distinguishing history in this family. Equal T fixes the entire output, the restricted output, and every common fixed future measurement or channel on that output.

More generally, for any right unitary R,

\[
W_{MR}=W_MR.
\]

Since W_M is an isometry, for a common arbitrary input rho,

\[
W_{MR}\rho W_{MR}^\dagger=W_M\rho W_M^\dagger
\quad\Longleftrightarrow\quad R\rho R^\dagger=\rho.
\]

The input restriction is essential. Equal M rho M† by itself does not imply equal full handoffs for arbitrary rho. This is standard polar-decomposition algebra applied to the archived candidate; no general novelty claim is made.

## 3. Exact inherited sharp-loop witness

Use the source qutrit projectors P0,P1,P2, whose loss normals are proportional to (1,0,0), (1,1,0), (1,1,1). The history (P0,P1,P2,P0) has active product

\[
M=\begin{pmatrix}1/2&-1/3\\0&2/3\end{pmatrix},
\qquad V=\frac1{\sqrt{53}}\begin{pmatrix}7&-2\\2&7\end{pmatrix}.
\]

Let U=1 direct-sum V. Reverse and conjugate the history to (P0,UP2U†,UP1U†,P0). All events remain corank-one projectors and the final anchor is unchanged. This uses the general inherited corank-one family; the transformed intermediate projectors are not all in the fixed original three-projector diagnostic tuple.

The alternate active product is

\[
M'=VM^\dagger V^\dagger=
\begin{pmatrix}191/318&-1/53\\-56/159&30/53\end{pmatrix}.
\]

Their process matrices differ, with squared Frobenius gap 116/477; their input effects differ, with squared gap 490/4293. Yet

\[
MM^\dagger=M'M'^\dagger=
\begin{pmatrix}13/36&-2/9\\-2/9&4/9\end{pmatrix},
\qquad \sigma=\frac1{29}\begin{pmatrix}13&-8\\-8&16\end{pmatrix}.
\]

From I2/2, both handoffs have record weight 29/72 and successor weight 43/72, and the full four-dimensional states agree exactly. Starting I3/3 and including the common first anchor gives the same qutrit branch output for both histories as well. Sharp branch weights here use unscaled projector products; any common instrument-density factor would affect both equally.

### An additional exploratory relational check

The independent exact verifier examined the actual penultimate event, beyond the frozen primary quantities. Its overlap with the common final qutrit state sigma3=0 direct-sum sigma differs:

\[
\operatorname{Tr}(P_2\sigma_3)=74/87,
\qquad \operatorname{Tr}(UP_1U^\dagger\sigma_3)=49/58.
\]

The gap is **1/174**. These joint unitary invariants differ, so this is more than a comparison of orientation signs in an external coordinate frame. It concerns the penultimate event, not the shared final anchor. No function of the identical output can universally reconstruct that actual penultimate-event relationship. This is labeled exploratory in `exact_results.json`; it does not assert the event projector is retained or needed for fixed-law prediction.

## 4. What remains positively retained

A fixed W_M is an isometry. It preserves distinguishability already present between its input states. The theorem concerns different process operators acting on the specified common input; it is not a loss theorem for all input information.

The complete output also has nonzero coherence relative to the separately specified record-sector projector Q=diag(I2,0):

\[
\|[W_M(I_2/2)W_M^\dagger,Q]\|_F^2=491/2592>0.
\]

Thus it would be wrong to say there are no noncommuting relations. The archived restricted algebra CI_record direct-sum M_successor cannot access this cross-sector coherence. The source does not derive that accessibility restriction or a native operation using this relation to select its own next interaction.

## 5. Actual implementation access

| Operation | What it receives | What remains supplied |
| --- | --- | --- |
| `weak_ray.sequential_update` | Current state, ordered event iterable, strength | Each event and its order; it returns only weight/state |
| `closure_descent.loop_holonomy` | Entire ordered projector list | The operands and closure traversal |
| `predictive_consumer.event_readings` | Full lifted density matrix | Fixed projector family; exact expectations are computed from the matrix |
| `defect_handoff.handoff_isometry` | Contraction M | Process operator, direct-sum construction and invocation |
| `event_commutant_handoff.global_writer` | `record_blocks,target_block` | Destination index and hardcoded local closure |

The event-derived fixed subspace and commutator components are not consumed by `global_writer` to select its target. No persistent history cache or mutable record was found in these eight modules. This is a scoped static audit, not an exhaustive claim about every file in the repository.

Comparing the family W_M and W_M' is a diagnostic of what those writers retain. It is not evidence that either writer is selected from the live state. If a later calculation supplies a different M, target, basis or event for each identical state, it restores information through the supplied operation.

## 6. Executed verification and controls

`audit.py` imports eight hash-verified source modules from the pinned parent, then uses the original implementations. An independent eigendecomposition block formula checks the SVD-based writer. `verify_exact.py` separately reconstructs the projectors and square roots with SymPy; it imports neither production code nor the numeric writer.

| Check | Observed result |
| --- | --- |
| Exact symbolic sharp-loop and complete handoff equality | PASS |
| Archived sharp-loop full-state gap | 5.70e-16 |
| Frozen 128-case domain, dimensions 2-5: largest full-state gap | 2.06e-15 |
| Largest independent block-formula error | 1.73e-15 |
| Largest W(MR)=W(M)R residual | 9.91e-15 |
| Published weak three-event invariant gap, original source replay | 0.1421169504 |
| Same fixed weak next-probe density gap | 0.0 |
| Weak pair after common diagnostic normalization: full handoff gap | 3.56e-16 |

The weak normalization divides both accumulated length-three amplitudes by the same (sqrt(2))^3 solely to enter the contraction domain. It does not change the inherited weak instrument or propose a physical event rule. Its weight 1.68875 is a density relative to the reference outcome measure, not a probability of a point outcome.

Rejecting controls succeed: a mutated source raises the same provenance verifier's error; a substituted contraction breaks output equality; a pure input separates the two handoffs; changing the supplied target changes the writer output; replacing the oriented complement by a positive un-oriented defect separates the outputs but changes the archived rule. The latter gap is 0.2927814 and must not be counted as native success.

The local independent reviewer additionally constructed equal active outputs for a non-isotropic input with unequal full handoffs, preventing an overbroad theorem. See `REVIEW.md` and its executable control.

The reviewer performed 250 exploratory numerical cases before primary registration. That timing is disclosed in [PREREGISTRATION.md](PREREGISTRATION.md), committed as `3bdb298852406ec680eb0ad461823bf46d3ec2f7`; none is relabeled preregistered. The frozen 128-case primary replay followed the commit. Review corrected an initially overstated source-mutation check: it first only compared hashes, then was changed to exercise the actual rejecting function. Both primary execution outputs and the correction are preserved in `execution.log`.

## 7. Scientific consequence and next target

The minimal-retention objective remains sound: preserve enough distinction to affect a later interaction without encoding the whole event. This audit rules out using this particular isotropic-input handoff as a hidden store of an erased event-relative operand. Its complete output already factors through T.

The next target is an existing operation that uses a relation still present in the live state, with the relevant operand and its accessibility generated internally. The specific surviving relation [H,Q] is a useful candidate only if Q and its consumer have a demonstrated native origin. The inspected event-tuple routines provide conditional algebra constructions, while the writer still takes the target explicitly. Repeating the same family of postprocessing calculations cannot fill that missing connection.

Do not promote this source boundary to a universal impossibility, a complete Genesis mechanism, a physical-time result, or evidence for pink noise. No new event law, register or selector is introduced here.

## Reproduce

From this directory in a checkout of the audit branch:

```bash
python -m pip install numpy==2.3.5 sympy==1.14.0
python audit.py --output replay_results.json
python verify_exact.py
```

Use Python with assertions enabled. The primary local execution used Python 3.12.16. Numerical residuals may differ at rounding level across BLAS implementations; the analytic equality is exact. `results.json` retains every case, and `exact_results.json` records exact values. No complete inherited-stack Actions replay, external peer review, workflow artifact audit, merge or post-merge closure is claimed by this local audit. The draft is a reviewable result, not a certified numbered stage.
