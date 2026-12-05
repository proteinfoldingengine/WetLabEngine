# Minimal instrument-record dilation, complementary provenance, and the record/recombination boundary

**Date:** 2026-12-03 (America/Phoenix)  
**Status:** AUTHOR ANALYTICAL FOLLOW-UP; exact finite controls pass; independent review pending.  
**Project status:** native bridge **NOT_DERIVED**; physical result **Not claimed**; `scientific_breakthrough=false`; no `SUPPLIED -> DERIVED` promotion.

## 1. Question and answer

The preceding work established two facts:

1. the complete subnormalized closure state can be mathematically predictive and even history-complete;
2. a normalized realized branch cannot read the overall scale carrying that history code by branch-local completely positive operations.

This note asks whether the primitive event law can itself supply an exact orthogonal outcome record, and whether the same record can remain available for coherent recombination.

The answer is split.

1. **A finite instrument canonically determines a minimal dilation and record space.** For the exact three-outcome qutrit control, the minimal record dimension is three.
2. **The record lives in the complementary/dilation algebra, not in the original qutrit factor.** Keeping a full future qutrit in every outcome sector requires Hilbert dimension nine.
3. **Before classicalization, the record space contains measurable branch coherence.** For the symmetric pin, a Fourier readout gives probabilities `(2/3,1/6,1/6)` rather than the classical `(1/3,1/3,1/3)`.
4. **Exact record descent erases that interference.** Restricting the pointer to its diagonal algebra removes the off-diagonal branch coherence.
5. **Any operation preserving every exact record projector cannot recombine the alternatives.** A Fourier recombination necessarily fails to commute with the record projectors.
6. **The symmetric control is orientation-blind.** It detects coherent overlap but does not distinguish a cyclic orientation.

Thus the instrument derives the **minimal form and size** of a possible record register, but not the physical existence of the enlarged algebra or a native rule deciding when to preserve versus recombine the record.

## 2. Exact three-outcome qutrit instrument

Let

\[
P_0=\operatorname{diag}(0,1,1),\qquad
P_1=\operatorname{diag}(1,0,1),\qquad
P_2=\operatorname{diag}(1,1,0).
\]

Define

\[
\boxed{
K_i=\frac1{\sqrt2}P_i.
}
\]

Because

\[
P_0+P_1+P_2=2I,
\]

one has

\[
\sum_iK_i^\dagger K_i=I.
\]

Therefore the three maps

\[
\mathcal I_i(\rho)=K_i\rho K_i^\dagger
\]

form a normalized instrument.

The nonselective system channel is

\[
\Phi(\rho)=\sum_iK_i\rho K_i^\dagger.
\]

It preserves every population and halves every off-diagonal coherence:

\[
\boxed{
\Phi(\rho)_{aa}=\rho_{aa},
\qquad
\Phi(\rho)_{ab}=\frac12\rho_{ab}\quad(a\ne b).
}
\]

## 3. Minimal coherent dilation

Define

\[
\boxed{
V|\psi\rangle
=\sum_{i=0}^{2}K_i|\psi\rangle\otimes|i\rangle.
}
\]

Then

\[
V^\dagger V=I,
\]

so `V` is an isometry from `C^3` into

\[
\mathbb C^3\otimes\mathbb C^3.
\]

The three Kraus operators are linearly independent. Hence the Choi/Kraus rank of the nonselective channel is three, and a minimal Stinespring realization needs a three-dimensional complementary space.

The standard finite-dimensional instrument-dilation theorem similarly represents an instrument by an isometry into system plus ancilla followed by a POVM/PVM on the ancilla. Minimal instrument dilations are unique up to the usual unitary equivalence on the dilation space.

For this control, the record projectors are

\[
Q_i=I\otimes|i\rangle\langle i|.
\]

They are mutually orthogonal and exactly distinguishable.

This supplies a precise positive statement:

\[
\boxed{
\text{given the instrument, the smallest orthogonal record space has dimension three.}
}
\]

But it does not imply that the original qutrit generated that space. The dilation has enlarged the physical algebra.

## 4. Provenance is carried by the complementary state

For input state `rho`, the reduced record state is

\[
\sigma_R(\rho)_{ij}
=\operatorname{Tr}(K_i\rho K_j^\dagger).
\]

For the symmetric pin

\[
\tau=I/3,
\]

this is

\[
\boxed{
\sigma_R(\tau)
=
\begin{pmatrix}
1/3&1/6&1/6\\
1/6&1/3&1/6\\
1/6&1/6&1/3
\end{pmatrix}.
}
\]

Its eigenvalues are

\[
\boxed{
2/3,\quad1/6,\quad1/6.
}
\]

The diagonal entries are the three uniform event probabilities. The off-diagonal entries are coherent overlaps between the branch amplitudes.

Thus the dilation separates two outputs:

- the system channel `Phi(rho)`;
- the complementary record state `sigma_R(rho)`.

The provenance information that was inaccessible from one normalized system branch now resides in the complementary output.

## 5. Exact interference witness

Let `F_3` be the discrete Fourier matrix,

\[
(F_3)_{jk}=\frac1{\sqrt3}\omega^{jk},
\qquad
\omega=e^{2\pi i/3}.
\]

Measuring the coherent record state in the Fourier basis gives

\[
\boxed{
(2/3,\;1/6,\;1/6).
}
\]

Now dephase the record in the outcome basis:

