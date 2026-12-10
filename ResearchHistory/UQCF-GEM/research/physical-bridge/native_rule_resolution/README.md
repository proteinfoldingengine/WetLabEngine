# Native rule resolution: a retained-label continuation and its physical boundary

Date: 2026-12-10.

**Result:** An inherited rule that carries an incoming distinction into a subsequent committed receiver write has been located and executed. A smaller existing quantum instrument also suffices for a one-use receiver response. The inherited material inspected here does not yet identify the actual physical event with either operation and its joint operands.

This is an unnumbered retrospective research packet. It is not a prospectively registered retained stage, a complete foundational-stack run, or a claim that the Genesis Pin has been closed.

## 1. Keep the original target

The accepted question is whether a system retains just enough information to influence a further interaction without reconstructing the entire original event. Permanent memory, irreversible return to a quiet state, permanent repair, and indefinite repeatability are stronger goals and are not required here.

An event may already be accepted as occurring. The question is which inherited law supplies its operation type, operand relation and receiver access. The presence of a Python call is not by itself evidence of an external physical scheduler. What matters is whether the operation and its operands are inherited from the modeled state or event, or supplied in the experiment.

The preceding [PR270](https://github.com/proteinfoldingengine/WetLabEngine/pull/270) demonstrated a writer-defined conditional return and established its resources. Its original and supplemental independent review texts were read at archive commits `6563835e38961a75f7dbdb3895460039ff999be5` and `096aeec98baee01352abea9432a808bb9c612ed8`. Those accepted conditional constructions remain intact. This packet studies the weaker one-use target and concrete source callers.

## 2. Positive source finding: the existing packet continues

At authority head `0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8`, the original v16.54 `model.py::Path.packet(x,y,original=None)` implements

\[
M_{x\leftarrow y}(A)_i=
\begin{cases}
A_i\cup\{x\},&y\in A_i,\\
A_i,&y\notin A_i.
\end{cases}
\]

The existing function retains its incoming operand \(x\), the common label \(y\), and its original rows. It writes \(x\) into the rows containing \(y\). Each original `toggle` appends the successor state, and `Path.last` exposes that successor. This is a live continuation within the original path object.

The unchanged call chain `mechanisms.produce → packet_family → Path.packet → Path.toggle` was executed on a new diagnostic using the generic original constructors. For \(x=0\) or \(x=1\), with common \(y=2\):

| Stage | Incoming 0 | Incoming 1 |
| --- | --- | --- |
| Initial source row | {1,2} | {0,2} |
| Initial receiver row | {2} | {2} |
| First write | Source gains 0 | Source gains 1 |
| Entire intermediate table | ({0,1,2},{2},{0},{1}) | Identical |
| Next write in the same packet | Receiver gains 0 | Receiver gains 1 |

Both original paths have covering numbers \(3\to3\to2\), meet the row-width floors, and pass the original independent verifier. All 24 row presentations in each arm also pass: 48 endpoint checks. Their endpoints agree after undoing each row permutation. The order of individual writes follows row presentation; source-before-receiver order is not separately derived.

This answers a source possibility explicitly left unchecked in Track B v86: an original caller can carry an incoming operand across the coincidence of the visible tables and use it for the next write. A table-only state description omits part of the active original program state.

For this two-arm continuation, one binary distinction is behaviorally sufficient. The actual frame stores more than one bit, including \(x,y\), its base rows, and loop position. The operand was present before the source write; this is shared-operand continuation, not proof that the first write created a new record or caused the second through a newly derived physical channel.

### The essential adverse control preserves the event

The unchanged primitive `Path.toggle(0,x,True)` performs the very same source gain and reaches the same intermediate table, while leaving the receiver unchanged. It does not automatically start `packet`.

Therefore:

- If the accepted event is already an activation of the inherited packet with its operands, the receiver continuation follows.
- If the accepted event is only an individual source gain, its packet continuation is not implied.

This is a concrete operation-type boundary, not a requirement to explain the universe's first event from nothing.

### Where the pair comes from

All 15 Python files in the pinned v16.54 subtree were examined for direct packet calls. The four direct sites use a pair from a supplied case identity, a sequence of such pairs, an ordered pair from the current minimum cover, or the first two labels of a canonical cover. The historical campaign enumerates ordered pairs. State-derived cover routes exist, but their pair choices use label ordering and route choices; none of these inspected callers binds an independently occurring source gain to the physical record/carrier pair.

The complete source trace, all 42 source identities, both executable checks and controls are in [source_expansion/REPORT.md](source_expansion/REPORT.md).

## 3. A smaller one-use quantum response already exists

Use the existing qutrit record and carrier. Let \(S=VV^\dagger\) be the intact coherent writer range, \(E\) the equal-coordinate sector, \(Q=I-E\), and \(T=Q-S\) the disturbed sector. These are quantum projectors, distinct from the row names in the packet's source report.

The supplied joint projector \(P=I-T\) can be passed directly to the unchanged `atomic_actualization.minimal_face_path`. Keeping both outcomes gives

\[
\Lambda_s(Y)=(I-sT)Y(I-sT)+(2s-s^2)TYT,\qquad 0\le s\le1.
\]

This channel fixes every \(S\)-supported quiet state. It preserves the population in \(T\), while attenuating coherence across the \(S/T\) boundary. That change can alter a later carrier readout.

For the archived disturbed fixture \(Z\), the inherited receiver effect has expectation

\[
\operatorname{Tr}\!\left[O\,\operatorname{Tr}_R\Lambda_s(Z)\right]
=\frac{485-12s}{3888}.
\]

| Strength | Receiver readout | Disturbed-sector weight | Quiet coherent family |
| --- | --- | --- | --- |
| 0 | 485/3888 | 1/4 | Fixed |
| 1/2 | 479/3888 | 1/4 | Fixed |
| 1 | 473/3888 | 1/4 | Fixed |

Thus an informational distinction can affect a further interaction without repairing the disturbed state. This is closer to the original parsimony target than requiring a directed return. The nontrivial channel still has Kraus rank two, so a pure-environment implementation requires a two-dimensional outcome factor; physical availability is not inferred from the formula.

The conditional response is not a native physical completion. The joint \(T\), access to the record/carrier pair, a nonzero strength and the operation/event association remain supplied. The quiet guarantee covers the coherent \(S\) family. It does not cover every definite labelled exclusion preparation, which has nonzero \(T\) weight.

### Primitive types were checked

The rank-six \(P=I-T\) is not itself a corank-one primitive in dimension nine. A tested formal compilation uses three commuting rank-eight retained projectors \(P_j=I-|w_j\rangle\langle w_j|\). Summing all eight outcome histories in all six orders yields

\[
\Xi(Y)=PYP+\sum_j|w_j\rangle\langle w_j|Y|w_j\rangle\langle w_j|.
\]

This fixes the coherent quiet family and gives readout \(467/3888\), with unchanged \(T\) weight. The exact event set is still supplied. Complementary rank-one outcomes are not mislabeled as corank-one retained primitives.

The full calculation and original-interface checks are in [writer_inverse/REPORT.md](writer_inverse/REPORT.md).

## 4. Resolve the specific conditional-expectation question

Track B v89 explicitly left non-tracial, faithful-state-preserving conditional expectations open as a possible source of directed quiet-preserving restoration.

For a CPTP map \(\Phi\) on a common finite-dimensional domain, suppose \(S\) is invariant and a faithful state \(\omega\) is stationary. Then

\[
\boxed{\Phi^\dagger(S)=S.}
\]

There can be no population transfer from the complement into \(S\). In \(S\oplus S^\perp\), invariance makes every Kraus operator upper block triangular. Trace preservation then gives

\[
\Phi^\dagger(S)-S=
\begin{pmatrix}0&0\\0&\sum_i B_i^\dagger B_i\end{pmatrix}\ge0.
\]

Stationarity makes its expectation in \(\omega\) zero, and faithfulness forces it to vanish.

This closes the named class for directed restoration under those premises. Non-unitality alone does not evade it. It does not forbid coherence changes or the one-use channel above. It does not apply automatically to pure restriction between different algebras, a changing reference, a nonfaithful reference on the actual algebra, or a channel not preserving that reference.

This is an application of standard quantum-channel invariant-subspace reasoning, not a claimed new general theorem. Primary background: [Carbone and Pautrat, arXiv:1507.08404](https://arxiv.org/abs/1507.08404), and [Carbone and Jenčová, arXiv:1905.00857](https://arxiv.org/abs/1905.00857). The direct proof and 57 exact controls are in [axioms/REPORT.md](axioms/REPORT.md).

## 5. Requiring an actual pruning event does not select this response

The countercontrol is stronger than setting an interaction coefficient to zero. The original pinching constructor implements a nonidentity strict reduction

\[
\mathcal L(Y)=QYQ+\sum_j E_jYE_j
\]

whose image is \(M_6\oplus\mathbb C^3\), yet it fixes every \(Q\)-supported receiver input.

A second conditional expectation

\[
\mathcal M(Y)=QYQ+\operatorname{Tr}(EY)E/3
\]

strictly reduces the actual algebra \(M_6\oplus\mathbb C^3\) to \(M_6\oplus\mathbb C I_3\). This second transition preserves the central-owner inclusion condition by merging the three \(E\) owners, and it still leaves the receiver's \(Q\) block untouched.

Both have faithful stationary witnesses. A positive-definite input retaining the archived carrier coherence is also fixed. Thus neither actual pruning nor owner consistency alone requires this particular receiver to change. These controls do not refute a further rule that specifies the target operation.

The complete matrix-unit, image-algebra, owner and faithful-state checks are in [strictness/REPORT.md](strictness/REPORT.md).

## 6. The precise native rule that remains to be sourced

The required association can now be stated concretely:

> An existing event must carry or determine the retained operand relation, and the inherited law must apply that relation to this actual receiver/record system.

The structural packet already supplies the continuation once its operation type and operands are established. The quantum instrument already supplies a valid quiet-preserving response once its joint face is established. The inspected sources have not established the correspondence between those two contracts.

The existing axiom ledger is consistent with that conclusion:

| Item | Source status |
| --- | --- |
| A faithful state on the actual initial algebra | Postulate G-c |
| Strict pruning occurs | Postulate I-b |
| Concrete step channel and inclusion | Supplied by the dynamics in I-c |
| Form of a specified repeatable atomic branch | Conditionally derived |
| Corank of a specified proper primitive loss | Conditionally derived |
| Update for a specified ordered history | Determined after the projectors/history are specified |
| Existing packet continuation with bound operands | Located and executed here |
| Present physical event selects and uses that joint relation | Not derived in the inspected material |

The productive next source task is to find a producer of that binding: an inherited event object that passes its retained operand into the existing packet or joint instrument. The same event must be kept in the control; replacing it by "nothing happens" is too weak. Pair choice from experiment identities, canonical label priority or a newly inserted reader must remain explicit additions if no such producer exists.

## 7. Reproduction and disposition

The packet contains six scoped executable checks: packet continuation, an independent active-frame/suffix check, original live source rules, one-use quantum response, faithful-stationary axiom controls, and strict-pruning countermodels. Every imported source is pinned and included unchanged. Exact symbolic claims are separated from bounded source-composition residuals.

Run:

~~~sh
python -m pip install -r requirements.txt
python VERIFY_MANIFEST.py
python run_audit.py --portable
~~~

The verifier checks the frozen file universe and hashes before execution. The runner compares all exact result identities and values and separately bounds only named floating residuals. It records whether the result bytes were identical, rather than treating a tolerance comparison as byte identity.

The local independent reviews are from separately assigned agents in this research turn. The original packet verifier is inherited independent verification code. Neither is represented as new external Gemini acceptance. The GitHub verification evidence and any external review must be recorded separately against the exact published science commit.

**Disposition:** substantial conditional progress; physical binding and compulsory receiver interaction remain open. No gravity, spacetime, pink-noise or experimental-physics claim is made.
