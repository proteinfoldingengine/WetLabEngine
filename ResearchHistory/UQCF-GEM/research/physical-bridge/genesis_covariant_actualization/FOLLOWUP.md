# Same-object quantum memory and the actualized-history boundary

**Date:** 2026-12-02 (America/Phoenix)  
**Status:** AUTHOR ANALYTICAL FOLLOW-UP; finite checks pass; independent review pending.  
**Project status:** native bridge **NOT_DERIVED**; physical result **Not claimed**; `scientific_breakthrough=false`; no `SUPPLIED -> DERIVED` promotion.

## Question and result

The first result proved that one state plus a deterministic conjugation-covariant rule cannot generate its own first noncommuting event. Its covariant rank-one escape generates a basis-free event, but is measure-and-prepare and therefore a classical Markov history.

This follow-up asks whether the **same quantum object** can retain an order-sensitive quantum record and whether a later repetition of the same fixed law can consume it without a supplied network, tensor factorization, target, clock, or measurement setting.

The answer has two parts.

1. **Positive:** an unsharp covariant ray instrument retains a full-rank, noncommuting, nonbroadcastable record on the same system. Its branches preserve entanglement. A qutrit control gives two histories with the same latest event but different current states and different next-event probabilities.
2. **Negative:** the actualized outcome history of any one fixed instrument has an exact classical hidden-state realization whose hidden state is the conditional density matrix. The same holds for policies driven only by prior actualized outcomes. Quantum memory alone is therefore not an outcome-only operational witness.

## Unsharp covariant ray instrument

Let \(\mathcal H=\mathbb C^d\), and let \(P\) range over rank-one projectors with normalized unitarily invariant measure \(\mu\). For \(0\leq\eta\leq1\), define

\[
E_P^{(\eta)}=(1-\eta)I+\eta dP,
\]

\[
K_P^{(\eta)}=\sqrt{E_P^{(\eta)}}
=\alpha P+\beta(I-P),
\]

where

\[
\alpha=\sqrt{1+\eta(d-1)},\qquad \beta=\sqrt{1-\eta}.
\]

The instrument density is

\[
\boxed{\mathcal J_P^{(\eta)}(\rho)=K_P^{(\eta)}\rho K_P^{(\eta)}}.
\]

Because \(\int P\,d\mu(P)=I/d\),

\[
\int E_P^{(\eta)}\,d\mu(P)=I.
\]

It is fully covariant:

\[
\mathcal J_{UPU^\dagger}^{(\eta)}(U\rho U^\dagger)
=U\mathcal J_P^{(\eta)}(\rho)U^\dagger.
\]

At a fixed ray, covariance forces every effect density to have form \(aP+b(I-P)\); normalization gives \(a+(d-1)b=d\). Thus the displayed effects are the canonical one-parameter covariant family. The square-root instrument is one implementation, not the unique instrument with those effects.

- \(\eta=0\): uniform event law and unchanged state.
- \(\eta=1\): the prior rank-one measure-and-prepare instrument.
- \(0<\eta<1\): every \(K_P\) is invertible and retains input quantum information.

## One event leaves a genuine same-object quantum record

For the maximally mixed Genesis state \(\rho_*=I/d\), the first outcome density is uniform and the conditioned state is

\[
\boxed{\sigma_P=\frac{1-\eta}{d}I+\eta P.}
\]

For \(0<\eta<1\), it is full rank. For generic rays,

\[
\boxed{[\sigma_P,\sigma_Q]=\eta^2[P,Q].}
\]

The record family is therefore noncommuting and, by no-broadcasting, cannot be copied to independent records. Since \(K_P\) is invertible, applying a branch to one half of a full-Schmidt-rank pure state preserves Schmidt rank; each branch is not entanglement breaking.

The second-event density is

\[
\boxed{p(Q\mid P)=1+\eta^2\bigl(d\operatorname{Tr}(PQ)-1\bigr).}
\]

Thus the first relation remains the basis-free overlap \(\operatorname{Tr}(PQ)\), while the post-event state now retains additional quantum information.

The unconditioned channel is depolarizing:

\[
\Phi_\eta(\rho)=\lambda_\eta\rho+(1-\lambda_\eta)\operatorname{Tr}(\rho)I/d,
\]

\[
\lambda_\eta=1-\frac{(\alpha-\beta)^2}{d+1}.
\]

## Exact qutrit provenance control

Take

\[
d=3,\quad \eta=1/2,\quad \rho_*=I/3,
\]

\[
P=|0\rangle\langle0|,\quad
Q=|+_{01}\rangle\langle+_{01}|,\quad
R=|2\rangle\langle2|.
\]

After the first two events,

\[
\rho_{PQ}=
\begin{pmatrix}
37/54&5/18&0\\
5/18&13/54&0\\
0&0&2/27
\end{pmatrix},
\]

\[
\rho_{QP}=
\begin{pmatrix}
20/27&2/9&0\\
2/9&5/27&0\\
0&0&2/27
\end{pmatrix},
\]

and

\[
\boxed{\|\rho_{PQ}-\rho_{QP}\|_2=1/9.}
\]

The next realized event is the same ray \(R\), with the same density in both histories:

\[
\boxed{p(R\mid PQ)=p(R\mid QP)=11/18.}
\]

