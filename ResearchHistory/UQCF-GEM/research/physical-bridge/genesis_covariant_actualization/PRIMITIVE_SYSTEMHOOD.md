# Primitive face descent and the active qutrit systemhood quotient

**Date:** 2026-12-02 (America/Phoenix)  
**Status:** AUTHOR ANALYTICAL FOLLOW-UP; exact finite checks pass; independent review pending.  
**Project status:** native bridge **NOT_DERIVED**; physical result **Not claimed**; `scientific_breakthrough=false`; no `SUPPLIED -> DERIVED` promotion.

## 1. Question and answer

The rank-selection result found that unitary covariance alone leaves the sharp-event rank free, and that a separate least-pruning principle selects corank-one records. It also used triadic irreducible closure to recover the qutrit rank-two example.

This note asks whether those two principles can be reduced to more primitive statements about what a first quantum event and a first self-contained geometry-generating system mean.

The answer is partially positive.

1. **Least nontrivial pruning is not an independent variational law inside the sharp-event class.** If a first support-loss event is required to be indecomposable in the face lattice, its retained support is automatically a maximal proper subspace, hence corank one.
2. **The Lüders branch need not be independently postulated.** It is the unique completely positive sharp branch that has effect `P`, outputs into the retained face, and leaves every already-retained state unchanged.
3. **A two-record closed history cannot carry internal orientation.** Its direct-rotation loop is the identity, while its actualized branch amplitude `PQP` is positive and has trivial polar transport. Three distinct records are the first possible orientation-bearing closure.
4. **The qutrit need not be the whole ambient universe.** Three primitive corank-one records define an active subspace spanned by their three lost directions. Every common spectator is fixed by every event and factors out. If the first closed relation has internally visible noncentral holonomy, the active subspace must have dimension three, so the active Genesis sector is a qutrit with rank-two retained records.

Thus least pruning and triadic active closure follow from a more compact conditional package:

- exact sharp support loss;
- indecomposability of the first pruning;
- nondisturbance of what is retained;
- and identification of the first geometry-bearing system with the shortest internally visible oriented closure on its active quotient.

The still-undervived physical ingredient is **sharp actualization itself**, together with native event selection/order.

## 2. Quantum faces and sharp pruning

Let

\[
\mathsf S_d=\{\rho\in M_d(\mathbb C):\rho\ge0,\ \operatorname{Tr}\rho=1\}
\]

be the finite-dimensional quantum state space. Every orthogonal projector `P` determines the face

\[
\boxed{
\mathsf F_P=\{\rho\in\mathsf S_d:\rho=P\rho P\}.
}
\]

Finite-dimensional faces of `\mathsf S_d` are exactly of this form. Their inclusion order is the projection order:

\[
\mathsf F_P\subseteq\mathsf F_Q
\quad\Longleftrightarrow\quad
P\le Q.
\]

A sharp support-loss event selects one proper nonzero face `\mathsf F_P` from the full face `\mathsf F_I=\mathsf S_d`.

### Definition -- primitive sharp pruning

A proper sharp pruning `I\to P` is **primitive** when there is no projector `Q` satisfying

\[
P<Q<I.
\]

Equivalently, there is no exact intermediate retained face through which the event can factor.

## 3. Primitive-face theorem: corank one is forced

### Theorem 3.1

For a proper nonzero projector `P` on `\mathbb C^d`, the following are equivalent:

1. `\mathsf F_P` is a maximal proper face of `\mathsf S_d`;
2. there is no projector `Q` with `P<Q<I`;
3. `\operatorname{rank}P=d-1`;
4. the exact Lüders filter `\rho\mapsto P\rho P` cannot be factored through two strict sharp support reductions.

### Proof

If `\operatorname{rank}P\le d-2`, choose any one-dimensional subspace in `\ker P` and add it to `\operatorname{ran}P`. Its projector `Q` satisfies

\[
P<Q<I.
\]

Moreover, because `P\le Q`,

\[
P(Q\rho Q)P=P\rho P.
\]

So the pruning factors as

\[
I\longrightarrow Q\longrightarrow P.
\]

