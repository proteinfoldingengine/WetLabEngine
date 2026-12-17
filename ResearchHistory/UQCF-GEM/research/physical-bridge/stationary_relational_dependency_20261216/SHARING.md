# Does independent identification require nonzero shared information?

UQCF-GEM · December 17, 2026 (Arizona) · Exploratory mathematics pending independent scientific review

[Parent study](RELAXED_PHASES.md) · [Original identification test](IDENTITY.md) · [Checks](sharing_checks.py) · [Output](sharing_checks.txt)

**No.** Distinct internal relationships can be identified with zero mutual information between the groups. Even when dependence is present there is no universal positive amount. A different conclusion can hold for two specified relationships that share a constituent. They can preclude independence and conditional independence from holding together. Section 3 gives an explicit test using only those two marginals.

All statements concern one finite-dimensional state at a time. There is no postulate of persistence or of an operation preserving the relationships. The site structure and ordinary quantum composition are retained. Mutual information in bits is the measure of total statistical dependence. An undefined phase, a perfectly common record, and mutual information are different properties.

## 1. Disjoint groups

If the internal states are A and B, their product has both marginals and $I(L:R)=0$. It preserves the complete internal information, including any distinction intrinsic to each group. This counterexample applies to arbitrary dimensions without prescribing excitation count, purity, correlation strength or phase. A joint support restriction that forbids products would require independent justification.

