# Factorization-free history algebra and the branch-record growth boundary

**Date:** 2026-12-02 (America/Phoenix)  
**Status:** AUTHOR ANALYTICAL FOLLOW-UP; exact finite controls pass; independent review pending.  
**Project status:** native bridge **NOT_DERIVED**; physical result **Not claimed**; `scientific_breakthrough=false`; no `SUPPLIED -> DERIVED` promotion.

## 1. Question and answer

The preceding work derived a primitive covariant event instrument, showed that a realized event word carries an intrinsic ancestry order, and proved that a complete symmetric closed-process law still does not select one unique history.

This note takes the all-history branch of that ontology fork and asks:

> Can all possible event histories carry stable internal records and branch-relative quantum geometry without assuming an environment tensor factor, external observer, preferred subsystem decomposition, or single-outcome collapse?

The answer is split.

1. **Constructive:** a canonical direct-sum history algebra gives every history an exact central record and a full copy of the future system algebra. The refinement of its center generates a rooted ancestry tree without supplying graph adjacency.
2. **Minimality:** no smaller finite-dimensional algebra can carry the same number of exact stable records while preserving full future `M_d` dynamics in every branch.
3. **No fixed-factor closure:** the original factor `M_d` has trivial center, so it cannot contain more than one stable central history record. The all-history route therefore requires algebra growth or loss/coarse-graining of records.
4. **Exact noncommuting control:** a four-outcome tetrahedral qutrit instrument has 64 depth-three histories. Two equal-probability histories have different conditioned states and amplitudes, so merging their central records loses physical provenance.
5. **Boundary:** the direct-sum construction avoids a tensor-factor environment but does not arise from the original fixed algebra by itself. It identifies **Central History-Record Growth** as the next missing physical mechanism.

This is an algebraic branch-record construction, not yet physical spacetime or a derivation of branching ontology.

## 2. What counts as a stable internal branch record

Let the future active quantum system algebra be

\[
\mathcal A=M_d(\mathbb C).
\]

Suppose a finite set of histories `Omega` is to remain simultaneously available. A **perfect recursive history-record completion** is a finite-dimensional C*-algebra `B` with projections

\[
\{z_h:h\in\Omega\}
\]

satisfying:

1. **exclusive records**
   \[
   z_hz_{h'}=\delta_{hh'}z_h,
   \qquad
   \sum_hz_h=I;
   \]
2. **stability**: every `z_h` is central in `B`, so the record commutes with all future observables;
3. **full continuation**: each corner `z_h B z_h` contains a unital copy of `M_d` on which the same future event law can act.

Centrality is the algebraic expression of an exact record that can coexist with arbitrary later branch-local operations. A noncentral projector can distinguish alternatives, but it competes with some future observables and is not an autonomous classical branch label.

The original active algebra is a factor:

\[
Z(M_d)=\mathbb CI.
\]

Therefore it has no nontrivial central projection. A fixed `M_d` cannot itself hold two exact stable history labels.

This is not an environment-based claim. It follows from the center of the algebra.

## 3. Minimal branch-record completion theorem

### Theorem 3.1 -- algebra and Hilbert-space lower bounds

Let `B` be a perfect recursive history-record completion for `N=|Omega|` histories of a `d`-dimensional active system. Then

\[
\boxed{\dim_{\mathbb C}B\ge Nd^2.}
\]

In every faithful finite-dimensional Hilbert-space representation,

\[
\boxed{\dim\mathcal H_B\ge Nd.}
\]

Both bounds are attained by

\[
\boxed{B_{\min}=\bigoplus_{h\in\Omega}M_d(\mathbb C).}
\]

Its center is

\[
\boxed{Z(B_{\min})\cong\mathbb C^N.}
\]

### Proof

Because the `z_h` are mutually orthogonal central projections summing to the identity,

\[
B=\bigoplus_h z_hBz_h.
\]

Every corner contains a unital copy of `M_d`, whose complex vector-space dimension is `d^2`. Hence

\[
\dim B
=\sum_h\dim(z_hBz_h)
\ge\sum_h d^2
=Nd^2.
\]

A faithful representation of a corner containing `M_d` requires a Hilbert subspace of dimension at least `d`. Orthogonality of the central sectors makes these subspaces mutually orthogonal, giving total dimension at least `Nd`.

The direct sum of `N` copies of `M_d` realizes equality. Its minimal central projections are exactly the history labels. `square`

### Meaning

The direct-sum construction is not an arbitrary convenient encoding. It is the minimum exact algebraic cost of keeping `N` stable branch records while allowing each branch to continue with the complete future quantum system.

## 4. Canonical factorization-free history algebra

Let the finite outcome alphabet be

\[
\mathcal O=\{0,1,\ldots,k-1\}.
\]

