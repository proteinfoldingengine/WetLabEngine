# Axiom audit and the faithful-stationary repair obstruction

## Result

One specific inherited class left open in Track B v89 can be resolved conditionally.

**A quantum channel preserving a faithful stationary state cannot transfer population into an invariant quiet subspace.** This applies to the Schrödinger adjoints of the non-tracial, globally omega-preserving conditional expectations named in v89, provided the channel and quiet projection act on the same actual algebra.

Non-unitality alone does not escape this obstruction. An explicit non-tracial conditional expectation below is non-unital in the Schrödinger picture, preserves a full-rank state and leaves a quiet subspace invariant. Its inflow into that subspace is exactly zero.

This is a no-directed-repair theorem, not a no-interaction theorem. A channel may change coherence or change states within the complementary sector while satisfying the theorem. The user's weaker objective of retaining enough information to affect another interaction remains logically distinct from restoration.

The inherited axiom audit also distinguishes strict pruning, selection and occurrence. It expressly treats strictness as a postulate and the actual step channel as supplied. The existing atomic theorem derives a branch's form conditional on a proper primitive event and its face. It does not derive the current record-to-receiver connection.

No archive-wide absence theorem or new physical law is claimed.

## Sources actually read

The full files and their Git blobs are retained in source/, inventory.json and stationarity_sources.json.

The authoritative Track B sources were read at commit 0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8.