One can recover the groups from the whole state itself. In the [diagonal control](RELAXED_PHASES.md#1-existence-and-identification), each group has internal population covariances $\delta_i\delta_j>0$, all cross covariances vanish, and the two components have distinct sizes. This example needs no coherence. The [original 33-site rank test](IDENTITY.md#recovering-the-two-groups-at-the-product) supplies another such identification.

**Arbitrarily weak dependence at fixed group states.** In the original logical example put $a=8/67$, $b=59/67$, $P=\operatorname{diag}(ab,b^2,a^2,ab)$ and

$$
R_\epsilon=P+\epsilon\operatorname{diag}(1,-1,-1,1),\qquad 0<\epsilon<a^2.
$$

All four probabilities stay positive. Both full internal densities stay fixed. The internal pairs still have rank two and every cross pair rank four, since the joint logical density is strictly positive and the restriction of the logical product is full rank on each cross pair. Thus the same rank criterion identifies the two groups. The cross pairs all have nonzero covariance $g_i k_j\epsilon$ by the [site reduction](LOCAL_RAYS.md#1-inputs-and-notation). Yet

$$
0<I(L:R)=D_2(R_\epsilon\|P)
\le \frac{\epsilon^2}{a^2 b^2\ln 2}.
$$

Here $D_2$ denotes ordinary relative entropy with base-two logarithms. Apply $\ln x\le x-1$ term by term and sum the four squared differences divided by the product probabilities. Every conditional cross-pair information is bounded above by this same quantity using the [chain rule](CONSISTENCY.md#3-one-amount-of-information-many-consequences) with the conditioning sites first on each side. Thus even simultaneous dependence across all pairs supplies no positive floor. The parameter indexes possible states and represents no physical change.

More generally, whenever a nonproduct completion exists at fixed marginals, convex interpolation with the product gives nonproduct completions of arbitrarily small mutual information by continuity. Even an exactly shared nonconstant classical bit can have arbitrarily little entropy as its rarer probability approaches zero.

## 2. Overlapping relationships

For relationships AB and BC, B is a single constituent. Counting it twice would change the system. Ask instead whether A and C must be dependent on their own, or conditional on B. Define

$$
J=I(A:C)+I(A:C\mid B).
$$

This sum tests whether both quantities vanish. It is not a measure of information transmitted or a count of independent records.

**A shared qubit.** Suppose the support of B is two-dimensional, both given marginals are nonproduct, and a joint completion exists. Then every completion has $J>0$. The [quantum Markov structure theorem](https://arxiv.org/abs/quant-ph/0304007) implies that if conditional mutual information vanishes, B decomposes into a direct sum of tensor factors with product states across the split in each summand. A single summand in dimension two would make one given marginal a product. The only remaining option is two one-dimensional summands, so the state has the form

$$
p A_0\otimes |0\rangle\langle0|\otimes C_0+
(1-p) A_1\otimes |1\rangle\langle1|\otimes C_1 .
$$

Both differences $A_0-A_1$ and $C_0-C_1$ must be nonzero and $0<p<1$. Thus the AC density minus its product is $p(1-p)(A_0-A_1)\otimes(C_0-C_1)\ne0$. The qubit hypothesis and two nonproduct marginals are extra conditions, not consequences of identification.

**Three classical values can suffice for the opposite outcome.** Let B be uniform on three values with $x=(-1,0,1)$ and $y=(1,-2,1)$. Given B let binary signs A and C be independent with conditional means $0.4x_B$ and $0.25y_B$. Each relationship is informative, and both sets of means are centered. Orthogonality $x\cdot y=0$ gives zero AC correlation, hence independence for these binary variables. Both terms of J vanish. The conditional bias magnitudes also distinguish the two relationships. Thus even two genuine relationships on the same constituent need not impose a further dependency without more structure.

## 3. A quantitative test from two fixed marginals

Let the compatible given states be $\sigma_{AB},\sigma_{BC}$ with common $\sigma_B$. Set $\pi=\sigma_A\otimes\sigma_C$. In this section logarithms inside matrix exponentials are natural. Let S be the intersection of the supports of $\sigma_{AB}\otimes I_C$ and $I_A\otimes\sigma_{BC}$, and let U be an isometry onto S. Every completion is supported there. Extend each logarithm by zero on its kernel before compressing to S. Identity factors are implicit. Form

$$
G=U\exp\left(U^\dagger[\ln\sigma_{AB}+\ln\sigma_{BC}-\ln\sigma_B]U\right)U^\dagger,
\qquad Z=\operatorname{Tr}G,\qquad \tau=G/Z .
$$

These are algebraic functions of the specified marginals. Neither an extra participant nor a preparation of $\tau$ is assumed. For every joint completion,

$$
\boxed{\displaystyle
J\ \ge\ -\log_2 Z+
\frac{\|\tau_{AC}-\pi\|_1^2}{4\ln 2}\ \ge\ 0 .}
$$

**The right side is zero exactly when a completion exists with both independences.** It need not equal the minimum when positive.

To prove this, use $D_2(\omega\|G)=\operatorname{Tr}\omega(\ln\omega-\ln G)/\ln 2$ even for unnormalized G. For any normalized state supported on S, expansion gives

$$
D_2(\omega\|G)=I_\omega(A:C\mid B)+D_2(\omega_{AB}\|\sigma_{AB})
+D_2(\omega_{BC}\|\sigma_{BC})-D_2(\omega_B\|\sigma_B).
$$

The right side is nonnegative by strong subadditivity and [relative entropy monotonicity](https://arxiv.org/abs/1412.4067). Equality requires zero conditional information and both given marginals, since each of the positive relative entropies dominates the subtracted one. Taking $\omega=\tau$ proves $-\log_2 Z\ge0$. At $Z=1$ the equality conditions therefore make $\tau$ a valid completion with zero conditional information.

For a completion $\rho$, the same expansion gives $I_\rho(A:C\mid B)=-\log_2 Z+D_2(\rho\|\tau)$. Restrict the last term to AC by monotonicity and add $D_2(\rho_{AC}\|\pi)$. Applying [Pinsker's inequality in bits](https://arxiv.org/abs/1010.1750) to each term, the triangle inequality and $u^2+v^2\ge(u+v)^2/2$ proves the bound. If it vanishes, $Z=1$ and $\tau_{AC}=\pi$, so $\tau$ itself realizes both independences. The reverse implication follows from the bound.

## 4. Fixed relationships, different consequences

For binary signs $a,b,c\in\{-1,1\}$ let

$$
P(a,b,c)=(1+0.4ab+0.3bc+wac)/8 .
$$

Both given marginals are unchanged as w varies. The two examples are strictly positive.

| w | $I(A:C)$ in bits | $I(A:C\mid B)$ in bits |
|---:|---:|---:|
| 0 | 0 | 0.01405158 |
| 0.12 | 0.01041248 | 0 |

The Markov completion has $w=0.12$ and $Z=1$. The bound is $0.12^2/(4\ln2)\approx0.00519370$ bits for **every** completion of these two marginals, including quantum completions. The numerical value is a consequence of this example's data, not a universal minimum. As both given correlations shrink, a positive bound need not stay separated from zero.

The script also checks a noncommuting example $(I+0.4Z_A X_B+0.3Z_B Z_C)/8$ with Pauli matrices and implicit identities. Here the AC state is independent and the bound is about 0.00372013 bits. A diagonal example with a three-valued B gives zero.

## 5. Interpretation and reproduction

Preserving local distinctions alone cannot guarantee shared information. Particular overlapping relationships can jointly exclude two kinds of independence at once. That is a static constraint on compatible states. It gives no necessity for an event, maintenance mechanism, communication or time.

[Parent commit](https://github.com/proteinfoldingengine/WetLabEngine/commit/ed3054716a075d79db5e162a32165bbaffc7260e) · [NumPy script](sharing_checks.py) · [Recorded output](sharing_checks.txt)

Run `python -B sharing_checks.py`. The parent script reproduced its saved output. The initial development run used the default middle dimension for a random three-level case and stopped at a matrix reshape. Passing the actual dimension corrected the test harness. The final checks cover 119 compatible classical states, 120 complex states including 60 low-rank cases, singular and noncommuting controls, and the 33-site logical limit. Numerical support thresholds are implementation details. The analytic test uses exact supports.
