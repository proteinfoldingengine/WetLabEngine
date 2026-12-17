# Which relational distinctions survive a change of representation?

UQCF-GEM · Revision 26 mathematical follow-up · December 16, 2026, Arizona  
Exploratory derivation and exact checks. Independent scientific review pending.

[Previous redistribution result](../redistribution/README.md) · [33-site controls](../persistence/README.md) · [Channel proof](CHANNEL.md) · [Reproduction code](check.py) · [Output](results.txt)

**The 33-site family determines one independent linear response that respects every symmetry of the family.** Its value is the probability weight outside the span of the family's pure states. Its largest possible change is $16/67$. The 31 comparisons in the preceding tests can all become sensitive to precisely this one quantity. A pair with the largest possible global trace distance gives identical values. The quantity has a precise scope and cannot account for every distinction.

The necessary input is the **set of physically admissible alternatives**. A single global state and a requirement of reversibility do not supply that set. The intrinsic construction needs no clock, observer or prescribed operator. Physical implementation and initiation remain open.

## 1. What can be intrinsic?

Take finite-dimensional complex quantum theory as given. Use one common isometry on all alternatives as the closed quantum preservation condition. This includes a change of basis and embedding into a space with unused dimensions. A map from one configuration to another is a mathematical comparison here.

**One density operator.** A scalar unchanged by every unitary and by adding or removing unoccupied dimensions can depend only on the unordered positive eigenvalues. Indeed, diagonalize on the occupied support. Equal positive spectra give identical diagonal representatives, and every function of that spectrum has the required invariance. Entropy and purity are examples. Every pure state has spectrum {1}. The spectrum alone cannot specify a physical split or a correlation across it. Within a degenerate eigenspace a uniquely selected covariant observable must be scalar, since arbitrary rotations there preserve the input.

The previous dimension $D(D-r)$ counts operators vanishing on the support of a rank-r density in D dimensions. The count becomes zero on compression to the occupied support. It cannot serve as the requested intrinsic amount.

**An unordered family.** Let $\mathcal F$ be the entire allowed set. Use its joint occupied space $S$, and define

$$
V=\operatorname{span}_{\mathbb R}\{\rho-\sigma:\rho,\sigma\in\mathcal F\},\qquad
C=\dim_{\mathbb R} V .
$$

The common isometry acts injectively on V, preserving C. Empty directions contribute nothing. A Hermitian comparison E can vary in expectation exactly when its compression to S is outside $V^\perp$ for the trace inner product. This classifies all potential linear responses without choosing a preferred comparison. C counts real directions, not bits or perfectly distinguishable states.

For an equality $T\sqrt{\rho}=0$, use its nonnegative residual $\operatorname{Tr}(\rho T^\dagger T)$. If it vanishes for a state of full rank on S, it vanishes for every member. The equality may be essential in defining which states are allowed. Its truth then cannot label alternatives inside that set. The actions on either side of the equality can still carry information.

**A stricter question.** Which single, fixed outcome probabilities can the unordered family itself identify without singling out an orientation? A candidate is a quantum effect $0\le E\le I_S$. Require its response $f_E(\rho)=\operatorname{Tr}(E\rho)$ to be the same at $\rho$ and $W\rho W^\dagger$ for every unitary W mapping the entire family onto itself. Define

$$
R(\mathcal F)=\max_{E\ \mathrm{with\ invariant\ response}}
\left(\max_{\rho\in\mathcal F} f_E(\rho)-\min_{\rho\in\mathcal F} f_E(\rho)\right)
$$

for compact families. Common isometries preserve this number because the occupied spaces, symmetry groups and effects correspond under conjugation. This is a dimensionless probability contrast. The criterion concerns one outcome with a fixed meaning. It excludes permuting the outcome labels, nonlinear functions, multiple copies and comparisons with another supplied record. It defines one conservative way of testing what can be identified intrinsically. It is not a postulate that every physical interaction obeys this restriction.

## 2. Recover the comparison from the family

