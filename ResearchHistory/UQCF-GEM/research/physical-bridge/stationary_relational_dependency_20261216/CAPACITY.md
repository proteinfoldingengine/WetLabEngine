# Can one relationship leave no room for another independent dependence?

UQCF-GEM · December 17, 2026 (Arizona) · Exploratory mathematics awaiting independent scientific review

[Previous bound](SHARING.md) · [Checks](capacity_checks.py) · [Recorded results](capacity_checks.txt)

**Identification alone imposes no such limit.** Even two relationships that each distinguish every alternative of their shared constituent can permit both ordinary and conditional independence of their outer systems. However, a *specified* first relationship can exclude this for every informative second relationship. We derive an exact test below.

Assume ordinary finite-dimensional quantum composition and existing subsystems A, B, C. No particular dimension, phase, occupation distribution, purity or dynamical rule is fixed by the test. A common constituent B is implicit in the question. This does not derive that constituent or require it to be correlated with either neighbor. With only separate requirements the [product argument](IDENTITY.md#1-what-identification-requires) applies.

## 1. Same sizes and individual strengths, opposite conclusions

Let B have four equally weighted alternatives. Let A and C take signs with conditional means $x_b/4$ and $y_b/5$, and take

$$
x=(-3,-1,1,3),\qquad y=(-1,3,-3,1)\quad\text{or}\quad y=x .
$$

These are examples, without any assumed minimum strength. Both relationships distinguish all four B values by their different conditional probabilities. The two relationships are themselves distinguishable by their different ranges. Each column is a probability distribution, not a perfectly readable label. Changing y permutes the same list and preserves the individual mutual informations, pair spectra and all single states.

The conditionally independent completion is $P(a,b,c)=P(b)P(a|b)P(c|b)$. Its outer signs have zero means and correlation $x\cdot y/80$.

| Assignment | Outer correlation in this completion | Can both independences hold? |
|---|---:|---|
| First y | 0 | Yes |
| $y=x$ | 1/4 | No |

In the second case the [previous bound](SHARING.md#3-a-quantitative-test-from-two-fixed-marginals) gives $J=I(A:C)+I(A:C\mid B)\ge(1/4)^2/(4\ln 2)\approx0.0225421$ bits for every compatible completion, including quantum ones with these diagonal marginals. Here the normalized exponential in that bound equals the conditionally independent distribution and the trace norm of its AC deviation from the product is $1/4$. The numerical lower bound belongs only to these data. Neither case requires a time sequence.

There is no maximum number of distinct alternatives implied by identification. For every $n\ge3$ take uniform B, a centered vector x with distinct entries, and a centered vector y perpendicular to x with distinct entries. To see existence, the orthogonal complement of the span of the constant vector and x cannot lie in a coordinate equality hyperplane unless x is proportional to a coordinate difference. Choose x avoiding those finitely many lines. A finite union of proper subspaces cannot cover that complement. Scale both vectors to have magnitudes strictly below one and distinct ranges. The same sign construction gives both independences at arbitrary n.

## 2. What capacity means in this test

We count independent variations of B that can correlate with C while preserving $I(A:C)=I(A:C\mid B)=0$ and the given AB density. This is a linear dimension, not a number of bits, a channel capacity, or a Hilbert-space size selected in advance. The rank of the given marginal tells us which directions of B can actually enter. Unoccupied padding does not count.

Fix a density $\sigma_{AB}$ with B marginal $s$. Restrict B to the support of s. Define the linear map

$$
R(X)=\sigma_{AB}^{1/2}
 [I_A\otimes(s^{-1/2}Xs^{-1/2})]\sigma_{AB}^{1/2}.
$$

It is completely positive and trace preserving on this support, and $R(s)=\sigma_{AB}$. Define the real space

$$
\mathcal K=\{ X=X^\dagger:\ \operatorname{Tr}_A R(X)=X,\quad
\operatorname{Tr}_B R(X)=0\},\qquad k=\dim_{\mathbb R}\mathcal K.
$$

Every such X is traceless. The first equality preserves the proposed variation on B. The second ensures no variation appears on A. These are simultaneous matrix tests. R is the Petz map used in the [equality criterion for strong subadditivity, Eq. 11](https://arxiv.org/pdf/quant-ph/0304007), with A and C interchanged. No physical recovery operation is assumed.

**Exact criterion for a given second relationship.** Let $\omega_{BC}$ have the same B marginal and C marginal t. Expand

$$
\omega_{BC}-s\otimes t=\sum_j X_j\otimes Y_j
$$

using any fixed basis of traceless Hermitian operators on the support of t. The $X_j$ are traceless Hermitian. Both independences can hold together if and only if every $X_j$ belongs to $\mathcal K$.

**Proof.** A completion with zero conditional mutual information must be $(R\otimes\mathrm{id}_C)(\omega_{BC})$ by the cited equality theorem. Tracing out A must give back $\omega_{BC}$. Tracing out B must give $\sigma_A\otimes t$ for ordinary independence. These are exactly the two equations above by linear independence of the $Y_j$. Conversely if both hold, the indicated density is positive, has the required AB and BC marginals and has product AC. Its recovery identity gives zero conditional mutual information. Equivalently data processing gives $I(AB:C)\le I(B:C)$ for the constructed density and the opposite inequality by restriction. Their difference is $I(A:C\mid B)$.

## 3. Sharp consequences

- If $k=0$, any compatible nonproduct BC forces $J>0$ for every completion. This does not guarantee such a BC is available. For example, pure AB precludes any such extension.
- If $k>0$ and C has at least two supported alternatives, some nonproduct BC allows $J=0$. For one nonzero X in the space and any nonzero traceless Hermitian Y on C, $s\otimes t+\epsilon X\otimes Y$ is positive for sufficiently small nonzero real $\epsilon$ on the product of the supports. Section 2 supplies the completion.
- More sharply, for $c=\operatorname{rank}t$ the maximum possible dimension of the span of the $X_j$ compatible with both independences is $\min(k,c^2-1)$. The upper bound follows directly. To attain it choose that many independent X and independent Y, and multiply their tensor sum by a common sufficiently small nonzero scalar. No threshold is required. A second relationship using fewer directions can still fail the test if those directions lie outside the space.
- The criterion is covariant under changes of local basis and unchanged by adding unused levels. A positive result for one fixed pair of marginals does not give a universal positive amount of information. If a nonproduct extension exists one can interpolate with $\sigma_{AB}\otimes t$ and approach zero dependence continuously while keeping AB fixed.

## 4. Distinct alternatives versus independent variations

For diagonal AB put $T_{ab}=P(a|b)$ on the positive B support. A diagonal variation h satisfies exactly $Th=0$. For classical second relationships the number of permitted directions is therefore the number of B columns minus the rank of T. Distinct columns need not be linearly independent.

For general Hermitian X with this same diagonal AB, tracing R over A multiplies each entry $X_{bb'}$ by

$$
\sum_a \sqrt{T_{ab}T_{ab'}} .
$$

The multiplier equals one precisely for identical conditional columns, by Cauchy–Schwarz. Tracing over B gives $T\operatorname{diag} X$ as a diagonal matrix. Group identical columns into classes of sizes $m_j$. Then

$$
\boxed{k=\sum_j m_j^2-\operatorname{rank}T.}
$$

This includes possible coherences inside identical classes. When every column differs the answer is just $n-\operatorname{rank}T$. In section 1 the four distinct columns span only two directions, leaving two. With $T=I/3+2\mathbf{1}\mathbf{1}^{\mathsf T}/(3n)$ all columns are distinct and independent for every n. This gives $k=0$ even though every conditional probability is positive and no perfect record exists. A genuine second relationship is possible by taking $P(c|b)$ nonconstant and using the conditionally independent completion. It necessarily induces outer dependence in that completion.

## 5. Scope and reproduction

The condition is a functional of the supplied first relationship. It requires no chosen orientation, but it does require more information than the statement that a relationship is identifiable. It constrains joint states without requiring physical change or explaining why a nonproduct second relationship exists.

[Parent commit](https://github.com/proteinfoldingengine/WetLabEngine/commit/e891303a138d6bcd90b4d68ba66c42558791ab62) · [NumPy and SymPy script](capacity_checks.py) · [Output](capacity_checks.txt)

Run `python -B capacity_checks.py`. The parent replay matched. The script checks the exact four-value examples, classical full-rank response matrices for sizes 2 through 8, products, 32 general complex examples and two systems with repeated conditional columns after arbitrary changes of B coordinates. It also tests unoccupied padding and simultaneous attainment of the bound for three C sizes.

During development the repeated-column example was initially undercounted. Each of the two classes contributes a traceless block of its own, giving $2(d^2-1)$ rather than $d^2-1$ for two classes of size d and rank two. A separate implementation error mixed the support eigenbasis with the original B basis. The final script transforms both the variations and recovered matrices back consistently and checks all three marginals and conditional mutual information. Numerical rank tolerance applies only to finite controls. The results are mathematical and await independent scientific review.
