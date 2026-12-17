# What rules out zero coherence between identifiable sectors?

UQCF-GEM, December 17, 2026. Exploratory mathematics awaiting independent scientific review.

[Earlier result](INCOMPATIBILITY.md) · [General criterion](GENERAL.md) · [Spectra](SPECTRA.md) · [Individual site pairs](LOCAL_RAYS.md) · [Reproduction](#7-reproduction)

**One mismatch between the structure of a joint state and its local states rules out zero coherence.** In the two-group model the test is exact. No such mismatch is required by the 31 internal equalities alone. They admit an independent product and even examples with entanglement on every pair of sites and zero coherence between the specified sectors.

A mismatch has a precise meaning. Resolve the joint density into its distinct eigenspaces, keeping a degenerate eigenspace whole. Restrict the projector onto one of these spaces to either group by taking a partial trace. If the resulting matrix and the group's own state have no common eigenbasis, zero coherence is impossible. The test compares structures within one state. No second preparation, chosen comparison phase, physical projection, observer or time is needed.

## 1. Which information is actually supplied?

For any specified sectors, all information confined to the separate diagonal blocks leaves the block-diagonal state available. This is true for arbitrary weights, ranks and internal coherences. The [general proof](GENERAL.md) gives a test for any finite set of linear constraints. If the only input is a single abstract density, a covariantly determined finite partition of that density must itself commute with the density. The presence of identifiable subsystems changes what can be asked.

Here the inherited model supplies the elementary sites, their internal relationships and their tensor structure. After the [reduction to two logical groups](CONSISTENCY.md#1-inputs-and-result), each group has two occupied directions. We first work with arbitrary two-level marginal states A and B with nondegenerate spectra. Their rays define two sectors of the joint space. In marginal eigenbases let P project onto $00,11$ and Q onto $01,10$. Relabeling either side can exchange the two sectors without changing the zero test. The off-diagonal block is $C=P\rho Q$.

For the specific 33-site example use $A=\operatorname{diag}(b,a)$ and $B=\operatorname{diag}(a,b)$, where $a=8/67$, $b=59/67$. Thus P groups the zero and double excitations, while Q contains the single excitations. No sector weight, state purity, connectivity across the gap or distinguishability threshold is imposed. These sectors are a property of the given marginal structure. They are not universal sectors of a theory derived from information alone.

## 2. A necessary and sufficient test using a single state

Write $\rho=\sum_s\lambda_s V_s$ for its spectral resolution on the two logical supports. The $V_s$ are the projectors for distinct eigenvalues, including the zero eigenvalue when present. Define

$$
D_{A,s}=[\operatorname{Tr}_B V_s,A],\qquad
D_{B,s}=[\operatorname{Tr}_A V_s,B].
$$

The following statements are equivalent under the nondegeneracy condition.

1. $C\ne0$.
2. At least one $D_{A,s}$ or $D_{B,s}$ is nonzero.
3. At least one of $[\operatorname{Tr}_B\rho^2,A]$ and $[\operatorname{Tr}_A\rho^2,B]$ is nonzero.
4. In at least one direction, the two unnormalized local blocks defined by the other group's eigenrays do not commute.

All statements are invariant under a common change of description of the state and its subsystem algebras. The use of $\rho^2$ below is an algebraic identity. It assumes neither a value of the purity $\operatorname{Tr}\rho^2$ nor physical copies of the state.

**Proof.** In eigenbases let $A=\operatorname{diag}(1-p,p)$, $B=\operatorname{diag}(1-q,q)$ and $\delta_A=1-2p,\ \delta_B=1-2q$. Vanishing off-diagonals of the marginals fix the form

$$
\rho=\begin{pmatrix}
1-p-q+t & L & M & z\\
\bar L & q-t & w & -M\\
\bar M & \bar w & p-t & -L\\
\bar z & -\bar M & -\bar L & t
\end{pmatrix},\qquad
C=\begin{pmatrix}L&M\\-\bar M&-\bar L\end{pmatrix}.
$$

If C vanishes, $\rho$ commutes with $P-Q$. Every spectral projector has the same symmetry, since it is a polynomial in $\rho$. Both partial traces of every projector are then diagonal. If all those reductions commute with their local states, their $\lambda_s^2$-weighted sums do too. Direct multiplication gives

$$
(\operatorname{Tr}_B\rho^2)_{01}=\delta_B M,\qquad
(\operatorname{Tr}_A\rho^2)_{01}=\delta_A L.
$$

Thus the two squared-state commutators can both vanish only if $M=L=0$. The singular values of C are $|L|+|M|$ and the absolute difference between $|L|$ and $|M|$. For the trace norm the resulting identity is

$$
\boxed{\displaystyle
\|C\|_1=
\frac{\max\{\|[\operatorname{Tr}_B\rho^2,A]\|_1,\|[\operatorname{Tr}_A\rho^2,B]\|_1\}}
{|\delta_A\delta_B|}.}
$$

For the last equivalent condition let $R_i=\langle i_A|\rho|i_A\rangle$ act on B, and $S_j=\langle j_B|\rho|j_B\rangle$ act on A. They are submatrices of a single density. Since $R_0+R_1=B$ and $S_0+S_1=A$,

$$
\|[R_0,R_1]\|_1=2|\delta_B L|,\qquad
\|[S_0,S_1]\|_1=2|\delta_A M|.
$$

This proves the equivalence. In ordinary language, the information on one side separates the other side into two descriptions that cannot both use the same local eigenvectors.

If the two squared-state commutator norms differ, C has rank two. The [previous one-state theorem](INCOMPATIBILITY.md#3-exact-test-from-one-state) then rules out every distinct globally commuting alternative with those same inherited marginals. If the norms are equal and positive C has rank one, where that stronger global conclusion needs a further test.

Neither direction should be chosen in advance. A particular side's spectral-projector mismatch can cancel in its second moment. Both sides together give the exact test. If a marginal is maximally mixed it supplies no unique eigenrays and the division by the gaps fails. For instance $(I+\epsilon Z\otimes X)/4$ has two maximally mixed marginals and can have nonzero C in an externally specified computational basis despite vanishing local commutators.

## 3. One mismatch forces at least two more

On either fixed side, the commutators for the distinct spectral projectors obey

$$
\sum_s D_s=0,\qquad \sum_s\lambda_s D_s=0 .
$$

The first identity follows from resolution of the identity. The second follows from the marginal of $\rho$ commuting with itself. With just one or two nonzero terms these two equations imply that all terms vanish, since the eigenvalues are distinct. **Any mismatch requires at least three on that same side.** At least two correspond to positive eigenvalues. Counting the entire kernel once is essential when the state has deficient rank.

This is attainable with three positive eigenvalues of distinct values. Set $r=b-a$, $v=(|00\rangle+|01\rangle+|10\rangle-|11\rangle)/2$ and

$$
\rho_s=sI+r|01\rangle\langle01|+(2a-4s)|v\rangle\langle v|,
\qquad 0\le s<a/2 .
$$

It has the inherited marginals and $L=M=(2a-4s)/4$. The last two terms are positive on a plane and have distinct positive eigenvalues there because their two generating rays have inner product of magnitude $1/2$. The other two eigenvalues of $\rho_s$ coincide at s. For $s=a/4$ this is a full-rank example with exactly three mismatch projectors on each side. At $s=0$ only two positive levels remain and the third projector is the kernel.

There is no forced minimum strength. Small full-rank perturbations $\alpha\otimes\beta+\epsilon Z\otimes X$ from the [earlier example](INCOMPATIBILITY.md#2-a-concrete-example-with-nearly-complete-overlap), with $\alpha=A,\beta=B$, have arbitrarily small nonzero C. No transition is inferred.

## 4. How far the constraint reaches in the original model

On the [33 sites](LOCAL_RAYS.md) take any $i\le16<j$, with $g=i^2/1496$ and $k=j^2/11033$. Restriction to that pair gives $L'=g\sqrt k\,L$ and $M'=\sqrt g\,k M$. Neither positive scaling can create or erase a nonzero term. Each site's marginal gap is nonzero.

Consequently, a mismatch on **any one** cross pair forces nonzero C in the full description and nonzero local coherence on all 272 cross pairs. The [local proof](LOCAL_RAYS.md) shows more for these particular site weights. Every such pair then has four distinct positive eigenvalues. Every one of its four eigenvectors has a reduced state that fails to commute with the corresponding site state on at least one side. This covers 1,088 spectral rays per compatible state with nonzero C. They are linked consequences of one state. They are not independent records or interactions.

A side detected by a nonzero second moment stays detectable on that side throughout. The other side may become detectable too. The script checks a state with $t=0.04$, $w=0.01$, $M=0.003$, $z=L=0$ for which the whole-group projector mismatches are confined to one side, while every cross pair has some on both sides. Neither the side of every individual mismatch nor the rank of C must remain fixed under a restriction.

## 5. What the existing assumptions leave open

**Independent groups.** For any available marginal states the product is block diagonal in the marginal eigenbases. In the inherited model it retains the [identifiable groups](IDENTITY.md) and all 31 internal equalities. This alone refutes the claim that individual identification forces a nonzero block.

**Internal states of both sectors.** The comparison state $P\rho P+Q\rho Q$ preserves the two sector blocks and, in this model, the two full group marginals. It simply sets $L=M=0$. It proves compatibility of the retained information with zero C. The comparison does not posit physical dephasing or preservation of each possible joint invariant.

**Entangled and incompatible alternatives.** Use order $00,01,10,11$, with diagonal $(d,b-d,a-d,d)$ and $L=M=0$. Choose two states with respectively

$$
(d,z,w)=(1/67,\,1/134,\,1/4),\quad (2/67,\,1/67,\,1/5).
$$

Both are positive definite on the four-dimensional support because $|z|<d$ and $|w|^2<(a-d)(b-d)$. Their groups remain identifiable by rank-two internal pairs and rank-four cross pairs. Unequal w magnitudes imply incompatibility globally and on every cross pair by the [preceding commutation test](INCOMPATIBILITY.md). Yet C vanishes in both.

Every one of the 528 pairs is entangled in each example. For an internal pair the partial transpose has a two-by-two principal determinant $-n_i n_j<0$, where $n_i=i^2/12529$. For a cross pair the corresponding determinant is

$$
gk\big[d(1-n_i-n_j+gkd)-|w|^2\big]<0
$$

because $|w|^2>d$ in these examples. This violates the [necessary positivity condition for separability](https://arxiv.org/abs/quant-ph/9604005). The coherences z and w remain within the two respective sectors.

**Global spectra.** The [spectral classification](SPECTRA.md) shows that every allowed joint spectrum in this matched-marginal model has a zero-C realization. Even the sector weights can match in some comparisons. For $d=a/2$ let D be the diagonal state at d. The states $D+0.01 Z\otimes X$ and $D+0.01 X\otimes X$ have identical group states, global spectra and sector weights. The first gives four mismatches on the right and none on the left, while the second has none on either side. Knowing the eigenvalues can leave out how the eigenspaces relate to the groups. These are separate comparisons. No claim is made that removing C always preserves both the sector blocks and the full spectrum at once.

## 6. What this establishes for the hypothesis

The internal equalities admit zero C. An alignment failure is extra joint information relative to that starting set. The test extracts it from a single existing state whenever that state is specified. It does not assume a prescribed difference between preparations, a choice of a special ray inside a degenerate level or an independently supplied interaction. The general finite-dimensional conclusion is limited to the [separation criterion](GENERAL.md). The exact equivalence in section 2 uses two nondegenerate two-level marginals. The all-site conclusion further uses this model's restrictions.

The result distinguishes two questions. Which existing relationships would rule out a block-diagonal explanation? A single verified failure of alignment is sufficient. Why must such a failure exist under only the internal constraints? The product answers that it need not exist. None of these statements requires that information be read, acted on, lost or changed in time.

## 7. Reproduction

The [prior study](INCOMPATIBILITY.md) was checked at [1b63e42](https://github.com/proteinfoldingengine/WetLabEngine/commit/1b63e42b437b24644fd33673da53d16094b2bd9b). Its three scripts matched their stored results. The present work is exploratory. Algebra establishes the implications and finite checks test their implementation.

- [Alignment checks](alignment_checks.py) and [output](alignment_checks.txt) cover 31 group states and 8,432 reduced states for the moment formulas and changes of local basis, plus 21,760 individual spectral rays from 20 examples.
- [Block checks](block_checks.py) and [output](block_checks.txt) cover 70 states, 19,040 cross-pair reductions and the two entangled controls. These cases may overlap the other studies.
- [Spectrum checks](spectrum_checks.py) and [output](spectrum_checks.txt) cover 256 general matrices, 259 spectra with both outcomes, boundary cases and examples with fixed sector weights.

Use Python 3.12.16 and NumPy 2.3.5 in this directory.

~~~bash
set -eo pipefail
for study in alignment_checks block_checks spectrum_checks
do
    python -B "$study.py" | diff -u "$study.txt" -
done
~~~

For background see [Streltsov, Adesso and Plenio on coherence](https://arxiv.org/abs/1609.02439), [Bravyi on compatible marginals](https://arxiv.org/abs/quant-ph/0301014) and [Wootters on the spin flip](https://arxiv.org/abs/quant-ph/9709029). The model-specific claims are derived here. No experimental verification, independent certification or claim of priority is implied.
