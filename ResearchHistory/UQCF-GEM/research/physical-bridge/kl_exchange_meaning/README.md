# Does a meaningful distinction require an exchange-invariant consequence?

Genesis Pin · 16 December 2026 · Research draft · Physical bridge NOT_DERIVED

**A difference that survives renaming has some invariant mathematical description. It need not affect any invariant single-record response, change a local record or force an interaction.** The distinction matters for the [previous transfer test](https://github.com/proteinfoldingengine/WetLabEngine/tree/6033b70658abdc71d8c478e7d192c5597ffd64e4/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_distinction_invariance/). That test starts from an acquired local difference. The existence of distinct records does not supply that premise.

## Scope

Use the five unresolved charts of the two-leaf model. A digit 1 or 2 indicates the holder of a leaf and 3 indicates both. H exchanges the two holders and L exchanges the leaves. They act by ordinary permutation matrices. We ask what survives calling either holder or leaf first. We do not assume a physical process swaps them or that every physical state must itself be invariant. This is a particular finite symmetry, not all possible changes of phase convention.

Three definitions have different answers.

* **Different up to names.** If no element of the exchange group takes one density operator to the other, they differ in some invariant of the state. The proof below bounds its degree.
* **Different for a single exchange-invariant quantum response.** This requires unequal group averages. An invariant response is then mathematically available in the full operator algebra. It is not necessarily implemented.
* **Different consequences physically produced.** No evolution, readout, activation or participant access is entailed by either static fact. Defining physical meaning by actual distinguishability at an existing interface would already assume a responsive interface.

For general background on the distinction between reference frames and symmetry constraints see [Bartlett, Rudolph and Spekkens](https://arxiv.org/abs/quant-ph/0610030). The [eight-chart branch-invariant test](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7764140847) uses a different space and a different access condition.

## A single-record criterion

Write $G=\{I,H,L,HL\}$ and

$$
M_k(\rho)=\frac14\sum_{g\in G}(g\rho g^\dagger)^{\otimes k}.
$$

These are mathematical invariants. No actual averaging operation, random relabeling or observer is postulated. For every invariant Hermitian E, $\mathrm{Tr}(E\rho)=\mathrm{Tr}(E M_1(\rho))$. Conversely the positive spectral projector of a nonzero difference of first averages is invariant and separates the two expectations. Thus $M_1$ is the exact criterion for a possible single-record invariant probability difference. This uses linearity of probabilities in the density operator, without assuming a measurement takes place.

If the two first averages agree, any common exchange-covariant quantum channel keeps them equal, since averaging commutes with that channel. No such dynamics alone could expose the difference in an invariant single-record statistic. Conversely if both states are individually invariant, different states automatically have different first averages. They may remain exactly as they are with no new local distinction.

## An orthogonal counterexample

Use only the four single-duplicate charts in two ordered blocks (31,23) and (32,13). In each block j use the identity $P_j$ and the Pauli matrices $X_j,Y_j$ in that order, zero outside the block. Define

$$
A=P_1-P_2,\quad B=X_1-X_2,\quad C=Y_1+Y_2,\quad D=Y_1-Y_2,
\qquad K=3B+2C+2D .
$$

A and B reverse sign together under H and under L. C is even under H and odd under L. D is odd under H and even under L. Set

$$
\rho_\pm=(5P_1+3P_2\pm K)/16 .
$$

These states have trace one. Since $K^2=25P_1+9P_2$, they are positive and have mutually orthogonal supports. They agree on every chart probability and on each individual holder and leaf state. The coherences in their difference connect only charts that differ at both holders and both leaves.

Both first averages are $(P_1+P_2)/4$. But the product of their two expectation values is

$$
\langle A\rangle_\pm\langle B\rangle_\pm
=\frac14(\pm3/4)=\pm3/16.
$$

No relabeling can connect them, since both factors reverse together. Physically, the more populated pair of charts can be associated with opposite signs of coherence. The association is independent of which pair is named first. The product is nonlinear in one density operator. It cannot serve as a single-record probability. In particular $\langle AB\rangle$ is a different quantity and agrees on the two states.

The product can be represented linearly on two identically prepared copies by $A\otimes B$ under a **common** exchange. The trace distance of the two second averages is 3/16, as checked in [the replay](meaning.txt). With independent relabelings the result would instead be $M_1(\rho)\otimes M_1(\rho)$ and the distinction would disappear. No extra copy, common orientation, preparation protocol or physical access is granted to the original model by this calculation.

## Exact hierarchy for this group

Decompose a density into its invariant part and three signed parts by projecting with the four sign characters of G. Under renaming, the signs on the three nontrivial parts can change by exactly the four patterns with product +1.

1. $M_1$ gives the invariant part.
2. Projecting the two tensor factors of $M_2$ onto the same nontrivial character gives the tensor square of that part. On the real vector space of Hermitian matrices a nonzero vector is determined by its tensor square up to sign. If any part vanishes, the remaining signs can all be matched by a group element.
3. If all three survive, projecting the three factors of $M_3$ onto the three different characters recovers their tensor product. This fixes the outstanding product of signs. The remaining ambiguity is precisely a relabeling.

Thus degrees through three distinguish all different exchange orbits. Degree three is sometimes necessary. Take $(P_1+P_2)/4\pm K/20$. These states are positive with identical first and second averages. The invariant product of the B,C,D expectations is $\pm12/125$. Their global trace distance is 0.8. This mixed pair is not orthogonal.

## Sharper result for locally hidden orthogonal records

For orthogonal states on the unresolved sector agreeing on each individual leaf and holder, degrees through **two** already suffice. The [previous marginal calculation](https://github.com/proteinfoldingengine/WetLabEngine/blob/6033b70658abdc71d8c478e7d192c5597ffd64e4/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_distinction_invariance/README.md) leaves only two opposite-pair entries and their adjoints in their difference. If first averages agree, that difference has the form

$$
\Delta=xB+yY_1+zY_2
$$

with real coefficients. Orthogonality implies the sum of the two densities is $|\Delta|=aP_1+bP_2$ with $a=\sqrt{x^2+y^2}$ and $b=\sqrt{x^2+z^2}$. The states are the positive and negative parts of the difference. Their A expectations both equal $a-b$ and their B expectations are $\pm2x$. Hence a quadratic contrast exists if $x(a-b)\ne0$.

Otherwise, if x vanishes, HL negates both Y terms without changing the sum and the records are relabelings. If a=b, either y=z or y=−z. L in the former case and H in the latter negate the difference and preserve the sum. This exhausts the possibilities. The orthogonal example above proves sharpness. The [script](meaning.py) checks 728 nonzero integer triples in addition to the analytical proof.

## What remains open

Even an invariant distinction perfectly visible to a joint algebra need not become local. The [previous invariant pair](https://github.com/proteinfoldingengine/WetLabEngine/tree/6033b70658abdc71d8c478e7d192c5597ffd64e4/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_distinction_invariance/) has first-average trace distance one and equal local states. The identity preserves both facts and leaves 33 isolated. The previous lower bound on transfer applies only after a new invariant membership gap is established. A polynomial describing the state is not such a gap.

A useful next source test is whether an existing joint record already pairs two quantities with the same exchange sign in a way that survives independent renaming of its parts. One cannot silently replace an expectation of a product by a product of expectations, or supply an aligned second copy.

## Reproduction

Tested with Python 3.12 and NumPy 2.3.5 using the pinned sibling replays. The tensor computations restrict to the four supported directions. No physical history is simulated.

~~~bash
set -eo pipefail
python3 -B meaning.py | diff -u meaning.txt -
~~~
