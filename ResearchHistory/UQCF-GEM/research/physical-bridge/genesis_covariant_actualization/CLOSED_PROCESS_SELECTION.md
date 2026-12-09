# Closed-process symmetry, ergodicity, and the single-history no-selector boundary

**Date:** 2026-12-02 (America/Phoenix)  
**Status:** AUTHOR ANALYTICAL FOLLOW-UP; exact finite controls pass; independent review pending.  
**Project status:** native bridge **NOT_DERIVED**; physical result **Not claimed**; `scientific_breakthrough=false`; no `SUPPLIED -> DERIVED` promotion.

## 1. Question and answer

The preceding result derived:

- the primitive covariant event instrument;
- its transition kernel;
- the conditioned successor state;
- and the ancestry order of any realized history.

The remaining question was:

> Can a closed quantum process select one actual history through normalization, consistency, stationarity, ergodicity, self-consistency, or another law-level condition, without adding a hidden asymmetry or a stochastic realization postulate?

The answer is negative under symmetry.

1. A symmetry-invariant closed-process object cannot uniquely select a history unless the selected history is fixed by every symmetry of that object.
2. If the symmetry acts on all histories without a fixed history, no deterministic covariant selector exists.
3. The conclusion holds not only for a selector function, but for any equivariant consistency relation claimed to have one unique solution.
4. Normalization, marginal consistency, stationarity, mixing, ergodicity, and typicality constrain the probability law; they do not turn that law into one sample.
5. An exact qutrit instrument gives a recursively consistent, stationary, mixing, ergodic process with no symmetry-fixed history.
6. A hidden random seed is either additional Genesis data or a representation of the same stochastic realization law.

Therefore closed-process consistency does not derive single-outcome actuality. If UQCF-GEM requires one global history, **Intrinsic Single-Outcome Realization** remains irreducible at this level. If all histories are retained, the cost is branch-relative rather than globally unique event geometry.

## 2. General closed-process no-selector theorem

Let:

- `X` be a space of complete closed-process descriptions;
- `Omega` be a history space;
- `G` act on both `X` and `Omega`;
- `C subset X x Omega` be a proposed consistency relation.

Require equivariance:

\[
C(x,\omega)
\quad\Longleftrightarrow\quad
C(gx,g\omega)
\qquad
\text{for every }g\in G.
\]

### Theorem 2.1 -- invariant-process unique-history obstruction

Suppose:

1. the process object is symmetric,
   \[
   gx=x
   \quad\text{for every }g\in G;
   \]
2. exactly one history `omega_*` satisfies `C(x,omega_*)`.

Then `omega_*` must be fixed by every element of `G`:

\[
\boxed{
g\omega_*=\omega_*
\quad\text{for every }g\in G.
}
\]

### Proof

Since `C(x,omega_*)` and `gx=x`, equivariance gives

\[
C(x,g\omega_*)
\]

for every `g`. Uniqueness then forces

\[
g\omega_*=\omega_*.
\]

`□`

### Corollary 2.2 -- no deterministic covariant selector

A selector

\[
S:X\to\Omega
\]

is the special case in which

\[
C(x,\omega)
\quad\Longleftrightarrow\quad
\omega=S(x).
\]

If `x` is `G`-invariant and `Omega` contains no `G`-fixed history, no equivariant deterministic selector exists.

### Corollary 2.3 -- consistency conditions do not evade the theorem

The same obstruction applies if `C` expresses any combination of:

- normalization;
- marginal or Kolmogorov consistency;
- stationarity;
- dynamical self-consistency;
- fixed-point conditions;
- ergodicity;
- mixing;
- extremality of the process law;
- membership in a measure-one typical set.

If these conditions are themselves symmetry invariant and claim one unique history, that history must be symmetry fixed.

This theorem does not prohibit a stochastic realization. It prohibits deriving one definite history as a deterministic covariant property of the symmetric process object.

## 3. Exact finite qutrit process

The finite control uses three coordinate-plane projectors in `C^3`:

\[
P_i=I-|i\rangle\langle i|,
\qquad i=0,1,2.
\]

Define the discrete instrument branches

\[
\boxed{
\mathcal E_i(\rho)=\frac12 P_i\rho P_i.
}
\]

Because

\[
P_0+P_1+P_2=2I,
\]

