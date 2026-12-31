# Genesis state-only covariance freeze and intrinsic covariant actualization candidate

**Date:** 2026-12-02 (America/Phoenix)  
**Status:** AUTHOR ANALYTICAL RESULT; exact finite-dimensional checks pass; independent review pending.  
**Project status:** native bridge **NOT_DERIVED**; physical result **Not claimed**; `scientific_breakthrough=false`; no `SUPPLIED -> DERIVED` promotion.

## 1. Question

This note answers the next question left by `QUANTUM_BRIDGE.md` v5:

> Under one Genesis pin, pure P1 restriction leaves zero state contrast on every common algebra. Is the smaller escape a non-restriction state-changing step or a coherent superposition of source alternatives, and can either launch the first quantum event without importing a clock, dispatcher, selected measurement, basis, or network?

The sharper form investigated here is:

> Can one quantum state, by a deterministic basis-independent rule depending on that state alone, generate its own first noncommuting event and retained algebra?

The answer is **no**. A canonical stochastic/covariant escape exists mathematically, but its realized outcome is a new actualization postulate. That escape can generate a first basis-free relation after two events, but the simplest version is still a classical Markov history and therefore is not yet a full quantum Genesis Pin.

## 2. Premise ledger

### Inherited for this analysis

1. One finite-dimensional full matrix algebra \(\mathcal A=M_d(\mathbb C)\).
2. One density operator \(\rho\) representing the Genesis pin.
3. No preferred basis, tensor factorization, network, spatial adjacency, external clock, observer, scheduler, target address, or measurement setting.
4. Conjugation covariance: changing representation by \(U\) changes every output by the same \(U\).

### Derived here

1. The deterministic state-only covariance freeze theorem.
2. The self-Hamiltonian freeze corollary.
3. Deterministic non-restriction channels are insufficient unless they use a non-invariant datum.
4. A coherent superposition of alternative operations imports more structure than a branch-generating instrument and does not by itself actualize one event.
5. A canonical \(U(d)\)-covariant ray instrument gives a basis-free branch-generating candidate.
6. Two realized ray events determine a unitary-invariant relational scalar; two independent qutrit rays determine a third orthogonal rank-one record covariantly.

### Still new / supplied

1. That exactly one instrument outcome intrinsically actualizes.
2. That the outcome is retained as a provenance record on an object available to a later native consumer.
3. That a later operation uses the record in a way not reducible to a classical stochastic history.

The candidate below therefore identifies a smaller missing postulate; it does not close the native bridge.

## 3. Deterministic state-only covariance freeze

Let \(\mathsf D_d\) be the density operators on \(\mathbb C^d\). Consider any deterministic rule

\[
F:\mathsf D_d\longrightarrow\mathsf D_d
\]

satisfying full unitary covariance

\[
F(U\rho U^\dagger)=UF(\rho)U^\dagger
\quad\text{for all }U\in U(d).
\]

No linearity, complete positivity, continuity, differentiability, or Markov assumption is needed.

### Theorem 3.1 — stabilizer freeze

Let

\[
G_\rho=\{V\in U(d):V\rho V^\dagger=\rho\}
\]

be the stabilizer of \(\rho\). Then

\[
F(\rho)\in G_\rho',
\]

