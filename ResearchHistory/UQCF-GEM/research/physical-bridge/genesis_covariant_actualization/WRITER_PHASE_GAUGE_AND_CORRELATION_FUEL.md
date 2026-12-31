# Coherent-writer phase gauge and inherited-correlation consumption

**Date:** 2026-12-03 (America/Phoenix)  
**Status:** AUTHOR ANALYTICAL FOLLOW-UP; exact finite controls pass; independent review pending.  
**Project status:** native bridge **NOT_DERIVED**; physical result **Not claimed**; `scientific_breakthrough=false`; no `SUPPLIED -> DERIVED` promotion.

## 1. Question and answer

The relative-commutant result left two candidate routes for an internal provenance writer:

1. derive a canonical record-writing isometry from the branch maps themselves;
2. use pre-existing active--record correlation as finite fuel for outcome-dependent steering.

The answer is sharply divided.

1. **The labeled rank-one branch maps do not operationally fix a coherent phase frame.** Independent branch phases leave every CP operation and every classical outcome probability unchanged, while moving a fixed interference readout. The instrument determines the classical record algebra, but a phase-sensitive recombination requires implementation data beyond the branch CP maps.
2. **A positive Lüders representative is a useful canonical convention, not an operationally enforced coherent implementation.** The phase-gauged dilations remain equally minimal and realize the same actualized branches.
3. **Pre-existing correlation can support record steering, but repeated use by the exact qutrit closure consumes that resource.** For a maximally entangled active-plane pair, repeated selected closures drive concurrence and entanglement entropy monotonically to zero.

Thus neither candidate supplies a self-renewing endogenous writer. One needs a physical phase-frame selection and a mechanism that creates or regenerates active--record correlation.

## 2. Rank-one branch phase gauge

Let a labeled instrument have rank-one branches

\[
\mathcal I_i(\rho)=K_i\rho K_i^\dagger.
\]

For arbitrary phases `theta_i`, define

\[
\widetilde K_i=e^{i\theta_i}K_i.
\]

Then

\[
\boxed{
\widetilde K_i\rho\widetilde K_i^\dagger
=K_i\rho K_i^\dagger
}
\]

for every state. The individual branch CP maps, the nonselective channel, the POVM effects, and all classical outcome probabilities are unchanged.

A coherent record writer built from one representative is

\[
V_0|\psi\rangle
=\sum_iK_i|\psi\rangle\otimes|i\rangle.
\]

The phase-gauged writer is

\[
V_\theta
=\sum_ie^{i\theta_i}K_i\otimes|i\rangle
=(I\otimes D_\theta)V_0,
\]

where

\[
D_\theta=\sum_ie^{i\theta_i}|i\rangle\langle i|.
\]

For fixed branch labels and one Kraus amplitude per branch, the residual coherent gauge is `U(1)^N`. If only the unread channel is supplied, the minimal-environment gauge is larger.

The positive Lüders choice `K_i=sqrt(E_i)` selects one mathematical representative when available. It does not make the phase-gauged physical dilations distinguishable by the actualized branch maps; a new operational condition is required to say that nature realizes that section.

## 3. What the instrument fixes and what it does not

For input `rho`, the complementary pointer state is

\[
\sigma_R(\rho)_{ij}
=\operatorname{Tr}(K_i\rho K_j^\dagger).
\]

Under the branch phase gauge,

\[
\boxed{
\sigma_R\longmapsto D_\theta\sigma_RD_\theta^\dagger.
}
\]

Therefore:

- the diagonal outcome probabilities are invariant;
- the spectrum of the pointer state is invariant;
- the amount of complementary coherence is invariant up to unitary equivalence;
- a fixed phase-sensitive pointer observable need not be invariant.

The observables commuting with every diagonal phase gauge are exactly the diagonal pointer algebra. Hence

\[
\boxed{
\text{phase-gauge-invariant pointer observables cannot coherently recombine labeled branches.}
}
\]

A readout may transform together with `D_theta`, but then the phase frame of that readout is additional implementation structure. This is the same implementation-dependence encountered in coherent control of quantum channels: a reduced channel or instrument does not by itself specify every coherently controlled realization.

## 4. Exact three-outcome qutrit control

Use the coordinate-plane instrument

\[
K_i=\frac1{\sqrt2}P_i,
\]

where

\[
P_0=\operatorname{diag}(0,1,1),\quad
P_1=\operatorname{diag}(1,0,1),\quad
P_2=\operatorname{diag}(1,1,0).
\]

For the symmetric pin `rho=I/3`, the positive-representative pointer state is

\[
\sigma_R=
\begin{pmatrix}
1/3&1/6&1/6\\
1/6&1/3&1/6\\
1/6&1/6&1/3
\end{pmatrix}.
\]

Its eigenvalues are

\[
\boxed{2/3,\;1/6,\;1/6.}
\]

In the fixed Fourier basis, the probabilities are

\[
\boxed{(2/3,\;1/6,\;1/6).}
\]

Now choose

\[
D=\operatorname{diag}(1,e^{2\pi i/3},e^{4\pi i/3}).
\]

Every branch map remains exactly unchanged, and the classical probabilities stay

\[
(1/3,1/3,1/3).
\]

But the same fixed Fourier measurement gives

\[
\boxed{(1/6,\;2/3,\;1/6).}
\]

The bright mode has moved. The pointer eigenvalues remain unchanged.

A second phase choice `diag(1,-1,1)` gives

\[
\boxed{(2/9,\;7/18,\;7/18),}
\]

showing continuous implementation dependence of a fixed coherent readout.

