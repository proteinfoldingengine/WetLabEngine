# Do the original relationships force joint organization?

UQCF-GEM · Revision 26 follow-up · December 16, 2026, Arizona  
Mathematical results within the benchmark. Independent scientific review pending.

[Preceding joint test](../joint/README.md) · [What additional data could suffice?](CONDITIONAL.md) · [Checks](check.py) · [Output](results.txt)

**No. The original relationships identify what p and Z mean and constrain their possible range. They allow that entire range, including an independent state.** Strengthening the input to include every expectation that preserves total occupation still leaves a product description possible in some two-qubit division. This remains true when the occupation probabilities themselves are fully known.

## 1. What counts as compulsory?

Use the [two groups](../CONNECTION.md) of 16 and 17 sites, with diagonal single-site densities and occupations $n_i=i^2/12529$. The 31 given equalities between normalized lowering actions fix a vacuum and a one-occupation ray in each group. The two logical marginals are $\operatorname{diag}(b,a)$ and $\operatorname{diag}(a,b)$, where $a=8/67$, $b=59/67$. The joint support of the family has dimension four. Keep this original support and the original identification of the two distinctions throughout the audit.

In the order $00,11,01,10$ each allowed density takes the form

$$
\rho=\begin{pmatrix}A&C\\ C^\dagger&B\end{pmatrix},\quad
A=\begin{pmatrix}d&z\\\bar z&d\end{pmatrix},\quad
B=\begin{pmatrix}x&w\\\bar w&y\end{pmatrix},\quad
C=\begin{pmatrix}u&v\\-\bar v&-\bar u\end{pmatrix},
\qquad x=b-d,\quad y=a-d.
$$

As [derived previously](../joint/PROOF.md), the unordered family identifies the first plane. The sum and half-gap of the two eigenvalues of A give $p=2d$ and $Z=|z|$. The additional version with all 272 cross-group lowering overlaps zero also requires $w=0$. Both versions obey the same sharp tests when **only p and Z are fixed**.

| Conclusion for all states at the given pair | Exact condition |
| --- | --- |
| No product in any two-qubit division of the four-dimensional space | $Z^2<d-ab$ |
| Entanglement across the original groups | $Z^2>(b-d)(a-d)$ |

The new question quantifies over the values too. Does the input itself place all compatible states inside either strict region? To disprove necessity, a static admissible counterexample suffices. No state has to be prepared, chosen by a physical mechanism or reached by an evolution.

## 2. The exact range, with all the old overlaps retained

For any $0\le Z\le d\le a$ take $C=0,\ w=0,\ z=Z$. Its spectrum consists of $d+Z,d-Z,b-d,a-d$, all nonnegative. Every such state has the prescribed group marginals. Conversely, positivity of A and B gives exactly these inequalities. Thus **the whole triangle $0\le Z\le p/2\le8/67$ survives**. See the [prior map of the two exclusion regions](../joint/map.svg).

For an original site i in group G, put $c_i=\sqrt{n_i/\sum_{k\in G}n_k}$. On the support, its ordinary lowering $F_i$ acts as $c_i$ times the lowering of its group. Within each group the normalized lowerings agree. Across the cut $\langle F_i^\dagger F_j\rangle$ depends only on w and the two amplitudes. In the displayed witnesses it vanishes. Consequently **all 1,089 entries of the 33 by 33 lowering Gram matrix** agree throughout the triangle. The script checks the vanishing coefficients algebraically on the original bit strings.

Two full-rank cases illustrate the gap.

| State | p | Z | Consequence |
| --- | ---: | ---: | --- |
| Product of the two fixed group densities | $944/4489$ | 0 | Exactly independent across the original groups |
| Prior interior example with $C=w=0$ | 0.238 | 0.050 | Entangled across those groups and correlated in every division |

The product lies exactly on $d-ab-Z^2=0$. There are also open sets of allowed pairs outside the forced regions. For example at $d=ab/2$, $Z=d/2$, both strict tests fail with a margin. The identity preserves all global distinctions in every example. Conservation supplies no preference among them.

### Which original-site quantities would distinguish the two sides?

Write $N_i=F_i^\dagger F_i$ and take any i and j on opposite sides. Direct compression gives

$$
\langle N_iN_j\rangle=c_i^2c_j^2d,\qquad
|\langle F_i F_j\rangle|^2=c_i^2c_j^2 Z^2 .
$$

Hence the sign of

$$
\operatorname{Cov}(N_i,N_j)-|\langle F_iF_j\rangle|^2
=c_i^2c_j^2(d-ab-Z^2)
$$

