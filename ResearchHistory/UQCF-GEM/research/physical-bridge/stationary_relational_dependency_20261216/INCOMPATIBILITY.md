# Which existing relationships rule out a common quantum description?

UQCF-GEM, December 17, 2026. Exploratory mathematics pending independent scientific review.

[Starting model](OCCUPATION.md) · [Overlap threshold](THRESHOLD.md) · [All 272 cross pairs](CROSS_PROOF.md) · [Minimum local overlap](LOCAL_FIDELITY.md) · [One-state checks](incompatibility_checks.py) · [Output](incompatibility_checks.txt)

**A single mixed state can rule out every distinct commuting alternative with the same group states.** This can happen arbitrarily close to the independent state, even when the groups are separable. The 31 internal equalities alone allow both outcomes. The additional information that makes the difference is how a joint state connects sectors already identified by the two group states.

Here two descriptions are incompatible when their density operators do not commute, so no orthonormal basis makes both diagonal. They can still be legitimate alternatives in the same theory. This criterion refers to neither a measurement event nor a contradiction between physical laws.

## 1. Which structure is given?

The [group reduction](CONSISTENCY.md#1-inputs-and-result) starts with 33 binary sites, their single-site data and 31 equalities within two groups. Work on the two occupied directions of each group. Abbreviate the fixed group states by $\alpha,\beta$. In coordinates used only to display the result, $\alpha=\operatorname{diag}(b,a)$ and $\beta=\operatorname{diag}(a,b)$, with $a=8/67,\ b=59/67$ and $r=b-a$. All extensions with these two marginals are allowed.

The two marginals define an operator and two projectors on this four-dimensional support,

$$
K=\frac{\alpha\otimes I+I\otimes\beta-I}{r},\quad
P=I-K^2,\quad Q=K^2,\quad W=P-Q .
$$

The two marginal spectra are nondegenerate. P is the space in which one group is in its more probable local eigenstate and the other in its less probable one. Q is the space in which both are in their more probable eigenstates or both in their less probable ones. Equivalently K has eigenvalues $0,1,-1,0$ in order $00,01,10,11$. In the site model P covers totals zero and two, Q covers total one. No particular occupation is required for an actual state.

A useful matrix is

$$
C_\rho=P\rho Q .
$$

It contains exactly the coherences between those two sectors. Its singular values and rank are unchanged when the description is rotated consistently, including the marginal structure. Neither requires a common phase convention. The sectors require the given subsystem information or an equivalent specification of the allowed family. A lone abstract density matrix with no subsystem structure would be a different input.

## 2. A concrete example with nearly complete overlap

Let $\pi=\alpha\otimes\beta$. Use $Z=\operatorname{diag}(1,-1)$ on the left and any Hermitian X exchanging the two eigenrays on the right with unit amplitudes. The phase is arbitrary. Consider

$$
\rho_\epsilon=\pi+\epsilon Z\otimes X,\qquad
0<|\epsilon|<a\sqrt{ab}.
$$

The added terms cancel in both marginals. In the left group's two sectors the right blocks are $b\beta+\epsilon X$ and $a\beta-\epsilon X$. Their determinants are $b^2ab-\epsilon^2$ and $a^2ab-\epsilon^2$, both positive. Thus the joint state has full rank and is a mixture of product states across the two groups. Each group alone retains exactly the same state. The right coherence has opposite signs in the two left sectors. No conditioning operation is performed.

The two singular values of $C_{\rho_\epsilon}$ are both $|\epsilon|$. By section 3, **every distinct state with those same two group marginals fails to commute with this state globally and at every cross pair.** In particular the independent product is incompatible with it for every nonzero allowed $\epsilon$. With $\|\cdot\|_1$ the trace norm,

$$
\|[\pi,\rho_\epsilon]\|_1=2r|\epsilon|,\qquad
\|[\pi_{ij},(\rho_\epsilon)_{ij}]\|_1
=2g\sqrt{k}(1-2q)|\epsilon|.
$$

Here $g=i^2/1496$, $k=j^2/11033$, $q=j^2/12529$ for $1\le i\le16<j\le33$. The pair formula follows by restricting $Z\otimes X$ as in [the cross-pair proof](CROSS_PROOF.md). All coefficients are positive. There is no uniform positive strength as $\epsilon$ tends to zero. 

| States compared | Root fidelity | Cross pairs without a common basis |
|---|---:|---:|
| Product and $\rho_{0.01}$ | 0.999516461919 | 272 |
| Product and $\rho_{0.00001}$ | 0.999999999524 | 272 |
| $\rho_{0.01}$ and $\rho_{0.010001}$ | 0.99999999999494 | 272 |

The last comparison keeps one state fixed. One can choose the other arbitrarily close to it, with different coherence magnitudes that survive independent changes of phase. The numerical values illustrate a continuous proof. Root fidelity one itself requires equality. A contrasting family of distinct diagonal states in [the threshold study](THRESHOLD.md) can approach the same limit with every pair commuting.

## 3. Exact test from one state

To ask a sharper question, fix just $\rho$. Does any distinct $\sigma$ with the same two marginals admit a common eigenbasis with it? We answer separately for the full density and for the two-site reduced densities. The latter commute either on all 272 cross pairs or on none.

In the order $00,11$ for P and $01,10$ for Q write

$$
\rho=\begin{pmatrix} E&C\\ C^\dagger&O \end{pmatrix},\quad
E=\begin{pmatrix}d&z\\\bar z&d\end{pmatrix},\quad
O=\begin{pmatrix}b-d&w\\\bar w&a-d\end{pmatrix},\quad
C=\begin{pmatrix}L&M\\-\bar M&-\bar L\end{pmatrix}.
$$

The form of C follows from the vanishing off-diagonal entries of the two marginals. All tests use these coordinates only for calculation. For example $d=\operatorname{Tr}(P\rho)/2$, and $|z|,|w|$ follow from the determinants and diagonals of E and O.

### Commuting on the cross pairs

The [all-or-none theorem](CROSS_PROOF.md#3-why-one-commuting-cross-pair-implies-all-of-them-commute) says a distinct partner exists only when $C=0$ and the difference is a nonzero multiple of W. Thus z and w stay fixed. Positivity of both remaining blocks is exactly the interval

$$
|z|\le d'\le\frac{1-\sqrt{r^2+4|w|^2}}{2}.
$$

Any other point is a commuting partner at all cross pairs. The interval collapses precisely when both block determinants vanish. Consequently any nonzero C, or saturation of both determinants when $C=0$, rules out every distinct partner commuting on even one cross pair.

### Commuting globally

The full criterion is as follows. In this paragraph a partner means a distinct extension commuting with the given state globally.

| Existing relationship | When a partner exists |
|---|---|
| C has rank two | Never |
| C has rank one | The alignment and positivity tests below must both hold |
| C is zero | Always except at $d=0,\ \lvert w\rvert=\sqrt{ab}$ |

**Proof.** Write $\Delta=\sigma-\rho$. The [spin flip identity](OCCUPATION.md#2-when-do-two-alternatives-together-occupy-two-dimensions) is $J(\rho)=\rho-rK$, and likewise for $\sigma$. If they commute, so do their spin flips. Subtracting shows $[\Delta,K]=0$. Thus $\Delta$ has zero cross block, and its Q block is diagonal. The fixed marginals force

$$
\Delta=\begin{pmatrix}h I+H&0\\0&-hI\end{pmatrix},
\qquad h=d_\sigma-d_\rho,\quad H=\begin{pmatrix}0&z_\sigma-z_\rho\\\overline{z_\sigma-z_\rho}&0\end{pmatrix}.
$$

Direct multiplication shows commutation now holds exactly when $[E,H]=0$ and $(2hI+H)C=0$. These conditions together with the displayed difference are also an exact two-state test. In particular, a difference in the Q coherence w or in C already forces global incompatibility.

If C has rank two, $2hI+H=0$. Its trace forces $h=0$ and hence $\Delta=0$. Even before positivity is tested there is no distinct candidate.

If C has rank one, let B project onto the line in P orthogonal to the range of C. Both components of that line have equal modulus because $|L|=|M|\ne0$. Thus B has maximally mixed marginals. The Hermitian matrix $2hI+H$ must be $4hB$ on P since its trace is $4h$ and it vanishes on the range of C. The only candidate line is therefore

$$
\sigma=\rho+h(4B-I).
$$

It keeps both marginals. Alignment requires $[E,B]=0$, equivalently $[\rho,B]=0$, since $BC=0$. Given alignment, positivity requires
$$
-\operatorname{Tr}(B\rho)/3\le h\le\lambda_{\min}(\rho|_{B^\perp}).
$$
A partner exists exactly when this interval contains a nonzero number. This includes cases in which the restriction to the three-dimensional complement is singular.

If C vanishes and $d>0$, keep d and w fixed and replace nonzero z by zero, or zero z by $d/2$. This changes the state while preserving commutation. If $d=0$, positivity forces $z=0$. For $|w|<\sqrt{ab}$ a small positive increase of d with z still zero is possible. At equality, changing d while holding w fixed would violate positivity in O. No variation in z is possible at $d=0$ either. This proves the table.

**Consequence for a single state.** If at least one commuting partner exists, convex interpolation with it gives distinct commuting alternatives arbitrarily close to the fixed state. If none exists, any other extension, however close, is incompatible. The independent product has full rank on the inherited support, so there are always other extensions arbitrarily close to any given state. For the product itself, use two nearby diagonal completions. No size of distinction is prescribed.

## 4. What survives the loss of a phase convention?

A common change of coordinates conjugates the states and the defining projectors together. It cannot change the tests. Rephasing one alternative separately changes the comparison. If only local eigenrays are fixed, allow arbitrary independent diagonal unitaries on each group's two eigenrays. A state that has no commuting partner by section 3 still has none after any such rephasing. If two alternatives become identical upon rephasing, an additional relative phase reference would be needed to count them as intrinsically different.

For alternatives in **distinct** rephasing classes, a relative choice admitting commuting cross-pair descriptions exists exactly when both C blocks vanish and both $|z|$ and $|w|$ match between states. Indeed local phase sums and differences can align z and w independently. Only d can then differ. Conversely the all-or-none theorem requires those equal magnitudes. Unequal $|w|$ alone also forces global incompatibility. The test does not assign a phase, a privileged comparison direction or a readout.

Global and local outcomes can differ. At $d=0$ in one state and $d=a$ in the other, take both C blocks zero. Root fidelity is always $\sqrt{br}$, independent of phases as shown in the [two-sign proof](THRESHOLD.md). The following possibilities coexist at that same fidelity.

| Coherences in the first and second states | Globally commuting | Cross pairs commuting |
|---|---|---|
| Both diagonal | Yes | All 272 |
| First diagonal, second has nonzero z | Yes | None |
| First has nonzero w, second diagonal | No | None |

In particular, noncommutation at every cross pair need not certify global noncommutation. The product example in section 2 establishes a stronger result in which both forms occur together without entanglement across the groups.

## 5. Checks and limits

- [One-state checks](incompatibility_checks.py) and [output](incompatibility_checks.txt) test the examples, singular cases, the real linear map $H\mapsto[\rho,H]$ on all nine marginal-preserving Hermitian directions, and 128 general mixed states under simultaneous complex basis changes. In the full-rank C examples the map has zero kernel on those directions. The formula for C gives the universal proof.
- [Cross-pair checks](cross_checks.py) and [output](cross_checks.txt) cover 151 global comparisons at 272 site pairs each. The first run flagged a predicted nonzero commutator of size $1.13\times10^{-11}$ below a fixed $10^{-10}$ absolute threshold. The corrected check compares its norm to the strictly positive analytic value by ratio, retaining the tolerance. The normalization of the fidelity factors avoids taking square roots of spurious small local eigenvalues.
- [Threshold checks](threshold_checks.py) and [output](threshold_checks.txt) test two-sign bounds, extremal cases, general complex pairs and two numerical matches to a commuting example. [Local overlap](LOCAL_FIDELITY.md) gives the sharp site-level fidelity floor. A common positive part of two reduced states can coexist with incompatibility.
- For the root fidelity convention see [Watrous, chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf). For the two-qubit spin flip see [Wootters](https://arxiv.org/abs/quant-ph/9709029). The classification above is a derivation for the specified model. The references provide the background tools.

From this folder with Python 3.12.16 and NumPy 2.3.5 run

~~~bash
set -eo pipefail
for study in cross_checks threshold_checks incompatibility_checks
do
    python -B "$study.py" | diff -u "$study.txt" -
done
~~~

The three [parent](OCCUPATION.md) studies were also replayed. These tests check mathematical examples. They supply no new excitation, participant, shared physical reference, measurement, time order or evolution. The existence of a nonzero C in one example does not derive C from the 31 equalities. Nor does the classification require a second alternative to occur, a change of state, or physical access to the distinction. No experimental or independent scientific certification is claimed.
