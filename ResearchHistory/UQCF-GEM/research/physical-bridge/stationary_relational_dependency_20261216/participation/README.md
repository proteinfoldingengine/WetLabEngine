# Does one shared element have to carry information on both sides?

UQCF-GEM · Revision 26 follow-up · December 17, 2026, Arizona  
Mathematical investigation. Independent scientific review pending.

[Proofs](PROOF.md) · [Controls that force information](CONTROLS.md) · [Previous conditional-information test](../sharing/README.md) · [Verification](check.py) · [Output](results.txt)

**No.** We can recover two distinct structures and their one common qubit from an unordered set of allowed states. Within that same set, all four patterns occur. The qubit can be informative on the left, on the right, on both sides or on neither. Even fixing its entire local state and the entire state of the two private systems together leaves all four possibilities.

There is a sharper result about when sharing *can* force information. Each structure may admit independence by itself. For a shared qubit and two compatible restrictions on allowed vector subspaces, they must then admit independence together. A shared three-level element can behave differently. In one compatible example the only way to be independent on either side is mutually inconsistent with the other side's rules. Both correlations then follow without assigning a state or its probabilities.

## What was tested

Use one system S in two structures AS and SB. The private parts A and B are separate factors. They need not be statistically independent. All spaces are finite dimensional over the complex numbers. We use quantum composition and the usual reduced states. No clock, evolution, preparation procedure or observation is part of the test.