is the same for every one of the 272 pairs. The sum over all pairs is exactly $d-ab-Z^2$. No particular pair needs to be selected. These identities explain which quantities the original Gram data leave open. The expression with two lowerings differs from the exchange overlap with one raising and one lowering. No physical measurement or response is inferred.

## 3. A stronger obstruction with all number-preserving data

Grant all expectations of operators commuting with total occupation, including arbitrary products that preserve it. In this family these data are exactly the marginal blocks at total occupation 0, 1 and 2, namely d, B and d. This is a statement about linear expectations on one state. It does not restrict which states exist, impose a superselection law, or include nonlinear invariants of coherences between sectors.

Let $q=1-2d$ and $R=\sqrt{(b-a)^2+4|w|^2}$. The eigenvalues of B are $\beta_\pm=(q\pm R)/2$. For **every** such admissible record keep d and B, set $C=0$, and choose

$$
Z_{\rm prod}=dR/q .
$$

Since $R\le q$ and $q>0$, this is feasible. The two eigenvalues of A are $(2d/q)\beta_\pm$. Thus the entire spectrum is the product of the probability pairs $(q,2d)$ and $(\beta_+/q,\beta_-/q)$. Mapping the eigenvectors to a product basis proves that at least one completion is independent in some division. For $w=0$ the same alternative division works for all d as in the [individual controls](../joint/PROOF.md#the-same-alternative-division-works-for-both-individual-controls).

At $p=0.238$ and $w=0$, the earlier $Z=0.050$ forces correlation across all divisions. The choice $Z=2023/17018$ admits a product description with **exactly the same number-preserving expectations**, including the same p. Both examples are entangled across the original groups. Changing the division is essential here. This stronger obstruction addresses independence across all divisions, independently of whether the original groups are correlated.

## 4. Can more equalities of the original type resolve this?

In either model the independent sign flips of the two logical excitations preserve the original requirements. Averaging a state and its three sign conjugates gives the diagonal state $D(d)=\operatorname{diag}(d,x,y,d)$ in ordinary order. This is a proof about convex sets, with no physical averaging step. It has two consequences.

1. Any nonempty convex refinement respecting both flips contains a separable state at each d it permits. It cannot force original-group entanglement. If it allows d on both sides of $ab$ it also contains the original product. A unique state selected in a way that respects the flips would itself be diagonal.
2. A stronger conclusion holds for refinements by exact equalities $T\sqrt{\rho}=0$ that preserve the sign symmetries as a set. Such an equality is equivalent to the vanishing of the nonnegative linear expression $\operatorname{Tr}(\rho T^\dagger T)$. Therefore its solutions form a face, meaning that if a nontrivial mixture is a solution then both constituents are solutions. Intersections of such faces are faces.

Every nonempty face invariant under the flips contains a diagonal $D(d)$. If $0<d<a$, that diagonal is positive definite and belongs to the relative interior of the original family, so the face is the whole family. To see this directly, subtract a sufficiently small fraction of any other admissible state from the diagonal and renormalize. The remainder is still admissible, so the face must contain the subtracted state.

Otherwise, by convexity only one endpoint occurs. At $d=0$ the diagonal is positive definite on the 01,10 plane, the entire allowed support at that endpoint. At $d=a$ positivity kills the 10 row, which also sets $C=w=0$, and the diagonal is positive definite on the remaining three directions. The same subtraction argument in each endpoint support gives the entire endpoint face.

At zero the diagonal has rank two. At $d=a$, the allowed choice $Z=a$ gives rank two as well. Every rank-two density on this four-dimensional space is a product in some division, with a pure first factor. Thus **no nonempty sign-invariant face of either family forces either conclusion universally**. The counterexamples for the two conclusions can differ. This argument does not cover arbitrary nonlinear rules, nonconvex selections or symmetries broken by another physically supplied relationship.

## 5. What would change the result?

The [conditional calculation](CONDITIONAL.md) derives an exact interval for Z from two additional correlations built out of the earlier operators. They can restrict the entire interval to the joint region without supplying a phase or Z. The input does not require those correlations or the needed d. No activation, clock or dynamical necessity follows.

## Reproduction

Run `python3 -B check.py --stress > replay.txt && diff -u results.txt replay.txt` using Python 3.10+ with NumPy. Omit `--stress` for the standard-library checks only. Keep the sibling directories `joint`, `constraints`, `intrinsic`, `redistribution`, `persistence` and `boundary`. The code verifies the preceding script by digest and replay, checks the original actions, and tests the algebra with rational arithmetic. The optional numerical diagnostics supplement the proofs. No empirical or independent scientific validation is claimed.
