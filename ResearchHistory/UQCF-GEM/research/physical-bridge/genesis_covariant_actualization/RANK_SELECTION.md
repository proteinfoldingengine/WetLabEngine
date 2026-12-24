# Covariant rank ambiguity and the least-pruning qutrit closure

**Date:** 2026-12-02 (America/Phoenix)  
**Status:** AUTHOR ANALYTICAL FOLLOW-UP; exact finite checks pass; independent review pending.  
**Project status:** native bridge **NOT_DERIVED**; physical result **Not claimed**; `scientific_breakthrough=false`; no `SUPPLIED -> DERIVED` promotion.

## 1. Question and answer

The higher-rank holonomy construction showed that rank-two retained subspaces in a qutrit can carry internally visible noncentral holonomy. It left the rank and ambient dimension supplied.

This note asks:

> Can the maximally symmetric Genesis state and full matrix algebra select the rank of a sharp retained-subspace event by covariance alone; and, if not, what smallest additional principle selects the qutrit rank-two case?

The answer is exact.

1. **Covariance does not select rank.** Every proper rank is a separate unitary orbit and every probability distribution over those ranks defines an equally covariant sharp-event law.
2. **Least nontrivial support loss selects corank one.** Within sharp Grassmannian/Lueders laws, maximizing retained support entropy, or equivalently minimizing average depolarizing disturbance, uniquely gives rank `d-1`.
3. **Triadic irreducible closure then forces a qutrit.** Three corank-one events have a spectator subspace of dimension at least `d-3`. If the first oriented triad is required to generate the whole observable algebra, then `d<=3`. Internally visible noncentral holonomy requires retained rank at least two, hence `d>=3`.
4. The combined candidate therefore gives the unique minimal pair

\[
\boxed{d=3,\qquad r=2.}
\]

The rank-selection and closure principles are not inherited UQCF-GEM axioms. This note identifies them as the exact extra content needed to turn the earlier qutrit construction from an example into a selected candidate.

## 2. Covariant rank-law classification

Let

\[
\mathcal P_d^*
=
\{\Pi=\Pi^2=\Pi^\dagger:\ 0<\operatorname{rank}\Pi<d\}
\]

be the proper orthogonal projectors in `M_d(C)`. Under conjugation by `U(d)`, the orbit of a projector is determined exactly by its rank. Therefore

\[
\mathcal P_d^*
=
\bigsqcup_{r=1}^{d-1}\operatorname{Gr}(r,d),
\]

where `Gr(r,d)` is the rank-`r` Grassmannian.

Each compact homogeneous orbit has one normalized invariant measure `mu_r`. Consequently every `U(d)`-invariant probability law on proper projectors has the form

\[
\boxed{
\nu
=
\sum_{r=1}^{d-1}q_r\mu_r,
\qquad
q_r\ge0,
\qquad
\sum_rq_r=1.
}
\]

### Theorem 2.1 -- rank ambiguity

For the maximally mixed Genesis state `tau=I/d`, full unitary covariance fixes the event law within each rank orbit but leaves the rank weights `q_r` arbitrary.

The invariant rank laws form a simplex of dimension

\[
\boxed{d-2.}
\]

In particular, for `d=3`, both the pure ray law `q_1=1` and the plane law `q_2=1` have exactly the same input state and symmetry group.

### Consequence

Neither the Genesis state `I/d`, the algebra `M_d`, nor covariance alone can derive whether the first sharp event retains a ray, a plane, or another proper rank. Rank is a symmetry-invariant label, so symmetry cannot remove it.

## 3. Normalized Grassmannian Lueders family

For fixed rank `r`, define the covariant sharp-event instrument density

\[
\boxed{
\mathcal G^{(r)}_{\Pi}(\rho)
=
\frac dr\,\Pi\rho\Pi,
\qquad
\Pi\in\operatorname{Gr}(r,d).
}
\]

Because

\[
\int_{\operatorname{Gr}(r,d)}\Pi\,d\mu_r(\Pi)
=
\frac rdI,
\]

this instrument is trace preserving after integration.

A mixed-rank covariant instrument is

\[
\boxed{
\mathcal G^{(q)}
=
\sum_{r=1}^{d-1}q_r\mathcal G^{(r)}.
}
\]

Every probability vector `q` is admissible. This is the instrument form of Theorem 2.1.

For `tau=I/d`, each fixed-rank outcome has uniform density and conditioned state

\[
\boxed{
\rho_{\Pi}'=\frac\Pi r.
}
\]

Its support entropy is