Conversely, if `\operatorname{rank}P=d-1`, there is no integer rank strictly between `d-1` and `d`, hence no strict intermediate projector. `\square`

### Consequence

Within exact sharp pruning, the earlier **Least Nontrivial Pruning** rule is a theorem once “first event” means an indecomposable support loss:

\[
\boxed{
\text{primitive exact pruning}
\Longrightarrow
\text{lose exactly one quantum direction}.
}
\]

No entropy or disturbance optimization is needed for this implication.

### Scope boundary

This theorem does not derive sharpness. The earlier unsharp covariant instruments have invertible branch operators and no proper support face, so they lie outside this theorem. Exact support loss remains a physical candidate condition.

## 4. Retention determines the Lüders branch

Let `\mathcal E` be a completely positive trace-nonincreasing event branch with Kraus operators `K_a`. Require:

1. **effect:**
   \[
   \sum_a K_a^\dagger K_a=P;
   \]
2. **retained output:** every output is supported in `P`;
3. **retained-state nondisturbance:**
   \[
   \mathcal E(\sigma)=\sigma
   \quad\text{for every density operator }\sigma=P\sigma P.
   \]

### Theorem 4.1 -- unique retained-face branch

Under these conditions,

\[
\boxed{
\mathcal E(\rho)=P\rho P.
}
\]

### Proof

The effect condition gives, for every vector `x\in\ker P`,

\[
0=\langle x,Px\rangle=\sum_a\|K_ax\|^2,
\]

so every `K_a` annihilates `\ker P` and `K_a=K_aP`. The output-support condition gives `K_a=PK_a`, hence

\[
K_a=PK_aP.
\]

Restricted to `P\mathcal H`, the branch is a trace-preserving channel that fixes every density operator. By linearity it is the identity channel on `PM_dP`. The identity channel has Choi rank one, so every restricted Kraus operator is proportional to the identity on `P\mathcal H`:

\[
K_a=c_aP,
\qquad
\sum_a|c_a|^2=1.
\]

Therefore

\[
\mathcal E(\rho)=\sum_a|c_a|^2P\rho P=P\rho P.
\]

`\square`

### Ordered histories

For an ordered event word

\[
h=(P_1,P_2,\ldots,P_n),
\]

the unnormalized branch is consequently

\[
\boxed{
\mathcal E_h(\rho)=M_h\rho M_h^\dagger,
\qquad
M_h=P_nP_{n-1}\cdots P_1.
}
\]

Thus ordered projector multiplication is not an additional rule once sharp face selection and retained-state nondisturbance are accepted.

This does **not** derive which event occurs next or the order of the word. The ordering is provenance/composition order, not primitive physical time.

## 5. Two events cannot create internal orientation

Let `P,Q` be two sharp retained records.

For the canonical direct rotations,

\[
U_{Q\to P}=U_{P\to Q}^\dagger,
\]

so the closed two-edge transport is

\[
\boxed{
U_{Q\to P}U_{P\to Q}=I.
}
\]

For the actualized Lüders word, the closed amplitude is

\[
PQP=(QP)^\dagger(QP)\ge0.
\]

Its polar unitary is therefore the identity on its surviving support. Longer alternating words in only `P,Q` reduce to positive powers of `PQP` on the initial support and remain orientation-blind.

Hence:

\[
\boxed{
\text{one record gives no relation, and two records give no oriented closed holonomy.}
}
\]

Three distinct records are the first possible closed word with nontrivial internal orientation.

## 6. Three primitive records derive an active qutrit quotient

Primitive sharp events have corank one, so write

\[
P_j=I-|n_j\rangle\langle n_j|,
\qquad j=0,1,2.
\]

Define the active loss subspace

\[
\boxed{
N=\operatorname{span}\{n_0,n_1,n_2\}.
}
\]

Every vector in `N^\perp` is fixed by every event record. Relative to

\[
\mathcal H=N\oplus N^\perp,
\]

each event decomposes as

\[
P_j=
\left(I_N-|n_j\rangle\langle n_j|\right)
\oplus I_{N^\perp}.
\]

All projector words, direct rotations, and loop holonomies therefore split as

\[
\text{active operation on }N
\quad\oplus\quad
I_{N^\perp}.
\]