\[
\Delta_R(\sigma)
=\sum_i|i\rangle\langle i|\sigma|i\rangle\langle i|.
\]

For the same input,

\[
\Delta_R(\sigma_R)=I/3.
\]

The Fourier probabilities become

\[
\boxed{
(1/3,\;1/3,\;1/3).
}
\]

The uniform Fourier mode therefore carries an exact coherent-history witness

\[
\boxed{
2/3-1/3=1/3.
}
\]

This is not a hidden branch weight readout for a single actualized outcome. It is an interference observable available only while the alternative outcome amplitudes remain coherent in the dilation space.

## 6. Exact classical record algebra and capacity

The full dilation algebra is

\[
M_3\otimes M_3\cong M_9,
\]

with algebra dimension

\[
81
\]

and scalar center.

To make the outcome label an exact persistent classical record while retaining a full qutrit future in each outcome sector, the accessible algebra must descend to

\[
\boxed{
M_3\otimes D_3
\cong
M_3\oplus M_3\oplus M_3,
}
\]

where `D_3` is the diagonal record algebra.

Its dimensions are

\[
\boxed{
\dim\mathcal H=9,
\qquad
\dim\mathcal A=27,
\qquad
\dim Z(\mathcal A)=3.
}
\]

This saturates the earlier direct-sum capacity bound: three exact records, each retaining a full qutrit fiber, need at least `3 x 3 = 9` Hilbert dimensions.

Therefore an exact orthogonal record is possible, but not inside the original three-dimensional carrier while also preserving a complete future qutrit.

## 7. Record-preservation versus recombination theorem

Let `U_R` be a unitary acting on the record space. Suppose it preserves every outcome projector:

\[
[U_R,|i\rangle\langle i|]=0
\qquad\text{for all }i.
\]

Then `U_R` is diagonal in the record basis. It cannot mix distinct outcome sectors and therefore cannot coherently recombine them.

Conversely, the Fourier operation mixes every record sector. In the exact control,

\[
\max_i\|[F_3,|i\rangle\langle i|]\|_2
=\frac2{\sqrt3}
\approx1.154700538379.
\]

Thus:

\[
\boxed{
\text{exact persistent outcome record}
\Longrightarrow
\text{no record-preserving coherent recombination}.
}
\]

A recombination can be performed only before exact record descent, or by deliberately acting outside the classical record algebra and thereby changing/erasing the record.

## 8. Symmetry and orientation limitation

The symmetric pointer state is invariant under every permutation of the three outcome labels. In particular, reversing the label cycle leaves it unchanged.

Its Fourier spectrum contains one distinguished uniform mode and a degenerate two-dimensional orthogonal subspace:

\[
2/3,\quad1/6,\quad1/6.
\]

Therefore the interference witness detects coherent branch overlap but carries no cyclic orientation.

This finite control does not reproduce the oriented noncommuting qutrit holonomy. An orientation-sensitive record would require additional phase structure, a noncommuting outcome family, or an already ordered triad.

## 9. Derived versus supplied

### Derived from the supplied instrument

- the minimal record-space dimension `3`;
- the isometry `V` up to dilation equivalence;
- the orthogonal outcome projectors;
- the complementary record state;
- the exact interference witness;
- the minimum nine-dimensional system-plus-record capacity.

### Still supplied or unresolved

- the physical existence of the enlarged system-plus-record algebra;
- why that complementary degree of freedom is part of the closed Genesis system;
- whether the record is dephased or retained coherently;
- what triggers a Fourier/recombination operation;
- any cyclic orientation of the outcome labels;
- and how the resulting record causes a later native geometry operation.

The instrument determines the **minimal architecture of a record**, but the architecture is not generated inside the original factor.

## 10. Genesis conclusion

The orthogonal-record route has a canonical standard solution:

\[
\boxed{
\text{instrument}
\longrightarrow
\text{minimal Stinespring record complement}
\longrightarrow
\text{orthogonal outcome labels}.
}
\]

But the strict Genesis question remains:

\[
\boxed{
\text{why does the required complementary algebra exist and become internally operative?}
}
\]

The coherent-history route also has a bounded positive result:

\[
\boxed{
\text{undephased record complement}
\longrightarrow
\text{interference witness}.
}
\]

Yet exact record centrality and coherent recombination cannot coexist in the same accessible record algebra.

The next target is therefore not to rediscover measurement dilation. It is to determine whether the event-generated algebra can **endogenously enlarge into its minimal record complement**, or whether such algebra growth is the next irreducible Genesis postulate.

## 11. Reproduce

```bash
python -m py_compile \
  record_dilation.py \
  verify_record_dilation.py \
  test_record_dilation.py

python -B verify_record_dilation.py \
  | cmp - record_dilation_expected.json

pytest -q test_record_dilation.py
```

The frozen controls cover instrument normalization, isometry, minimal Kraus rank, exact complementary state, Fourier interference, dephasing loss, system-channel action, record-preserving-operation obstruction, capacity dimensions, and orientation blindness.

## References

- G. Chiribella, G. M. D’Ariano, and P. Perinotti, “Realization Schemes for Quantum Instruments in Finite Dimensions,” arXiv:0810.3211.
- J.-P. Pellonpää and M. Tukiainen, “Minimal Normal Measurement Models of Quantum Instruments,” arXiv:1509.08886.
- A. Barchielli and V. P. Belavkin, “Measurements continuous in time and a posteriori states in quantum mechanics,” arXiv:quant-ph/0512189.