the instrument is normalized:

\[
\sum_i\mathcal E_i^*(I)=I.
\]

Start from the maximally mixed pin

\[
\tau=\frac I3.
\]

Each first outcome has probability

\[
\operatorname{Tr}\mathcal E_i(\tau)=\frac13,
\]

and the conditioned state is

\[
\rho_i=\frac{P_i}{2}.
\]

The next-event transition kernel is

\[
T_{ij}
=
\operatorname{Tr}\mathcal E_j(\rho_i)
=
\begin{cases}
\frac12,&i=j,\\[1mm]
\frac14,&i\ne j.
\end{cases}
\]

Thus

\[
\boxed{
T=
\begin{pmatrix}
1/2&1/4&1/4\\
1/4&1/2&1/4\\
1/4&1/4&1/2
\end{pmatrix}.
}
\]

This is a supplied finite symmetric control, not a derivation of a preferred coordinate triple. Its role is to test whether a complete, symmetric, ergodic closed-process law can select one path.

## 4. The process is normalized, consistent, stationary, and mixing

The initial distribution is

\[
\pi=\left(\frac13,\frac13,\frac13\right),
\]

with

\[
\pi T=\pi.
\]

The eigenvalues of `T` are

\[
\boxed{1,\frac14,\frac14}.
\]

Every transition probability is positive. Hence the chain is irreducible, aperiodic, has one stationary distribution, and converges exponentially to it.

For a finite word

\[
w=(i_1,\ldots,i_n),
\]

the path probability is

\[
\mathbb P(w)
=
\frac13
\prod_{k=1}^{n-1}T_{i_k i_{k+1}}.
\]

The finite distributions satisfy exact marginal consistency:

\[
\boxed{
\mathbb P(i_1,\ldots,i_n)
=
\sum_{j=0}^2
\mathbb P(i_1,\ldots,i_n,j).
}
\]

Examples are

\[
\mathbb P(0,0,0)=\frac1{12},
\]

\[
\mathbb P(0,1,2)=\frac1{48}.
\]

Thus the process already has the standard law-level properties normally invoked for a closed stochastic history.

## 5. The complete law still has no covariantly selected history

Let the cyclic group `C_3` act by

\[
i\mapsto i+1\pmod 3
\]

on every event label. The corresponding cyclic unitary maps

\[
P_i\mapsto P_{i+1}.
\]

Both the initial state and transition law are invariant:

\[
\pi_{i+1}=\pi_i,
\qquad
T_{i+1,j+1}=T_{ij}.
\]

Therefore every word and its cyclic relabeling have equal probability.

But no nonempty history is fixed by the cyclic action. At every coordinate,

\[
i\ne i+1\pmod3.
\]

Hence neither a finite word nor an infinite trajectory is `C_3`-fixed.

Applying Theorem 2.1:

\[
\boxed{
\text{the complete symmetric path law has no deterministic covariant history selector}.
}
\]

Adding more invariant consistency conditions cannot change this conclusion. Any unique selected history would have to be fixed by the cycle, and none is.

## 6. Ergodicity is not actuality

The stationary chain is mixing, so its stationary path measure is ergodic. Ergodicity means that shift-invariant long-run properties become almost-surely definite. It does not mean that the measure is a Dirac measure on one path.

The entropy rate is

\[
\begin{aligned}
h
&=
-\left[
\frac12\log_2\frac12
+
2\left(\frac14\log_2\frac14\right)
\right]\\
&=
\boxed{\frac32\text{ bits per event}}.
\end{aligned}
\]

The exact length-`n` history entropy is

\[
\boxed{
H_n=\log_2 3+\frac32(n-1).
}
\]

Every one of the

\[
3^n
\]

length-`n` words has positive probability. For `n=4`:

\[
3^4=81
\]

histories remain possible and

\[
H_4
=
\log_2 3+\frac92
\approx6.08496250072.
\]

Thus even a unique stationary, mixing, ergodic law retains exponentially growing path uncertainty. Typicality identifies a large class of histories with expected long-run frequencies; it does not select one member of that class.

A pathwise ergodic theorem similarly begins with a probability measure on trajectories and makes almost-sure claims about paths sampled from that measure. It does not turn the measure itself into a sample.

## 7. Consistent histories comparison

