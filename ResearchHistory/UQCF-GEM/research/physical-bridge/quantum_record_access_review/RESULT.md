# Conditional retained-state consumer for the covariant corank-one instrument

**Date:** 2026-12-08 (America/Phoenix)  
**Status:** frozen whole-argument review candidate; no native bridge or physical event identification claimed.  
**Source:** PR #225 commit `33710b92f7d89e6bdc73c31d49f0fe50c6010c38`, `ATOMIC_ACTUALIZATION.md` blob `3c4652da3ed31c249d96ca73e7b0deffa681f1f6`, and `atomic_actualization.py` blob `3861dcad6b21d5f29a2888603fa94bb32e6d3c2c`.

## Claim boundary

This note asks one operation-first question: **if** the source instrument is admitted and one of its outcomes actually occurs, can the resulting retained state be consumed by an already present operation without supplying the first outcome label, a copy gate, a reader, or a new measurement setting?

The answer is yes. The same instrument is such a consumer. This is a necessary mathematical state/record/consumer link inside the conditional quantum candidate. It is not a derivation that the instrument is the empirical atemporal event, not a probability law for occurrence, not a local observer query, and not a trace of the accepted P1 owner/grade record through `x -> P_XY x`.

## 1. Inherited operation and retained state

Let `d >= 2`, `r=d-1`, and let `u` be a Haar-distributed ray. Write

```
Q_u = |u><u|,       P_u = I-Q_u.
```

The frozen source derives, conditional on its primitive-actuality premises, the covariant instrument density

```
G_u(rho) = (d/r) P_u rho P_u.
```

For the maximally mixed input `rho_0=I/d`, the first outcome density is one and the normalized retained state is

```
rho_u = P_u/r.
```

The outcome label `u` is not supplied to the continuation below. The system itself remains in `rho_u`.

## 2. The same instrument consumes the retained distinction

Apply the same source instrument again. For its next outcome ray `v`, relative to Haar measure,

```
q(v|u) = (d/r) Tr(P_v rho_u)
       = d(d-2+t)/r^2,

t = |<u,v>|^2.
```

The formula follows from `Tr(P_v P_u)=d-2+t`. It is normalized because `E[t]=1/d`. It is nonconstant in `t`; therefore the retained state changes the next operation's outcome statistics. Averaging over the unobserved first ray restores the uniform next-outcome density by unitary invariance.

This is system-side input dependence. No external agent needs to know `u`, no outcome wire is passed to the second call, and the second operation is not chosen in response to the first record. The construction consequently removes a genuine premise within this candidate: once `rho_u` and the same instrument are both admitted, a separate reader/copy operation is unnecessary to obtain a later operational distinction.

It does **not** produce a classical single-shot announcement of `u`, and it does not show that an observer can query the record.

## 3. Exact one-copy access and its obstruction

For an arbitrary POVM effect `E`, the likelihood relative to its marginal is

```
d Tr(E rho_u)/Tr(E).
```

Spectrally refining a POVM cannot decrease mutual information. For a rank-one effect proportional to `|v><v|`, the likelihood ratio is

```
q_1(t) = (d/r)(1-t),
```

where `t=|<u,v>|^2` has density `r(1-t)^(r-1)`. Hence every rank-one refinement attains

```
I_acc = integral q_1(t) log q_1(t) r(1-t)^(r-1) dt
      = log(d/r) - 1/d                       nats.
```

Any complete transcript of a finite adaptive protocol acting on this single copy with an initially independent apparatus is an effective POVM, so it obeys the same bound. This statement does not cover multiple independently prepared correlated copies or an apparatus already correlated with the first event.

For `d>=3`, `Tr(rho_u rho_v)=(d-2+t)/r^2` is strictly positive. Individual retained states are therefore not perfectly distinguishable. More strongly, the average state over either member of any nontrivial positive-Haar-measure partition of rays is full rank, so no such partition is perfectly readable from one copy.

## 4. Grok Q127 challenge and disposition

Track Q v127 observes that repeated use of one instrument has a classical hidden-state simulation: use the normalized post-state as the Markov state, draw the next outcome from the instrument probability, and update to the next normalized post-state. That challenge is correct and does not contradict the result above.

The target here is not a contextuality, nonclassicality, or Genesis-Pin witness. It is an existing-operation consumer of a retained distinction. Classical simulability downgrades no part of that scoped statement: the Markov simulation itself requires the post-state as the memory variable and reproduces the dependence being claimed. Conversely, this construction earns no specifically quantum physical prediction merely from `q(v|u)`.

The entanglement-assisted occurrence/idle benchmark reported separately is excluded from this positive claim. It supplies a reference, correlations, and a read across a cut; Q127 correctly notes that those are not inherited by the present bridge.

## 5. Exact progress classification

### Newly established necessary mathematics, conditional on the source package

- The realized corank-one branch leaves `rho_u=P_u/r` on the same carrier.
- The same covariant instrument is an existing consumer of that state.
- The next conditional density is nonconstant without passing the first outcome label or selecting a record-dependent operation.
- One-copy accessible information is positive but bounded, and perfect positive-measure partition readout is impossible.

### Not established

- **Physical identification:** actual atemporal measurement/pruning occurrence does not identify the empirical event with this CP instrument or any arbitrary mathematical map.
- **P1 correspondence:** no source-backed map sends an accepted P1 retained owner/grade record through `x -> P_XY x` to the ray `u`, the state `rho_u`, or this instrument's operand on the same provenance-bound object.
- **Native occurrence:** neither application, realization, nor the probability that an application occurs is derived.
- **Receiver/query:** a local receiver, observer access, PN/Bl/Side, V655, a tensor split, a comparison wire, or a READS graph is not earned.
- **Quantum witness:** the repeated single-instrument statistics are classically simulable, as Q127 shows.

The first unsupported correspondence is therefore explicit:

```
empirical/P1 provenance-bound event and retained source record
    -> this corank-one CP branch, its ray u, and retained state rho_u.
```

Until that arrow is sourced, this result is conditional necessary mathematics and not a native-acquisition closure. Path B remains closed; broad C3/C4-C6 and physical origin remain open.