An **informative link** means the reduced pair is different from the product of its individual states. Equivalently, its [quantum mutual information](https://qi.rub.de/courses/qit21/qit22.pdf#page=98) is positive. This definition includes classical correlations. It does not imply a physical response. We ask whether **every** allowed joint state has both links informative. One allowed counterexample settles necessity. The counterexample need not be reached from another state.

| Meaning of the shared element | What follows |
| --- | --- |
| Its identity and both structures are recoverable from the allowed family | All four patterns remain possible in the example below. |
| It is a qubit subject to two compatible restrictions on pair subspaces, each allowing independence | Some joint state is fully independent, regardless of the private dimensions. |
| It is a qubit subject to exact matching of local actions, with a nonscalar shared action on each side | A fully independent solution exists. A given solution has both links informative precisely when its shared marginal has rank two. |
| It has three levels and the only directions allowing independence differ between the two structures | If the two rules are jointly feasible and each has just one such direction, both links must be informative. |
| It is a qubit with additional, incompatible symmetry requirements on the pair densities | In the [specific symmetric example](CONTROLS.md), the pair states and a positive information bound follow, while multiple global states remain possible. |

Independent identifiability means we can single out each structure without naming the other or swapping their labels. Statistical independence means factorization of a density matrix. Defining a structure to require correlation in the actual state would already assert part of what is being tested.

## Identifiable structures with an uninformative common qubit

Take private dimensions two and three. The shared system is a single qubit. Allow all densities that are sums of a Hermitian operator on AS extended by the identity on B and one on SB extended by the identity on A. This is a static specification of possible states. The [algebraic reconstruction](PROOF.md) recovers the two pair algebras, their distinct private factors and their literal qubit intersection from the family itself. It uses no named comparison operator. The family remains a substantive input, as in the [earlier intrinsic test](../intrinsic/README.md).

In display coordinates let $Z=\operatorname{diag}(1,-1)$ and $D=\operatorname{diag}(1,-1,0)$. Consider the subfamily

$$
\rho_{r,t}=\frac{I+r Z_A Z_S+t Z_S D_B}{12},\qquad |r|+|t|<1 .
$$

All twelve eigenvalues are positive. Every individual marginal is maximally mixed and $\rho_{AB}=I/6$ throughout. Tracing out S erases every distinction between these examples. Tracing out B retains exactly the r dependence. Tracing out A retains exactly the t dependence.

| Left coefficient | Right coefficient | S informative about A | S informative about B |
| --- | --- | --- | --- |
| zero | zero | No | No |
| nonzero | zero | Yes | No |
| zero | nonzero | No | Yes |
| nonzero | nonzero | Yes | Yes |

The parameters exhibit possible states. No law selects them. The zero case also has a nonuniform variant $(I+v Z_S)/12$ with $0<|v|<1$. Thus maximal mixing of the global state is unnecessary. When both links are informative in the displayed family, the preceding conditional-information result applies because A and B are independent. Identifiability alone cannot supply that earlier argument's two informative links.

## Return to the 33 sites

**Original data.** The [two groups](../sharing/SITES.md) have 16 and 17 sites. Take S in the first group, A its other sites and B the second group. The product of the two logical marginals satisfies the original 31 equalities and all 272 zero cross overlaps. Then AS is informative and SB is a product, although S has full rank. All original states have the same single-site densities. A site can therefore correlate with a neighbor while conveying no information by itself about *which global member* of this family is present.

**A stronger, separate test.** Impose an equality across the gap, for example using sites 1–16 and 16–33 with site 16 in both. For each edge require $F_i/c_i=F_j/c_j$ on the support, where $F_i=|0\rangle\langle1|_i$ and every $c_i$ is nonzero. This homogeneous formulation tests what survives without any occupation requirement. The old normalization by square roots of actual occupations is undefined at the vacuum. Only the homogeneous version permits the vacuum. Joining the components also replaces the old zero cross overlaps if the actions are nonzero.

In the joined model all possible vectors are in the span of the vacuum and the normalized ray $W\propto\sum_i c_i|i\rangle$, where $|i\rangle$ has its single occupation at i. This follows because all scaled lowerings agree, their squares vanish and their vacuum outputs fix the amplitude ratios. Set $\eta_i=|c_i|^2/\sum_j|c_j|^2$. For any density in this span let t be its weight on W.

* **Within a state**, vacuum alone gives no informative pairs. For every $t>0$ in the joined model the partial transpose of every pair has a principal minor $-t^2\eta_i\eta_j<0$. The [Peres criterion](https://arxiv.org/abs/quant-ph/9604005) implies entanglement on all 528 pairs. Coherence between vacuum and W does not enter that minor.
* **Between alternatives**, every two distinct admissible densities differ at every site. In a phase convention for site i, a global matrix with diagonal $1-t,t$ and upper off-diagonal v reduces to a matrix with diagonal $1-\eta_i t,\eta_i t$ and upper off-diagonal $\sqrt{\eta_i}v$. Thus the trace distances satisfy

$$
\eta_i D_{\rm global}\ \le D_i\le\sqrt{\eta_i}D_{\rm global}.
$$

Indeed $D_i^2=\eta_i^2(\Delta t)^2+\eta_i|\Delta v|^2$. No site has to be selected to prove this. The distinguishability can be very small. There is no claim that a site can recover the global state by a physical inverse.

This separates the **capacity to distinguish alternatives** from **correlation in every admissible state**. The extra equality supplies the capacity here. It does not rule out the one state in which neither link is informative.

## Consequence for the Genesis Pin

The useful test is whether the existing rules exclude **every** compatible way for either side to remain independent, while admitting at least one joint state. Empty sets are failures of consistency. The [controls](CONTROLS.md) demonstrate two ways exclusion can arise. Neither extra structure has been derived from the original equalities. Even forced correlations give no reason for an interaction to start.

The [relative alignment test](PROOF.md#5-relative-orientation-in-the-original-lowering-model) goes further. For two connected sets of the original homogeneous lowering rules, compatibility requires their local vacuum directions to coincide. Aligning them permits the vacuum. Misaligning them leaves no joint state. The next issue is whether any independently justified structure in the model constrains the marginal densities beyond these support equations while retaining more than one joint possibility.

## Reproduction and scope

Run `python3 -B check.py > replay.txt && diff -u results.txt replay.txt` in this folder with Python 3.10+ and the standard library. Keep [symmetry.py](symmetry.py) and the sibling directories `sharing`, `necessity`, `joint`, `constraints`, `intrinsic`, `redistribution`, `persistence` and `boundary`. The script pins the prior check by digest and replays its standard-library part. The finite examples use exact rational checks, with the prior replay also using floating-point entropies. The mathematical arguments establish the general claims. The counts refer only to the specified checks. They carry no probabilistic interpretation.
