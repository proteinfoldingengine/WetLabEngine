# Genesis Pin: a quantum access boundary, not a derived physical interaction

**Status:** GPT-only two-qubit mathematical witness. Native physical bridge NOT_DERIVED. No Gemini, external AI review, experiment, or native Genesis event invocation.

This draft continues [PR #297](https://github.com/proteinfoldingengine/WetLabEngine/pull/297). It tests the difference between quantum information being present in a joint state and an internally produced operation that lets a receiver act on it.

## Source audit

The original archive is pinned to commit 0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8.

- [v15.15 coherent_records.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v15.15-coherent-records/coherent_records.py), Git blob fdf5367b11729fc1e2bfccd8d8daa2a0c7209049. Its original controller_gate is a coherent memory-block-controlled operation; event_gate then uses the copy gate. The memory registers, read relationships, event names, encoding and schedule remain supplied.
- [v15.22 event_sufficiency.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v15.22-event-sufficient-retention/event_sufficiency.py), blob 0d6f625cc398ce1cd3e2edeac93156ad7b6c5f8e. It distinguishes conditional event-channel sufficiency from a physical occurrence or pruning law.
- [v15.24 composition_gate.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/demos/v15.24-composition-gate/composition_gate.py), blob 30f677476e923696f66a60e4db5834de93d0a1e9. Its two-event batch preprocessing is activated by a condition on a separately supplied future schedule, not by a native interaction choice.

No inspected original caller binds those source operations to the authentic fixed six-vertex Genesis Pin loss. The executable in this PR is NEW independent two-qubit code, not an original-module replay.

## Exact quantum local-access theorem

Use the **supplied** joint factorization into source qubit S and receiver qubit R. Define

\[
|Q\rangle=(|00\rangle+|11\rangle)/\sqrt2,\qquad
|A\rangle=(|00\rangle-|11\rangle)/\sqrt2.
\]

The source marginal and receiver marginal are each I/2 in **both** preparations. A receiver-only CPTP map consequently has the same output on each; a nonselective source-only CPTP operation cannot change the receiver marginal. These are established no-signalling/data-processing facts, not novel physical results.

The *joint* correlation differs:

\[
\langle X\otimes X\rangle_Q=+1,\qquad
\langle X\otimes X\rangle_A=-1.
\]

So the states are globally distinguishable although neither participant's local reduced state distinguishes them. This does not mean the distinction is available to either participant without a joint interaction or an appropriate record-producing communication process. Identity, dephasing and amplitude-damping source/receiver local channels are tested as finite numerical controls; the preceding theorem is general.

## An explicit quiet-preserving joint access family

Let |b> = |01>, and P_A and P_b be the rank-one projectors onto |A> and |b>. Define a *supplied* global operation

\[
U_\theta=I+(\cos\theta-1)(P_A+P_b)
+\sin\theta(|b\rangle\langle A|-|A\rangle\langle b|).
\]

This is unitary because it rotates the orthogonal two-dimensional span of |A> and |b>, while acting as identity on its orthogonal complement. Both are orthogonal to |Q>, so it fixes the **entire quiet joint state**, not merely the receiver marginal. It maps the active state to cos(theta)|A> + sin(theta)|01>.

The active-versus-quiet receiver trace distance is exactly

\[
D_R(\theta)=\sqrt{\sin^4\theta/4+\sin^2\theta\cos^2\theta/2}.
\]

| Supplied coupling parameter | Receiver trace distance | Quiet full-state error | Unitarity error |
|---|---:|---:|---:|
| 0 | 0 | 0 | 0 |
| pi/6 | 0.330718913883 | 0 | 0 |
| pi/4 | 0.433012701892 | 0 | 0 |
| pi/2 | 0.5 | 0 | 0 |

[Executable unitary and CPTP checks](quantum_access.py) and [numerical output](results.json) are bundled.

**Critical qualification:** the two Bell preparations are a NEW operational analogy, not a certified encoding of the original tree-view active/quiet histories. The actual original six-vertex quiet and separate coherent quantum quiet controls were NOT run or replaced by this witness. The tensor factors, coupling, coupling parameter, gate call and all preparation are explicitly supplied. This is not a discovered spontaneous interaction.

## Two distinct boundaries

1. **Access:** no receiver-local operation can respond differently to these same receiver marginals. Some joint-access operation, transmitted operational record, or already accessible correlated carrier is required to use the distinction.
2. **Dynamics:** even after supplying joint access, nothing in the quiet-state identity or initial correlations selects theta. The continuous unitary family gives infinitely many legal choices, from identity to nontrivial response. The allowed actions do not determine a unique action law or activation rate.

The original v15.15 coherent controller is a genuine implemented conditional quantum operation under its supplied record/schedule framework. It does not establish an endogenous event-selection or source-to-receiver relation for the original Genesis Pin fixture.

## Next falsifiable research gate

Identify an inherited **native producer, carrier, consumer and resulting state adoption** that jointly meet these conditions:

- The real original informational occurrence is not replaced by a new prepared event or audit-triggered callback.
- An existing operation carries an event distinction to the receiver's accessible state while preserving coherent joint information when required.
- The receiver's actual native response differs under a matched active/quiet preparation, with no externally supplied joint gate, strength, sender/receiver pairing, or measurement outcome.
- The mechanism has a physically motivated operational mapping and a measurable prediction distinguishing it from the competing identity or alternate-unitary laws.

A physical first coupling, its strength or a probability kernel has NOT been derived by writing down a valid unitary. This narrows the missing postulate to **joint-access initiation/selection**, not merely a numerical compensation algorithm.

**Verdict:** native_bridge_status=NOT_DERIVED; complete_native_example_qualified=false. No default-branch merge, external AI review or physical-stage promotion.