This does not mean gauge-related full experiments disagree. If every environment observable is transformed with the dilation, predictions agree. It means the branch CP maps alone do not specify which coherent pointer observable is physically available.

## 5. Canonical-intertwiner boundary

Minimal Stinespring dilations are unique only up to an environment unitary. For the labeled rank-one instrument, fixing the outcome projectors reduces but does not eliminate this freedom: diagonal phases remain.

Covariance, minimality, repeatability, trace preservation, and the branch CP maps are all unchanged by this gauge. Therefore none of those properties alone selects a phase-sensitive writer.

The exact conclusion is

\[
\boxed{
\text{branch maps determine record capacity and classical labels, not a unique coherent phase frame.}
}
\]

The missing datum may be described as:

- a phase reference on the record complement;
- a particular microscopic writer interaction;
- a transformation matrix for coherent channel control;
- or an additional parallel-transport rule connecting branch amplitudes.

## 6. Correlation-consumption control for the actual qutrit closure

The relative-commutant route can steer a record only when active and record systems already share correlation. To test whether that inherited resource can support recurrent geometry, use the exact active-plane closure amplitude

\[
M=
\begin{pmatrix}
1/2&-1/3\\
0&2/3
\end{pmatrix}.
\]

Start with a maximally entangled state on the active rank-two carrier and a two-dimensional record factor. After `n` selected closures, the normalized joint state is proportional to

\[
(M^n\otimes I)|\Phi_2\rangle.
\]

The exact power is

\[
\boxed{
M^n=
\begin{pmatrix}
(1/2)^n&2\big((1/2)^n-(2/3)^n\big)\\
0&(2/3)^n
\end{pmatrix}.
}
\]

Let

\[
r_n=(3/4)^n.
\]

For a pure two-party rank-two state, the concurrence is

\[
C_n
=\frac{2|\det M^n|}{\|M^n\|_F^2}
=\boxed{
\frac{2r_n}{5r_n^2-8r_n+5}
}.
\]

Since

\[
\frac{d}{dr}
\frac{2r}{5r^2-8r+5}
=
\frac{10(1-r^2)}{(5r^2-8r+5)^2}>0
\]

for `0<r<1`, while `r_n` decreases with `n`, the concurrence decreases strictly.

At one closure,

\[
\boxed{C_1=24/29\approx0.827586206897.}
\]

The entanglement entropy is

\[
E_n
=H_2\!\left(
\frac{1+\sqrt{1-C_n^2}}2
\right).
\]

The exact control gives

\[
\boxed{E_1\approx0.758943458613\text{ bits},}
\]

\[
\boxed{E_{10}\approx0.002149407147\text{ bits},}
\]

and

\[
\lim_{n\to\infty}E_n=0.
\]

The selected-branch survival weight from the maximally entangled input is

\[
w_n=\frac12\|M^n\|_F^2,
\]

with

\[
\boxed{w_1=29/72\approx0.402777777778.}
\]

The reverse-oriented amplitude is the transpose of `M` and has the same singular values, so the same resource-decay conclusion holds for repeated reverse closures.

## 7. Interpretation of the correlation route

The control shows that inherited active--record entanglement can make branch selection affect the record side, but repeated geometry-generating use progressively polarizes the joint state into one Schmidt direction.

Thus

\[
\boxed{
\text{pre-existing correlation is finite fuel, not a self-renewing writer.}
}
\]

The entanglement remains nonzero at every finite repeated closure because `M` is invertible on the active plane, but it becomes arbitrarily small and the selected-path weight also decays. This is an asymptotic consumption result for one exact repeated closure path, not a theorem for every mixed orientation sequence or every possible record coupling.

## 8. Combined Genesis boundary

The two candidate routes now fail for different reasons.

### Canonical writer from branch maps

- record dimension: determined;
- classical outcome projectors: determined once labels are supplied;
- coherent phase frame: not operationally determined;
- phase-sensitive recombination: implementation dependent.

### Writer from inherited correlation

- outcome-dependent steering: possible;
- blank-record creation: absent;
- repeated use: consumes the inherited entanglement;
- self-renewal: not derived.

Therefore the strict missing mechanism is

\[
\boxed{
\text{an endogenous phase-referenced active--record coupling with resource renewal.}
}
\]

## 9. Revised next target

Two bounded questions remain.

1. **Geometry-fixed phase synchronization:** can the ordered projector geometry or Kato/Pancharatnam transport select a physical phase frame for the complementary writer, rather than merely a convenient positive Kraus convention?
2. **Correlation regeneration:** can a completed closure transfer entropy/accessibility into fresh active--record entanglement without importing a new carrier, external work source, or already correlated multiplicity?

A no-go result for both would identify writer phase reference plus correlation regeneration as irreducible Genesis postulates.

## 10. Reproduce

```bash
python -m py_compile \
  writer_gauge.py \
  verify_writer_gauge.py \
  test_writer_gauge.py

python -B verify_writer_gauge.py \
  | cmp - writer_gauge_expected.json

pytest -q test_writer_gauge.py
```

The frozen controls cover branch-map phase invariance, classical pointer invariance, phase-dependent fixed Fourier readouts, invariant pointer spectrum, exact closure-power formula, concurrence decay, entanglement decay, and survival weight.

## References

- G. Chiribella, G. M. D'Ariano, and P. Perinotti, “Realization Schemes for Quantum Instruments in Finite Dimensions,” arXiv:0810.3211.
- A. A. Abbott, J. Wechs, D. Horsman, M. Mhalla, and C. Branciard, “Communication through coherent control of quantum channels,” arXiv:1810.09826; *Quantum* 4, 333 (2020).