At history depth `n`, let

\[
\Omega_n=\mathcal O^n.
\]

The canonical all-history algebra is

\[
\boxed{
\mathcal A_n
=
\bigoplus_{h\in\Omega_n}M_d(\mathbb C).
}
\]

For a quantum instrument with branch maps `E_a`, define the branch map for a word

\[
h=(a_1,\ldots,a_n)
\]

by

\[
\mathcal E_h
=
\mathcal E_{a_n}\circ\cdots\circ\mathcal E_{a_1}.
\]

The unnormalized all-history state is

\[
\boxed{
\widehat\rho_n
=
\bigoplus_{h\in\Omega_n}\mathcal E_h(\rho_0).
}
\]

Normalization of the instrument gives

\[
\operatorname{Tr}\widehat\rho_n
=
\sum_h\operatorname{Tr}\mathcal E_h(\rho_0)
=1.
\]

Let `z_h` be the identity of the `h`-th direct summand. Then

\[
\boxed{
\operatorname{Tr}(z_h\widehat\rho_n)
=
\mathbb P(h).
}
\]

Thus the center gives exact classical history records while each corner retains a quantum fiber.

No tensor-product environment is selected. The algebra is a direct sum:

\[
\text{classical center}
\quad+
\text{quantum branch fibers}.
\]

### Prefix-generated network

The centers are

\[
Z_n\cong\ell^\infty(\Omega_n).
\]

A parent history `h` has children `ha` for `a in O`. Algebraically its record refines as

\[
\boxed{
z_h\longmapsto\sum_{a\in\mathcal O}z_{ha}.}
\]

The inclusion relation between central atoms at successive levels has:

- one root;
- `k^m` nodes at depth `m`;
- one edge from `h` to each `ha`.

Therefore its Hasse diagram is the rooted `k`-ary ancestry tree. The adjacency relation is not supplied as a spatial network; it is induced by record refinement and event-word extension.

This is an event-history network, not yet physical spatial geometry.

## 5. Exponential exact-record cost

At depth `n`, the number of exact records is

\[
N_n=k^n.
\]

Theorem 3.1 gives

\[
\boxed{
\dim\mathcal H_n\ge d k^n,
\qquad
\dim\mathcal A_n\ge d^2k^n,
\qquad
\dim Z_n\ge k^n.
}
\]

The rooted tree through depth `n` has

\[
1+k+k^2+\cdots+k^{n
}
=
\frac{k^{n+1}-1}{k-1}
\]

nodes and one fewer edge.

Consequently, a fixed finite algebra cannot retain exact stable records of every indefinitely continuing history. At least one of the following must occur:

1. the algebra grows without bound;
2. histories merge;
3. older records are erased;
4. records are coarse-grained or approximate;
5. only one history remains actual;
6. branch fibers cease to retain the full future `M_d` dynamics.

Any merger reduces the center and identifies histories. If the merged histories carry distinct branch states or amplitudes, exact provenance is lost.

## 6. Exact noncommuting tetrahedral qutrit control

Choose four unit vectors forming a regular tetrahedral tight frame:

\[
\begin{aligned}
n_0&=(1,1,1)/\sqrt3,\\
n_1&=(1,-1,-1)/\sqrt3,\\
n_2&=(-1,1,-1)/\sqrt3,\\
n_3&=(-1,-1,1)/\sqrt3.
\end{aligned}
\]

Define rank-two event projectors

\[
P_a=I-|n_a\rangle\langle n_a|.
\]

They obey

\[
\sum_{a=0}^3P_a=\frac83I.
\]

Therefore

\[
\boxed{
\mathcal E_a(\rho)
=
\frac38P_a\rho P_a
}
\]

is a normalized four-outcome qutrit instrument.

From the symmetric pin

\[
\rho_0=I/3,
\]

each first outcome has probability `1/4`, and the conditioned state is `P_a/2`.

The exact transition matrix is

\[
\boxed{
T_{ab}
=
\begin{cases}
3/8,&a=b,\\
5/24,&a\ne b.
\end{cases}
}
\]

Every row sums to one.

### Depth-three completion

At depth three:

\[
|\Omega_3|=4^3=64.
\]

The exact recursive record completion has minimum dimensions

\[
\boxed{
\dim Z_3=64,
\qquad
\dim\mathcal H_3=3\cdot64=192,
\qquad
\dim\mathcal A_3=9\cdot64=576.
}
\]

The prefix tree through depth three has

\[
1+4+16+64=85
\]

nodes and

\[
84
\]

edges.

The finite branch distribution sums to one, and prefix marginalization is exact. For example,

\[
\mathbb P(0,1)=\frac5{96}
=
\sum_{a=0}^3\mathbb P(0,1,a).
\]