where \(G_\rho'\) is the commutant of the stabilizer. If

\[
\rho=\sum_\lambda \lambda P_\lambda
\]

is the spectral decomposition over distinct eigenvalues, then

\[
G_\rho'=\operatorname{span}\{P_\lambda\},
\]

and therefore

\[
\boxed{F(\rho)=\sum_\lambda a_\lambda P_\lambda},
\qquad
\boxed{[F(\rho),\rho]=0}.
\]

#### Proof

For every \(V\in G_\rho\),

\[
F(\rho)=F(V\rho V^\dagger)=VF(\rho)V^\dagger.
\]

Thus \(F(\rho)\) commutes with every unitary acting independently inside each eigenspace of \(\rho\). Schur's lemma makes it scalar on each such eigenspace, giving the displayed form. \(\square\)

### Meaning

A deterministic rule constructed from one state alone may change spectral weights, merge them, or flatten them. It cannot produce an output that fails to commute with the input. It therefore cannot create the first noncommuting reference, orientation, context, or source distinction.

This is the one-state version of the symmetry obstruction already isolated in `QUANTUM_BRIDGE.md` Q2-Q3: a covariant rule cannot generate the asymmetry that it would need to identify a noncentral operation.

### Corollary 3.2 — maximally mixed state cannot start

For

\[
\rho_*=I/d,
\]

its stabilizer is all of \(U(d)\). Hence \(F(\rho_*)\) must be proportional to \(I\), and trace one gives

\[
\boxed{F(I/d)=I/d}.
\]

No deterministic basis-independent state-only law can move an exactly maximally mixed Genesis state.

### Corollary 3.3 — self-Hamiltonian freeze

Suppose a Hamiltonian is itself assigned only from the state and covariantly:

\[
H(U\rho U^\dagger)=UH(\rho)U^\dagger.
\]

The same proof gives \([H(\rho),\rho]=0\). Consequently

\[
\dot\rho=-i[H(\rho),\rho]=0.
\]

A state cannot start its own unitary motion through a deterministic Hamiltonian constructed from that state alone.

### Corollary 3.4 — deterministic retained-algebra selection

Let \(\Sigma(\rho)\subseteq M_d\) be a deterministic covariant choice of a unital \(*\)-subalgebra. At \(\rho=I/d\), \(\Sigma(I/d)\) must be invariant under every inner automorphism. The only such unital \(*\)-subalgebras are

\[
\mathbb C I
\quad\text{and}\quad
M_d(\mathbb C).
\]

A nontrivial proper retained algebra therefore cannot be deterministically selected from the maximally mixed state without an extra symmetry-breaking datum. For a nonsymmetric state, a deterministic selector can use its spectral algebra, but the selected structure is still commuting with the state and does not launch a first noncommuting event.

## 4. Comparison of the two postulates left by Track Q v5

Track Q v5 identified two ways to obtain state contrast on a common algebra:

1. a non-restriction state-changing step;
2. a coherent superposition of source alternatives.

### 4.1 Non-restriction channel

A non-restriction channel is not sufficient by itself. If it is deterministically specified from \(\rho\) alone and obeys covariance, Theorem 3.1 still forces

\[
\Phi_\rho(\rho)\in G_\rho'.
\]

It can create classical spectral evolution but not a noncommuting quantum event. To escape, the channel needs at least one of:

- a non-\(G_\rho\)-invariant reference;
- a second noncommuting input object;
- a branch outcome that actualizes;
- or an explicit failure of covariance.

Thus the phrase “non-restriction channel” hides the real missing ingredient unless its source of symmetry breaking is identified.

### 4.2 Coherent superposition of alternatives

A coherent superposition of alternative operations requires more structure:

- a control degree of freedom;
- distinguishable branch states;
- a relative phase convention;
- a controlled implementation or dilation of the operations;
- and, if one actual event is required, a later actualization rule.

It therefore does not solve the first-event problem on its own. It moves the problem into the origin of the control register, branch basis, implementation, and eventual outcome.

### 4.3 Ordering

The smaller candidate is not “channel versus superposition.” It is:

\[
\boxed{\text{law-level covariance + branch-level actualization}}.
\]

A covariant instrument supplies this distinction cleanly.

## 5. Canonical covariant ray instrument

Let \(\mathbb P(\mathcal H)\) be the rank-one projectors on \(\mathcal H=\mathbb C^d\), with normalized unitarily invariant measure \(\mu\). For a measurable outcome set \(X\subseteq\mathbb P(\mathcal H)\), define

\[
\boxed{
\mathcal I_X(\rho)
=
 d\int_X P\rho P\,d\mu(P)
=
 d\int_X \operatorname{Tr}(\rho P)P\,d\mu(P).
}
\]

This is a completely positive quantum instrument.

### 5.1 Normalization

The Haar identity

\[
d\int P\,d\mu(P)=I
\]

implies

\[
\operatorname{Tr}\mathcal I_{\mathbb P}(\rho)=\operatorname{Tr}\rho.
\]

The probability density for outcome \(P\) is

\[
\boxed{p_\rho(P)=d\operatorname{Tr}(\rho P)}.
\]

Conditioned on any nonzero-probability outcome, the normalized output state is exactly

\[
\boxed{\rho_P'=P}.
\]

The outcome itself selects the proper retained algebra

\[
\boxed{\mathcal R_P=\operatorname{span}\{I,P\}}.
\]

No basis, lattice, address, subsystem split, or selected direction appears in the law.

### 5.2 Covariance

For every unitary \(U\),

\[
\mathcal I_{UXU^\dagger}(U\rho U^\dagger)
=
U\mathcal I_X(\rho)U^\dagger.
\]

The law is fully symmetric. A realized branch is not.

### 5.3 Unconditioned channel obeys the no-go theorem

Using

\[
\int P\otimes P\,d\mu(P)
=
\frac{I+\mathsf{SWAP}}{d(d+1)},
\]

one obtains

\[
\boxed{
\Phi(\rho)
=
\mathcal I_{\mathbb P}(\rho)
=
\frac{\rho+\operatorname{Tr}(\rho)I}{d+1}.
}
\]

For a density operator,

\[
\Phi(\rho)=\frac{\rho+I}{d+1}.
\]

This commutes with \(\rho\), exactly as Theorem 3.1 requires.

For \(\rho=I/d\), the unconditioned state stays \(I/d\), while the outcome distribution is uniform and each realized branch is a rank-one projector. Thus:

\[
\boxed{
\text{symmetry is preserved by the law and the average, but broken by the realized event.}
}
\]

This is the constructive escape from the deterministic freeze.

## 6. What must be added physically

The instrument formalism gives probabilities and conditional states. It does not derive why exactly one outcome becomes the internally consequential event of a closed universe.

The candidate additional postulate is therefore:

> **Intrinsic Covariant Actualization (ICA):** a fixed covariant instrument intrinsic to the quantum-information system produces one realized outcome, without an external observer, setting, clock, or dispatcher; that outcome remains available as a provenance-bearing record to the next native operation.

ICA is not claimed as established physics. It names the exact missing datum exposed by the no-go theorem.

A full Genesis Pin needs two clauses, not one:

1. **Actualization:** one covariant branch becomes the event.
2. **Retention:** its outcome record persists long enough to constrain a later operation.

The current ray branch \(P\) is a short-term record because it is the post-event state itself. Persistence through later reconvergence, and use by an inherited consumer, remain open.

## 7. First relation and first geometry-like data

One event creates a distinction but not a relation. Let two realized events be rank-one projectors \(P\) and \(Q\).

### 7.1 First relational scalar

The quantity

\[
\boxed{w(P,Q)=\operatorname{Tr}(PQ)=|\langle p|q\rangle|^2}
\]

is invariant under simultaneous unitary conjugation. It needs no coordinates or background adjacency.

It gives the Fubini-Study separation

\[
\boxed{d_{\rm FS}(P,Q)=\arccos\sqrt{\operatorname{Tr}(PQ)}}.
\]

This is a pre-spatial information geometry on realized event records, not yet spacetime geometry.

### 7.2 Qutrit triadic closure

For two linearly independent qutrit rays, define

\[
\boxed{R=I-\operatorname{supp}(P+Q)}.
\]

Then \(R\) is the unique rank-one projector satisfying

\[
RP=RQ=0.
\]

It is covariant:

\[
R(UPU^\dagger,UQU^\dagger)=UR(P,Q)U^\dagger.
\]

Thus two events can derive a third relational record without choosing a basis. In the frozen executable example,

\[
P=|0\rangle\langle0|,
\qquad
Q=|+_{01}\rangle\langle+_{01}|,
\]

so

\[
\operatorname{Tr}(PQ)=1/2,
\qquad
d_{\rm FS}=\pi/4,
\qquad
R=|2\rangle\langle2|.
\]

This is a concrete information-to-relation step. It is not yet a derivation of network topology, dimension, curvature, or cosmological geometry.

## 8. Critical negative result for the candidate

The canonical ray instrument is measure-and-prepare. After one realized ray \(P\), the next outcome \(Q\) has transition kernel

\[
\boxed{K(P,dQ)=d\operatorname{Tr}(PQ)\,d\mu(Q)}.
\]

Consequently, a history of actualized rays can be represented as a classical Markov chain on projective Hilbert space. The overlap geometry may be quantum-derived, but the realized history alone is classically simulable.

Therefore ICA plus the ray instrument does **not** yet meet the full quantum-witness obligation. It supplies:

- a basis-free first event candidate;
- a first internal reference;
- a first relational scalar;
- and a route to a finite relational complex.

It does not yet supply:

- interference between histories;
- a nonbroadcastable retained record;
- contextual sequential statistics;
- or a receiver-accessible noncommuting consequence.

## 9. Main result

The investigation yields a sharper Genesis boundary:

\[
\boxed{
\begin{array}{l}
\text{One quantum state + deterministic covariance}\
\quad\Rightarrow\quad\text{spectral/classical evolution only};\\[1mm]
\text{covariant instrument + realized outcome}\
\quad\Rightarrow\quad\text{a basis-free first event and first relation};\\[1mm]
\text{persistent nonclassical record + native consumer}\
\quad\Rightarrow\quad\text{still open.}
\end{array}}
\]

The comparison requested by Track Q v5 is therefore:

- a deterministic non-restriction channel is too weak unless it imports symmetry-breaking data;
- coherent superposition is stronger and imports a control structure while still lacking actualization;
- a covariant instrument with intrinsic actualization is the smaller clean candidate;
- but its simplest ray realization remains a classical-shadow event history.

## 10. Next decisive test

The next question should be:

> Does there exist a finite-dimensional, basis-free covariant instrument whose realized record is retained on the same provenance-bound quantum object and whose native sequential use produces a nonclassical witness, without a supplied ancilla, tensor factorization, measurement setting, clock, or dispatcher?

Two acceptable outcomes are:

1. a constructive instrument/consumer pair with contextual or interference-sensitive sequential statistics;
2. a no-go theorem proving that any such single-object covariant instrument reduces to a classical Markov history, thereby identifying a stronger required postulate such as intrinsic quantum memory or algebra growth.

## 11. Executable checks

`verify.py` checks:

- the unconditioned ray-channel formula in an explicit qutrit example;
- commutation of the average output with the input;
- invariance of the maximally mixed state;
- branch-level breaking of the input stabilizer;
- unitary covariance;
- the first overlap relation;
- and qutrit orthogonal-record covariance.

Run:

```bash
python -B verify.py | cmp - expected.json
```

The frozen output is byte-identical and all internal assertions pass.

## 12. Relationship to standard quantum-information results

This result is aligned with, and does not claim priority over:

- resource theories of asymmetry, where covariant operations cannot generate asymmetry from symmetric input without an asymmetric resource;
- covariant quantum-instrument structure theorems;
- no-programming results, which make explicit the program/control resource required to select operations;
- coherent-control results showing that superposed channel control depends on implementation data beyond the channel map;
- and no-broadcasting, which blocks creation of the extra noncommuting copies used by some positive controls.

The local contribution is the integration of these constraints with the UQCF-GEM Genesis Pin obligations and the explicit identification of intrinsic covariant actualization plus retained nonclassical memory as the remaining boundary.