- [AXIOM_AUDIT.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/research/physical-bridge/loop-results/AXIOM_AUDIT.md), Git blob 818e128bb5eee68b7ca5e008fdc6f2b12cf96706.
- [Track B v89](https://github.com/proteinfoldingengine/WetLabEngine/blob/0c77bf0c83b7961a06e8d097e10cfdf59cbc77b8/ResearchHistory/UQCF-GEM/research/physical-bridge/loop-results/2026-12-09_1848_trackB_v89_RESULT.md), Git blob 370e544290bf6f762418ccb45f3bf5a339a2a858.

The quantum actualization documents were read at commit 33710b92f7d89e6bdc73c31d49f0fe50c6010c38.

- ATOMIC_ACTUALIZATION.md, Git blob 3c4652da3ed31c249d96ca73e7b0deffa681f1f6.
- PRIMITIVE_SYSTEMHOOD.md, Git blob 133d33954903661b4c2687746e9f1797daf2224e.
- RESULT.md, METHOD.md, INTERNAL_ACCESS_STATE.md, CLOSED_PROCESS_SELECTION.md, EVENT_COMMUTANT_HANDOFF_BOUNDARY.md and MINIMAL_RECORD_DILATION.md.

The original Python helpers atomic_actualization.py, primitive_systemhood.py and verify_atomic_actualization.py were also read in the already verified prior source cache. The new exact verifier reconstructs the matrices independently and imports none of those implementations.

The source documents label their analytical results conditional and their native bridge unproved. Their premise classifications must not be silently promoted to independently accepted physical axioms.

## 1. The precise theorem

Let Phi be a completely positive trace-preserving map on matrices over a finite-dimensional Hilbert space. Let S be an orthogonal projection. Assume

1. Every S-supported input has S-supported output under Phi.
2. There is a faithful stationary state omega on this same domain, meaning omega is positive definite and Phi(omega)=omega.

Then

\[
\boxed{\Phi^\dagger(S)=S.}
\]

Consequently, for every input rho,

\[
\operatorname{Tr}[S\Phi(\rho)]=\operatorname{Tr}(S\rho).
\]

In particular, an input entirely in the orthogonal complement cannot acquire any S population.

Fixing every quiet S state is stronger than the first premise. Invariance alone suffices.

### Proof

Decompose the Hilbert space into S and its orthogonal complement. For any Kraus family K_i of Phi, invariance of S forces

\[
K_i=
\begin{pmatrix}
A_i&B_i\\
0&D_i
\end{pmatrix}.
\]

This follows because a positive sum of output populations outside S is zero for every input vector in S, so every individual lower-left Kraus block is zero.

Trace preservation gives

\[
\sum_iA_i^\dagger A_i=I_S,\qquad
\sum_iA_i^\dagger B_i=0.
\]

Therefore

\[
\Phi^\dagger(S)-S
=
\begin{pmatrix}
0&0\\
0&\sum_iB_i^\dagger B_i
\end{pmatrix}
\equiv D\ge0.
\]

Stationarity implies

\[
\operatorname{Tr}(\omega D)
=\operatorname{Tr}[S(\Phi(\omega)-\omega)]=0.
\]

Faithfulness now gives D=0. Equivalently, if omega >= lambda I with lambda>0, then

\[
0=\operatorname{Tr}(\omega D)\ge\lambda\operatorname{Tr}(D)\ge0.
\]

Hence every B_i vanishes. No Kraus amplitude transfers the complement into S. This proves the statement.

### Algebraic form

The same conclusion does not require a full matrix algebra or a full-rank density on an ambient universe.

Let F be a unital CP endomorphism of a finite-dimensional von Neumann algebra A. Let S be a projection in A with F(S)>=S, and let omega be a faithful positive functional on A such that omega composed with F equals omega. Then

\[
\omega(F(S)-S)=0,\quad F(S)-S\ge0
\]

and faithfulness on A gives F(S)=S.

Thus a pure ambient vector can still satisfy the needed faithfulness on a proper accessible algebra. The essential questions are whether S belongs to that algebra and whether the actual endomorphism preserves its faithful state.

### Approximate stationarity

In the matrix case, retain exact S-invariance but allow Phi(omega) to differ from omega. Then

\[
\boxed{
\lambda_{\min}(\omega)\operatorname{Tr}D
\le D_{\rm tr}(\Phi(\omega),\omega).
}
\]

The first inequality is positivity. The second uses the variational trace-distance bound for the effect S on the traceless Hermitian difference Phi(omega)-omega.

This states a quantitative cost of directed repair under an otherwise faithful reference. Exact fixed-state preservation cannot conceal a positive inflow. The candidate return saturates the bound for the maximally mixed reference.

## 2. Application to the inherited conditional-expectation class

Track B v89 section B89.2(iv) leaves non-tracial, omega_0-preserving conditional expectations open because their Schrödinger maps need not be unital.

The missing distinction is between unitality and preservation of a faithful stationary state.

For a Heisenberg conditional expectation E from A onto a unital subalgebra N, compose with the inclusion to view it as an endomorphism of A. Its predual is a CPTP Schrödinger map Phi on states of A. If

\[
\omega_0\circ E=\omega_0
\quad\text{on all of A},
\]

then Phi fixes omega_0. If omega_0 is faithful on A and the required quiet projection S is invariant under Phi, the theorem applies even when Phi is non-unital.

**That closes the directed-repair possibility for the explicitly omega_0-preserving endomorphism class left open in v89.**

This is not a closure of every version of P1.

- An arbitrary conditional expectation fixes N. It does not automatically preserve omega_0 on all of A.
- Pure restriction is the predual of the inclusion N into A. It maps states between different domains, so an endomorphism theorem cannot be applied without specifying the common representation and observable identification.
- A moving or channel-dependent reference is not the same as a common fixed faithful omega.
- Faithfulness on S alone does not give faithfulness on S plus T.
- The source postulate G gives a faithful Genesis functional. It does not by itself state that every possible later channel preserves that full-domain functional.

These qualifications are required by AXIOM_AUDIT.md itself. Its P1b paragraph explicitly distinguishes agreement on the retained algebra from global omega preservation.

## 3. What this says about the PR270 return

Independently reconstruct the nine-dimensional writer sectors S,T,E, with S+T+E=I. For the previously proposed channel

\[
\Phi_g(\rho)
=A_g\rho A_g^\dagger+
gV\operatorname{Tr}_R(T\rho T)V^\dagger,
\qquad A_g=S+\sqrt{1-g}T+E,
\]

the exact identities are

\[
\boxed{\Phi_g^\dagger(S)-S=gT}
\]

and

\[
\boxed{\Phi_g(I)-I=g(S-T).}
\]

For every g>0, this channel has positive inflow and cannot preserve any faithful state on the full nine-dimensional domain. It also cannot preserve a faithful state on Q=S+T when restricted to that domain.

The quiet reference S/3 is fixed, but it is rank three. It is not faithful on Q or on the whole pair. Choosing this reference for the Petz construction therefore does not turn the candidate into the faithful omega_0-preserving class.

For omega=I/9, the exact reference drift is

\[
D_{\rm tr}(\Phi_g(\omega),\omega)=g/3.
\]

At g=3/4, it is 1/4. This is not an approximation error. It is the mathematically required change in that reference state. For a separate choice of reference, the appropriate stationarity test must be performed on that actual state rather than inferred from this particular fixture.

## 4. Substantive controls and scope counterexamples

The independent script has 57 exact assertions. Its controls separate every load-bearing premise.

| Control | Faithful fixed state | Quiet subspace invariant | Directed inflow |
|---|---|---|---|
| Non-tracial reset within the complementary block | Yes | Yes | Zero |
| Amplitude damping with a pure fixed point | No faithfulness | Yes | Positive |
| Amplitude damping tested against I/2 | Reference not fixed | Yes | Positive |
| Unitary swap with fixed I/2 | Yes | No | Positive, balanced by outflow |
| Block phase diag(1,i) with fixed I/2 | Yes | Yes | Zero, but coherent readout changes |

The non-tracial conditional-expectation control uses a qutrit with S=|0><0| and T=I-S. Its Schrödinger map leaves the S block alone and resets the T block to diag(2/3,1/3), discarding inter-block coherences. It fixes

\[
\omega=\operatorname{diag}(1/2,1/3,1/6),
\]

while

\[
\Phi(I)=\operatorname{diag}(1,4/3,2/3)\ne I.
\]

Its Heisenberg adjoint is an idempotent bimodule projection onto the algebra of matrices diag(a,b,b). This is an actual non-tracial state-preserving conditional expectation, not merely a non-unital channel with no link to the source class.

Its S inflow is exactly zero.

The block-phase control fixes a pure quiet state and a faithful reference but changes an X readout from 1 to 0 on a coherent input. Thus the theorem does not prohibit a one-use information-sensitive response. It prohibits directional population transfer into a subspace that is already invariant.

## 5. The primitive-event type cannot be changed silently

ATOMIC_ACTUALIZATION.md makes a conditional theorem from CP atomicity, trace-nonincreasingness and unnormalized repeatability. For a single-amplitude branch rho -> K rho K†, those assumptions force K, up to phase, to be an orthogonal projector.

Its sequential-primitivity clause additionally requires a proper corank-one retained projector.

The source's minimal_face_path is explicitly a control path

\[
K_s=P+(1-s)(I-P),\qquad
J_s=\sqrt{2s-s^2}(I-P).
\]

The source document computes

\[
K_s^2-K_s=-s(1-s)(I-P).
\]

Only s=0 and s=1 are repeatable endpoints. The source explicitly says this control does not derive s or why the endpoint occurs.

PR270's supplied call uses P=S+E on a nine-dimensional pair and s=1/2. Here P has rank six and corank three. The amplitude satisfies

\[
K_{1/2}^2-K_{1/2}=-T/4.
\]

The code constructor can accept that argument, but this does not make it a corank-one, repeatable primitive event under the theorem's premises.

There is a second type distinction for the later corrective branches. Each branch takes T into S and annihilates S. Hence any product of two corrective amplitudes is zero. More generally, a map whose entire output is in S and which annihilates S has square zero. If such a map were also required to be idempotent, it would have to vanish.

The complete g=1 channel is idempotent. That does not make each corrective branch an unnormalized-repeatable atomic event.

These facts do not rule out composites of inherited primitives. They require the composite, its source-defined operands and its use to be shown. The parent and writer-route investigations independently test such compositions, including a strict-pruning countermodel and one-use coherence responses.

## 6. Occurrence, selection and response must remain separate

The inherited documents support the following distinctions.

| Question | What the read source actually supplies |
|---|---|
| What is the form of an already specified repeatable atomic branch? | A projector branch, conditionally derived. |
| What is the rank of an already specified proper primitive support loss? | Corank one, conditionally derived. |
| What is the state update after a specified ordered projector history? | Ordered Lüders composition. |
| Which face is next? | Not derived by that branch-form theorem. |
| Does some strict pruning occur? | I-b labels strictness a postulate. |
| Which concrete step channel implements the inclusion? | I-c labels it supplied by the dynamics. |
| Does any pruning event require a response at this receiver? | No such implication follows from occurrence alone. |
| Does a faithful omega-preserving CE restore T into invariant S? | The theorem above excludes it on the same domain. |
| Can a quiet-preserving operation still alter a later coherent readout? | Yes. The no-inflow theorem does not exclude it. |

An existing transition law can be native even though it is evaluated by a Python interpreter. The presence of a function call is not itself evidence of an external physical dispatcher. The relevant question is whether the inherited model fixes that operation and its operands from its state or preceding event, rather than the researcher selecting them.

Similarly, if occurrence of a nontrivial event is already accepted for the task, one must not reject a conditional law merely because it does not create an event from nothing. The identity countermodel only applies to a premise set that allows identity. If strict pruning is imposed, the appropriate countermodel must itself prune strictly while leaving the target response absent. The parent investigation tests exactly that stronger control.

The archived I-b and I-c entries explain why the current connection problem is not settled by the conditional primitive theorem. A proper event can be assumed to occur and its algebraic form derived, while its selected joint face and its handoff to this receiver remain unspecified.

## Reproduce

Run

~~~sh
python check_axioms.py
~~~

The script writes results.json. Its stdout and stderr are preserved as check_axioms.stdout and check_axioms.stderr. All 57 assertions passed.

The general theorem is established by the block and positivity argument above. The finite checks verify concrete identities and counterexamples; they are not used as a finite-sampling proof of the theorem.

This is retrospective local analysis. External review, native execution of a derived connection, repository integration and full inherited-stage closure are not claimed.