Use the [earlier two-group reduction](https://github.com/proteinfoldingengine/WetLabEngine/blob/17160b03033a338d2514d3830bb7d3c29e50a033/ResearchHistory/UQCF-GEM/research/physical-bridge/stationary_relational_dependency_20261216/PRESERVATION.md). The 31 given internal equalities split 33 sites into groups of 16 and 17. In the ordinary bit model each group has its vacuum and one normalized single-occupation ray with amplitudes proportional to the site indices. With the specified diagonal site data, use every joint density with the two full logical marginals

$$
\alpha=\operatorname{diag}(b,a),\qquad\beta=\operatorname{diag}(a,b),
\qquad a=8/67,\quad b=59/67 .
$$

This family is a model input. The occupations, the quantum composition rule and the inclusion of all compatible mixed states are substantive assumptions. No particular pair or probability distribution over the family is selected.

In coordinates $00,01,10,11$ the diagonal of every member is $(d,b-d,a-d,d)$ with $0\le d\le a$. All these diagonals are attained. The product $\pi=\alpha\otimes\beta$ at $d=ab$ is full rank. Perturbations with both partial traces zero are exactly the real span of the nine products of two traceless Pauli matrices. Small perturbations in either sign around $\pi$ are allowed. Thus $C=9$.

**Construction without the group labels.** Starting with the unordered family alone, find the span M of the supports of its minimum-rank members. Form the orthogonal projector

$$
P=\Pi_S-\Pi_M,\qquad p(\rho)=\operatorname{Tr}(P\rho).
$$

Every symmetry of the family preserves both subspaces. A common isometry carries the construction to the new family and gives exactly the same p for each corresponding state. The construction discards dimensions that are empty for the entire family. The space $S\ominus M$ is occupied by some members, even though none of the minimum-rank members occupy it.

To evaluate P in this example, a pure member with coefficient matrix B obeys $\alpha B=B\beta^{\mathsf T}$ by associativity of $BB^\dagger B$. Since $a\ne b$, the only possible entries are 01 and 10. The pure members are exactly

$$
\sqrt b\,|01\rangle+e^{\mathrm i\theta}\sqrt a\,|10\rangle .
$$

Their span has dimension two. Consequently $P=\operatorname{diag}(1,0,0,1)$ and $p=2d$. The states with $p=0$ are precisely the convex hull of the pure members. Positivity restricts their support to M, where the off-diagonal entry ranges over the disk of radius $\sqrt{ab}$. The pure members give its boundary. In the original occupation coordinates p equals the probability of zero or two occupations. Since the mean occupation is one, p also equals the variance of total occupation. No occupation operator enters the construction of P.

## 3. Why exactly one linear response survives

Independent phase rotations of the two logical groups preserve the family. For any invariant response, averaging E over just the two independent local sign reversals and their product leaves that response unchanged and removes every off-diagonal entry. This is a proof by symmetry. No physical averaging is required. For diagonal entries $e_{00},e_{01},e_{10},e_{11}$ the result is

$$
f_E(\rho)=b e_{01}+a e_{10}+d(e_{00}-e_{01}-e_{10}+e_{11}).
$$

Thus every invariant response is affine in p. Since P is intrinsic and p varies, the dimension modulo constants is exactly one. The four entries lie in $[0,1]$, giving a maximum range $2a=16/67$. Equality requires the entries of P or its complement. Positivity of E and $I-E$ then forces all off-diagonal entries to vanish. The maximizing effect is unique up to exchange of the two outcomes on S. This says nothing about uniqueness of a physical device.

| Quantity in the 33-site family | Exact result |
| --- | ---: |
| Real directions in which admissible states can differ | 9 |
| Independent invariant linear responses modulo constants | 1 |
| Range of the intrinsic probability p | $[0,16/67]$ |
| p at the independent product | $944/4489$ |
| p at both maximally separated pure alternatives | 0 |
| Trace distance between those alternatives | $2\sqrt{472}/67$ |

**A necessary negative control.** The opposite signs in the displayed pure family at a common phase are exchanged by one local sign reversal. Both give $p=0$, even though their trace distance is about 0.648524, the [maximum for these marginals](https://github.com/proteinfoldingengine/WetLabEngine/blob/17160b03033a338d2514d3830bb7d3c29e50a033/ResearchHistory/UQCF-GEM/research/physical-bridge/stationary_relational_dependency_20261216/PRESERVATION.md#3-what-if-a-distinction-invisible-within-either-group-has-to-be-preserved). A relationship between the two states can specify their separation. No family-invariant scalar evaluated separately on each can tell which sign is present.

**No universal positive lower bound.** Replace either full-rank marginal by $I/2$. All local rotations on that side now preserve the family. Averaging a fixed invariant response over the four Pauli conjugations on that side reduces it to an operator on the other side alone, with constant mean. Now $C=9$ and $R=0$. Exact symmetry matters. Near degeneracy, a mathematical choice of direction does not guarantee a stable physical reference.

### Holding cross-group overlaps fixed

The full family fixes the two marginals. It allows variation of the cross-group lowering overlaps. The earlier independent example had zero values for these overlaps. What if **all 272 zeros** are imposed?

On the four logical rays, a left and a right lowering have overlapping outputs only on the two singleton inputs, which they send to vacuum. Thus every cross expectation is a nonzero multiple of the same complex entry $\rho_{01,10}$ or its conjugate. Fixing them all to zero removes two real directions and leaves $C=7$. The full-rank product is still an interior point relative to these linear conditions.

This removes every pure member. The rank-two state at $d=0$ spans the 01,10 sector. At $d=a$ either sign of the coherence $\rho_{00,11}=\pm a$ gives another rank-two state. Together these supports span S. The minimum-rank construction now returns zero, which shows why a single formula should be checked against changes of premise.

There is a second construction, valid for **both** families. Find the point H of least Hilbert–Schmidt norm in the affine hull of the family. Every admissible diagonal is realized with zero off-diagonal entries. The affine hull extends the diagonal line to all real d. Minimizing $2d^2+(b-d)^2+(a-d)^2$ gives $d=1/4$. Hence

$$
H-I_S/4=\operatorname{diag}(0,(b-a)/2,(a-b)/2,0).
$$

H is an auxiliary geometric point outside the physical set. Its definition needs no selected observable. The kernel projector of the displayed difference is exactly P. This proves that the restricted family still singles out P. Sign rotations, the endpoint diagonals and the uniqueness proof remain valid, so $R=16/67$ again. If one additionally freezes the full joint occupation distribution, d itself is fixed and this signal disappears.

## 4. What happened to the 31 equalities?

Return to the [two previous diagonal controls](../persistence/README.md). Let U be either control or the identity, and use the same 33 lowering operators $F_i$ as in the corresponding test. Let $K_U$ consist of all combinations $T=\sum_i c_i F_i$ that annihilate the span of the minimum-rank members of the output family. This selects no individual pair. The lowering space is inherited for this test only.

That span is $UM$. Each of its two singleton rays maps under the lowerings to vacuum, giving two independent linear conditions on the coefficients. Hence $\dim_{\mathbb C}K_U=31$. All lowerings annihilate vacuum as well. Of the four input rays only the double ray can contribute. Even for coherent mixed states, the exact identity is

$$
\operatorname{Tr}(T^\dagger T\,U\rho U^\dagger)
=\frac{p(\rho)}2\left\|TU|11\rangle\right\|^2,\qquad T\in K_U.
$$

Initially every such T also annihilates the double ray. After either complete control the stacked lowering rank is 33. A nonzero T in $K_U$ killing the double ray would contradict that rank. Therefore **every** nonzero member of this 31-dimensional space has a strictly positive coefficient after either control. For any such T the residual divided by its maximum over the family equals $p/(2a)$. This is a normalized mathematical response, with no assumed actual readout.

| Within the inherited lowering space | Initial | After either complete control |
| --- | ---: | ---: |
| Independent combinations vanishing on the pure span | 31 | 31 |
| Rank of their actions on the double ray | 0 | 31 |
| Independent scalar response functions from their squared norms | 0 | 1 |

The previous corrected combinations involving occupancy conditions still vanish on the entire transported support. Their residuals remain zero for every alternative. The 31 comparisons above test the uncorrected lowering space and are defined afresh from the pure span at each end. They need not be the identical coefficient vectors across the two descriptions. The two controls preserve total occupation, so here even the original fixed even-occupation probability agrees with p on both sides. For general isometries only the family-based construction is guaranteed.

**Keeping the coefficients fixed as well.** The intersection $K_I\cap K_U$ has dimension 30 for the full matched control and 29 for the quadratic control. Each group contributes one vacuum-output equation initially and a second independent one if its singleton phases cease to be constant within the group. In the matched case each left site is matched, while one of the 17 right sites is unmatched. Only the right group contributes a new equation. In the quadratic case both groups have nonconstant singleton phases. The script checks the stacked equations directly. Thus even without adjusting any coefficients, a large subspace of the original comparisons obeys the same response law. The entire 31-dimensional claim uses the comparison space reconstructed at each end.

The transported family is the image of the initial family under a common U. It need not obey the same fixed physical group marginals after transformation. Even one-site coherences of general members can change. The input zero-cross-overlap variant can use the complement of the affine construction's P in place of M for the comparison test.

## 5. Interpretation and checks

The system of admissible alternatives can single out a joint distinction while the mechanism of access remains open. Distinct comparisons can respond to the same quantity. The model also permits stationary configurations and the independent product. The finding does not force coupling, produce a physical clock or derive the set of alternatives from global conservation.

The [channel argument](CHANNEL.md) shows why this result also survives a single quantum channel preserving trace distances throughout this particular family. Numerical pair distances alone warrant less. Related background includes [unitary invariants of state families](https://arxiv.org/abs/2109.10006), [tomography with prior information](https://arxiv.org/abs/1109.5478) and the [shared discussion of cyclic phases](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7794014893). The family-specific calculations above are derived here.

Run `python3 -B check.py > replay.txt && diff -u results.txt replay.txt` with Python 3.10+ in this directory. Retain the sibling directories `redistribution`, `persistence` and `boundary`. The script checks the prior script's digest and output, the two logical marginals, the endpoint bound, the Pauli commutants and the channel counterexample. It builds all 31 independent differences and checks the restriction to the double ray across 17 matched configurations and both quadratic-phase configurations. The modular tests certify nonzero minors. The earlier exact upper bounds and the arguments above complete the proofs. No empirical result or independent physics validation is claimed.