The consistent-histories formalism also separates consistency of a family from selection of one realized history. Dowker and Kent gave explicit reasons that the consistency criterion alone does not recover unique standard quasiclassical inferences.

The present theorem is narrower and elementary. It concerns symmetry:

\[
\text{invariant closed-process data}
+
\text{invariant consistency rule}
\not\Rightarrow
\text{one non-invariant history}.
\]

No interpretation of the consistency functional can evade the group-fixed-point requirement without adding asymmetry, stochastic realization, or retaining all branches.

## 8. Hidden seeds and stochastic realization

A random seed `lambda` can be used to generate one trajectory:

\[
\omega=F(\mu,\lambda).
\]

This does not remove the additional content.

- If `lambda` belongs to the complete Genesis state, the original symmetric process object was incomplete.
- If it does not, it is an added variable.
- If it is distributed so that `F` has law `mu`, it is a representation of the same stochastic realization rule.

Different seed constructions can generate the same path measure. They add no new law-level predictions unless the seed has further physical structure.

Thus the predictive law may be fixed uniquely while the ontic statement

\[
\text{this history is actual}
\]

remains additional.

## 9. Ontology fork

The theorem leaves three logically distinct routes.

### Single-history route

Add:

> Exactly one history is intrinsically realized according to the derived path law.

This preserves one global event ancestry but introduces irreducible stochastic actuality.

### Hidden-asymmetry route

Enlarge the Genesis state with a selecting variable. The theory must then derive that variable and explain why the original maximally mixed state was incomplete.

### All-history route

Retain the full branching process. No single-outcome postulate is required, but geometry becomes history-relative. The theory must derive:

- what constitutes a branch record;
- why branch interference becomes negligible or inaccessible where classical geometry appears;
- and how probabilities are interpreted internally.

The present mathematics does not choose among these ontologies.

## 10. Revised Genesis boundary

The chain is now:

\[
\boxed{
\begin{array}{c}
\text{atomic, repeatable, primitive, covariant event law}\\
\Downarrow\\
\text{unique kernel on possible event histories}\\[1mm]
+ \text{closed-process consistency, stationarity, ergodicity}\\
\Downarrow\\
\text{still no unique history}\\[1mm]
+ \text{one realized sample}\\
\Downarrow\\
\text{ancestry order}\\[1mm]
+ \text{noncommuting event composition}\\
\Downarrow\\
\text{observable provenance and pre-spatial geometry}.
\end{array}
}
\]

The remaining single-history postulate cannot be replaced by a symmetric deterministic consistency condition.

The strongest current statement is:

\[
\boxed{
\text{law is derivable farther than actuality}.
}
\]

## 11. What remains open

The work does not derive:

- whether one history or all histories are ontologically fundamental;
- why one sample is actual in a single-history ontology;
- whether a hidden selecting variable exists;
- how an all-history theory obtains stable branch-relative records without a supplied environment split;
- how event ancestry becomes macroscopic causal order;
- or how projective event geometry becomes spacetime, curvature, gravity, redshift, or cosmology.

The next research fork is now explicit:

> Can branch-relative event geometry close the Genesis Pin without single-outcome actuality, or must UQCF-GEM adopt one irreducible stochastic/ontic realization principle?

## 12. Reproduce

```bash
python -m py_compile \
  closed_process_selection.py \
  verify_closed_process_selection.py \
  test_closed_process_selection.py

python -B verify_closed_process_selection.py \
  | cmp - closed_process_selection_expected.json

pytest -q test_closed_process_selection.py
```

The frozen controls cover instrument normalization, the exact transition kernel, stationarity and mixing spectrum, marginal consistency, cyclic invariance, absence of fixed histories, positive entropy rate, and the distinction between an ergodic path law and one realized path.

## References

- F. Dowker and A. Kent, “Properties of Consistent Histories,” *Physical Review Letters* **75**, 3038 (1995), arXiv:gr-qc/9409037.
- A. Barchielli and V. P. Belavkin, “Measurements continuous in time and a posteriori states in quantum mechanics,” *Journal of Physics A* **24**, 1495 (1991), arXiv:quant-ph/0512189.
- B. Kümmerer and H. Maassen, “A pathwise ergodic theorem for quantum trajectories,” arXiv:quant-ph/0406213.