\[
S(\rho_{\Pi}')=\log r.
\]

## 4. Exact average channel

The rank-`r` Grassmannian second moment gives

\[
\int\Pi\rho\Pi\,d\mu_r(\Pi)
=
\frac{r(dr-1)}{d(d^2-1)}\rho
+
\frac{r(d-r)}{d(d^2-1)}\operatorname{Tr}(\rho)I.
\]

Therefore the unconditioned channel is

\[
\boxed{
\Phi_r(\rho)
=
\frac{dr-1}{d^2-1}\rho
+
\frac{d-r}{d^2-1}\operatorname{Tr}(\rho)I.
}
\]

For traceless `X`,

\[
\Phi_r(X)
=
\lambda_rX,
\qquad
\lambda_r=\frac{dr-1}{d^2-1}.
\]

The coefficient `lambda_r` is strictly increasing with rank. Thus larger retained rank is also uniquely less disturbing at the ensemble level.

For the qutrit:

\[
\Phi_1(\rho)=\frac14\rho+\frac14\operatorname{Tr}(\rho)I,
\]

\[
\Phi_2(\rho)=\frac58\rho+\frac18\operatorname{Tr}(\rho)I.
\]

Both are covariant; the second retains more of every traceless input direction.

## 5. Candidate principle: least nontrivial pruning

Define the support-entropy reduction from the maximally mixed pin as

\[
\Delta S_r
=
\log d-\log r
=
\log\frac dr.
\]

Among proper ranks `1<=r<d`, this quantity is uniquely minimized at

\[
\boxed{r=d-1.}
\]

The same rank uniquely maximizes the average-channel coefficient `lambda_r`.

This motivates the explicit candidate principle:

> **Least Nontrivial Pruning (LNP):** when a sharp actualization must occur, retain the largest proper subspace, equivalently lose exactly one quantum direction.

LNP is basis-free and selects corank-one records

\[
\Pi=I-|n\rangle\langle n|.
\]

It is not derived from standard quantum theory or the inherited Genesis axioms. It is an additional variational law, motivated by maximal retention of coherence/information subject to a real event.

## 6. Triadic no-spectator theorem

Let `k` corank-one records be

\[
\Pi_j=I-|n_j\rangle\langle n_j|,
\qquad j=1,\ldots,k,
\]

and let

\[
N=\operatorname{span}\{n_1,\ldots,n_k\}.
\]

Every `Pi_j` acts as the identity on `N^perp`. Hence every unitary supported on `N^perp` commutes with every event record. Therefore the joint commutant is nontrivial whenever `N^perp` is nonzero.

Since

\[
\dim N\le k,
\]

there is a spectator subspace of dimension at least

\[
\boxed{
\dim N^\perp\ge d-k.
}
\]

### Theorem 6.1 -- event-count bound

If `k` corank-one event records generate the full matrix algebra `M_d(C)`, then necessarily

\[
\boxed{k\ge d.}
\]

This is necessary, not sufficient: even `k>=d` can fail if the records retain additional symmetry.

### Triadic consequence

The first gauge-invariant orientation-bearing event cell is a closed triple. If three corank-one records are required to close the system irreducibly, with no spectator sector, then

\[
3\ge d.
\]

But noncentral same-carrier holonomy requires retained multiplicity

\[
r=d-1\ge2,
\]

so

\[
d\ge3.
\]

Combining both inequalities gives

\[
\boxed{d=3,\qquad r=2.}
\]

## 7. Conditional qutrit-closure theorem

Assume all four clauses:

1. the Genesis algebra is a finite full matrix algebra `M_d`;
2. first sharp events obey full unitary covariance;
3. LNP selects largest proper retained support, so `r=d-1`;
4. the first oriented closure is triadic and its three records generate the full algebra, while the closed carrier supports noncentral holonomy.

Then the unique possible dimension/rank pair is

\[
\boxed{(d,r)=(3,2).}
\]

This recovers the exact qutrit rank-two construction of `SUBSPACE_POLAR_BRIDGE.md` from explicit selection principles rather than choosing `d=3,r=2` silently.

The theorem is conditional. Clauses 3 and 4 are candidate physical principles, not established consequences of one Genesis pin.

## 8. Scientific interpretation

The result separates what symmetry does and does not accomplish.

### Derived mathematically

- ranks are the unitary orbit labels of sharp subspace events;
- covariance leaves an arbitrary rank-weight simplex;
- the normalized fixed-rank Grassmannian/Lueders law;
- the exact average depolarizing channel;
- least support loss and least ensemble disturbance both select corank one;
- `k` corank-one events leave at least `d-k` spectator dimensions;
- triadic irreducible internal holonomy conditionally forces a qutrit plane.

### Still open physically

- why actualization is sharp/projective;
- why least nontrivial pruning is the correct variational principle;
- why the first closure must be a triad rather than a larger cell;
- why closure must immediately eliminate every spectator sector;
- why the Grassmannian event law is intrinsic;
- why one outcome actualizes;
- why sequential projector multiplication is the native composition law.

## 9. Updated Genesis boundary

\[
\boxed{
\begin{array}{c}
\text{covariance alone}
\Rightarrow
\text{rank distribution free},\\[1mm]
\text{covariance + least pruning}
\Rightarrow
\text{corank-one events},\\[1mm]
\text{corank-one triad + no spectators}
\Rightarrow
 d\le3,\\[1mm]
\text{internally visible noncentral holonomy}
\Rightarrow
 d\ge3,\\[1mm]
\text{all clauses}
\Rightarrow
(d,r)=(3,2).
\end{array}
}
\]

The next question is no longer simply “why rank two?” It is:

> Can least nontrivial pruning and irreducible triadic closure be derived from a more primitive coherence/systemhood condition, or must one of them be admitted as the next physical postulate?

## 10. Reproduce

```bash
python -m py_compile rank_selection.py verify_rank_selection.py test_rank_selection.py
python -B verify_rank_selection.py | cmp - rank_selection_expected.json
pytest -q test_rank_selection.py
```

The frozen checks cover the free rank simplex, exact qutrit average channels, least-pruning selection, the internal-holonomy minimum, and the `d-3` triadic spectator bound.