The complement is an operational spectator and can be factored out without assuming that the entire ambient universe has dimension three.

Because three vectors span at most three dimensions,

\[
\dim N\le3.
\]

If `\dim N\le2`, the primitive retained records restricted to `N` have rank at most one. A closed holonomy on a one-dimensional retained carrier is scalar and cannot change the carrier density state. Therefore internally visible noncentral holonomy requires

\[
\dim N\ge3.
\]

Combining the bounds gives

\[
\boxed{
\dim N=3.
}
\]

On this active quotient each primitive retained record has rank

\[
\boxed{2.}
\]

Thus the qutrit plane is not selected as the global ambient Hilbert space. It is the unique active quotient of the first possible primitive three-event closure with internally visible noncentral holonomy.

## 7. Exact ambient-space control

Embed the earlier normals in `\mathbb C^5`:

\[
n_0=e_0,
\qquad
n_1=\frac{e_0+e_1}{\sqrt2},
\qquad
n_2=\frac{e_0+e_1+e_2}{\sqrt3}.
\]

Then:

- ambient dimension: `5`;
- active dimension `\dim N`: `3`;
- common spectator dimension: `2`;
- active retained rank: `2`;
- active generated algebra dimension: `9`, namely full `M_3`;
- ambient holonomy: active qutrit holonomy direct-summed with the identity on the two-dimensional spectator.

The active direct-rotation loop has angle

\[
\boxed{\theta=\frac\pi{12}},
\]

and the internally derived carrier return probability is

\[
\boxed{
\frac{2+\sqrt3}{4}
\approx0.933012701892.
}
\]

Its carrier-state distance is

\[
\boxed{
\sin\frac\pi{12}
\approx0.258819045103.
}
\]

The same ordered Lüders word agrees exactly with multiplication of the projector amplitudes.

## 8. Primitive Genesis closure theorem

Assume the following scoped clauses:

1. **quantum possibility space:** a finite-dimensional quantum state space;
2. **first real pruning:** the event selects a proper support face;
3. **primitive event:** that support loss is indecomposable in the face lattice;
4. **retention:** states already in the retained face are unchanged;
5. **first geometry-bearing system:** use the shortest closed event relation capable of internally visible orientation, and identify the system with its active event-generated quotient.

Then:

\[
\boxed{
\begin{array}{c}
\text{primitive pruning}
\Rightarrow
\text{corank-one retained events},\\[1mm]
\text{retained-state nondisturbance}
\Rightarrow
\text{Lüders branch and ordered projector product},\\[1mm]
\text{first oriented closure}
\Rightarrow
\text{three distinct event records},\\[1mm]
\text{three corank-one records + internal noncentrality}
\Rightarrow
\text{active }M_3\text{ sector with rank-two records}.
\end{array}
}
\]

Within this package, least pruning, triadic closure, qutrit active dimension, rank-two retention, and projector-word composition are consequences rather than independent postulates.

## 9. What remains physically open

The result does not derive:

- why a branch with exact support loss occurs at all;
- why the first support loss is primitive rather than composite;
- which corank-one face actualizes;
- how the next face is selected;
- how provenance order is internally retained without an external scheduler;
- why internal holonomy is the correct criterion for completed systemhood;
- or how the active projective event geometry becomes spacetime, curvature, gravity, redshift, or cosmology.

The unsharp covariant constructions show that covariance and actualization do not themselves force support loss. The remaining sharp boundary is therefore:

> **Can exact support-loss actualization be derived from quantum coherence and closure, or is primitive face actualization the next irreducible physical postulate?**

## 10. Reproduce

```bash
python -m py_compile primitive_systemhood.py verify_primitive_systemhood.py test_primitive_systemhood.py
python -B verify_primitive_systemhood.py | cmp - primitive_systemhood_expected.json
pytest -q test_primitive_systemhood.py
```

The frozen checks cover exact face-filter factorization, hyperplane cover rank, retained-state nondisturbance control, two-event orientation blindness, the active qutrit quotient inside `\mathbb C^5`, spectator splitting, full active algebra generation, qutrit holonomy, and exact Lüders-word composition.