After that common event,

\[
\rho_{PQR}=
\begin{pmatrix}
37/66&5/22&0\\
5/22&13/66&0\\
0&0&8/33
\end{pmatrix},
\]

\[
\rho_{QPR}=
\begin{pmatrix}
20/33&2/11&0\\
2/11&5/33&0\\
0&0&8/33
\end{pmatrix}.
\]

They share the latest event \(R\), but

\[
\boxed{\|\rho_{PQR}-\rho_{QPR}\|_2=1/11.}
\]

A further repetition of the same instrument reads the retained difference:

\[
\boxed{p(P\mid QPR)-p(P\mid PQR)=3/44.}
\]

This is a same-object provenance result:

\[
\text{same latest event + different earlier order}
\to
\text{different current quantum state}
\to
\text{different next fixed-law response}.
\]

No added addressed reader occurs inside the candidate. The instrument itself is the repeated consumer. The instrument and actualization rule remain proposed, not inherited from the existing UQCF-GEM axioms.

## Actualized-history classical-shadow theorem

Let \(\{\mathcal I_x\}\) be any finite-dimensional quantum instrument. For conditional state \(\sigma\), define

\[
p(x\mid\sigma)=\operatorname{Tr}\mathcal I_x(\sigma),
\]

\[
T_x(\sigma)=\frac{\mathcal I_x(\sigma)}{\operatorname{Tr}\mathcal I_x(\sigma)}.
\]

A classical process with hidden-state space equal to the density-operator space reproduces the quantum outcome law exactly:

1. emit \(x\) with probability \(p(x\mid\sigma)\);
2. update the hidden state to \(T_x(\sigma)\).

Hence

\[
\boxed{
\text{every actualized outcome sequence of one fixed instrument has an exact classical hidden-state realization.}
}
\]

This does **not** say that the internal state is commuting, broadcastable, or physically classical. It says only that the outcome record alone cannot exclude an unrestricted classical hidden-state process. If later instruments are chosen only as classical functions of prior realized outcomes, include the policy and history in the hidden state; the conclusion persists.

Sequential contextuality can use one device only by employing distinguishable configurations, contexts, or functional relations against a restricted noncontextual model. Those structures are absent from the single fixed Genesis process here.

## Revised Genesis ledger

### Constructed mathematically

- a fixed basis-free same-algebra covariant instrument;
- full-rank noncommuting and nonbroadcastable records;
- entanglement-preserving conditional branches;
- order-sensitive provenance;
- a same-latest-event control;
- a later repetition of the same law that reads the history.

### Still not derived physically

- why this instrument is intrinsic;
- why one outcome actualizes;
- how its outcome is internalized without a supplied probe/register;
- inherited owner/action/access identification;
- an operational witness not reducible to an unrestricted classical hidden-state process;
- geometry, spacetime, gravity, redshift, or cosmology.

The standard dilation of an instrument introduces a probe/outcome degree of freedom. In Genesis that implementation cannot simply be supplied; a direct stochastic state-update law is itself a new physical postulate.

The remaining obligation is now:

> Derive an endogenous operation that uses the noncommuting same-object provenance in a way not completely mediated by an actualized classical history.

Candidate routes are coherent recombination, endogenous incompatible contexts, an internally derived multipartite split, or a process-level quantum-memory witness. A context chosen only as a classical function of earlier actualized events remains inside the classical-shadow theorem.

The current boundary is

\[
\boxed{
\begin{array}{c}
\text{deterministic state-only covariance}\Rightarrow\text{no first noncommuting event},\\
\text{rank-one covariant actualization}\Rightarrow\text{first event, classical history},\\
\text{unsharp covariant actualization}\Rightarrow\text{same-object quantum provenance},\\
\text{one actualized instrument}\Rightarrow\text{outcome-level classical hidden-state model}.
\end{array}
}
\]

A plausible Genesis Pin therefore needs

\[
\boxed{
\text{covariant actualization}
+
\text{retained quantum provenance}
+
\text{endogenous incompatible use or coherent recombination}.
}
\]

Only the middle ingredient is constructed here.

## Reproduce

```bash
python -m py_compile weak_ray.py verify_followup.py test_weak_ray.py
python -B verify_followup.py | cmp - followup_expected.json
pytest -q test_weak_ray.py
```

The frozen checks cover the exact \(1/9\), \(11/18\), \(1/11\), and \(3/44\) provenance quantities, Bell-branch negativity \(\sqrt3/4\), and exact factorization through the conditional hidden state.

## References

- J.-P. Pellonpää, “Quantum instruments: II. Measurement theory,” *J. Phys. A* **46**, 025303 (2013).
- T. Benoist, V. Jakšić, Y. Pautrat, and C.-A. Pillet, “On entropy production of repeated quantum measurements I,” arXiv:1607.00162.
- H. Barnum, C. M. Caves, C. A. Fuchs, R. Jozsa, and B. Schumacher, “Noncommuting mixed states cannot be broadcast,” *Phys. Rev. Lett.* **76**, 2818 (1996).
- M. Hayashi and Y. Yoshida, “Asymptotic and Non-Asymptotic Analysis for Hidden Markovian Process with Quantum Hidden System,” arXiv:1801.09158.