## 7. Merging histories loses quantum provenance

Consider the two depth-three histories

\[
h=(0,1,2),
\qquad
h'=(0,2,1).
\]

They have equal probability:

\[
\boxed{
\mathbb P(h)=\mathbb P(h')=\frac{17}{2304}.
}
\]

Their conditioned states are

\[
\rho_h=
\begin{pmatrix}
31/51&37/102&-25/102\\
37/102&13/51&-11/102\\
-25/102&-11/102&7/51
\end{pmatrix},
\]

\[
\rho_{h'}=
\begin{pmatrix}
13/51&37/102&-11/102\\
37/102&31/51&-25/102\\
-11/102&-25/102&7/51
\end{pmatrix}.
\]

Their trace distance is

\[
\boxed{
D(\rho_h,\rho_{h'})
=
\frac{\sqrt{422}}{51}
\approx0.402796834984.
}
\]

If `M_h` and `M_h'` are their cumulative Kraus amplitudes, then

\[
\boxed{
\|M_h-M_{h'}\|_2
=
\frac{\sqrt5}{24}
\approx0.0931694990625.
}
\]

Thus equal probability does not make the histories physically equivalent. Identifying their central records would discard a state contrast and an ordered-amplitude contrast.

This is the exact finite reason that record compression is not innocent in a noncommuting event geometry.

## 8. Relation to decoherent histories and instrument records

Quantum instruments naturally have a classical outcome and a conditioned quantum output. The direct-sum algebra makes that classical/quantum output structure explicit at every history depth.

Formal records in decoherent-histories work are likewise associated with mutually orthogonal record subspaces. In many treatments those records are located in a chosen environmental fragment or subsystem. The present construction instead uses a central direct-sum completion, so it does not choose a tensor-factor environment. It pays for that independence by enlarging the algebra and its center.

The construction is exact. Approximate decoherence or compressed records could reduce the growth cost, but then distinguishability and provenance become quantitative rather than exact. No approximation or coarse-graining law is derived here.

## 9. Updated Genesis boundary

The all-history route now has an exact algebraic form:

\[
\boxed{
\begin{array}{c}
\text{primitive covariant instrument}\\
\Downarrow\\
\text{branch maps and probabilities}\\[1mm]
+\ \text{direct-sum history completion}\\
\Downarrow\\
\text{exact central records + quantum fibers}\\[1mm]
+\ \text{prefix refinement}\\
\Downarrow\\
\text{rooted ancestry network}\\[1mm]
+\ \text{branch-local noncommuting products}\\
\Downarrow\\
\text{branch-relative provenance and event geometry}.
\end{array}
}
\]

But the completion introduces new central sectors. A channel acting only on the fixed factor `M_d` changes states, not the center of the observable algebra. Therefore the all-history route shifts the unresolved physical question from single-outcome realization to **history-algebra growth**.

A candidate postulate is:

> **Central History-Record Growth:** every alternative event extension becomes a new central sector carrying a full future quantum fiber, and prefix refinement supplies the ancestry relation.

This postulate is not adopted. The mathematics only identifies its exact content and minimum dimension cost.

## 10. What remains open

The work does not derive:

- why alternatives become distinct central sectors rather than remaining coherent amplitudes;
- how a fixed factor dynamically acquires a nontrivial center;
- why the direct-sum completion is physically real rather than bookkeeping;
- what limits or coarse-grains the exponential record growth;
- how branch interference becomes inaccessible without a supplied environment split;
- whether a smaller approximate record algebra suffices;
- or how the ancestry tree and branch-local holonomy become spacetime, curvature, gravity, redshift, or cosmology.

The next precise question is:

> Can the event process itself generate a nontrivial central record algebra from a fixed noncommutative factor, or does all-history Genesis require an irreducible algebra-growth/superselection postulate?

## 11. Reproduce

```bash
python -m py_compile history_algebra.py verify_history_algebra.py test_history_algebra.py
python -B verify_history_algebra.py | cmp - history_algebra_expected.json
pytest -q test_history_algebra.py
```

The frozen controls cover instrument normalization, the exact transition kernel, path normalization, prefix consistency, noncommuting order sensitivity, the direct-sum dimension lower bound, and the generated ancestry-tree counts.

## References

- J. B. Hartle, “Decoherent Histories Quantum Mechanics Starting with Records of What Happens,” arXiv:1608.04145.
- C. J. Riedel, W. H. Zurek, and M. Zwolak, “The Rise and Fall of Redundancy in Decoherence and Quantum Darwinism,” arXiv:1312.0331.
- T. Heinosaari, T. Miyadera, and M. Ziman, “An Invitation to Quantum Incompatibility,” arXiv:1511.07548. [Instrument background; the present direct-sum minimality theorem is independent.]
