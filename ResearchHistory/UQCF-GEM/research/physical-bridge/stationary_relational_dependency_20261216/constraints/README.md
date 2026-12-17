# Does one conserved distinction restrict another relationship?

UQCF-GEM • Revision 26 follow-up • December 16, 2026, Arizona  
Exploratory mathematical result. Independent scientific review pending.

[Prior intrinsic distinction](../intrinsic/README.md) · [Sharp bounds and proofs](BOUNDS.md) · [Checks](check.py) · [Results](results.txt)

**Yes for compatibility in the specified family.** The value of the prior distinction limits both total correlation and the maximum separation of allowed states that share that value. This requires no comparison selected by a participant, no physical readout and no time. **Conservation alone does not require an interaction.** The restrictions already hold for stationary states.

## 1. The question and the inputs

Distinguish three claims.

1. There exists an identifiable quantity p that a common reversible transformation preserves.
2. The value of p excludes some otherwise permissible values of another quantity.
3. An interaction has to occur or a second relationship must change.

We test the second claim by holding p fixed and finding the entire attainable range of a second quantity. For a genuine second distinction we require variation even when p is held fixed somewhere in the family. A renamed function of p would fail this test.

The [prior calculation](../intrinsic/README.md) uses a four-dimensional occupied space within 33 sites. It assumes ordinary quantum composition and the family $\mathcal F$ of **all** joint states with the two complete group marginals

$$
\alpha=\operatorname{diag}(b,a),\quad \beta=\operatorname{diag}(a,b),
\qquad a=8/67,\quad b=59/67 .
$$

The family itself determines P as the projector onto that part of its occupied space orthogonal to all its pure members. In coordinates $00,01,10,11$ the allowed diagonal is $(d,b-d,a-d,d)$, and

$$
P=\operatorname{diag}(1,0,0,1),\qquad p=\operatorname{Tr}(P\rho)=2d,\qquad 0\le p\le 2a.
$$

We treat p as given by the earlier derivation. The *existence* of such a function leaves its value open. The results below depend on the value realized.

## 2. A second quantity defined by the family alone

For a state in the family define its entropy deficit in bits by

$$
J_{\mathcal F}(\rho)=\max_{\sigma\in\mathcal F} S(\sigma)-S(\rho),
\qquad S(\rho)=-\operatorname{Tr}(\rho\log_2\rho).
$$

No input state, comparison operator or outcome is picked to define J. The maximum is a property of the allowed set. No state is required to attain it physically. This choice of entropy is a mathematical diagnostic. The study does not derive a unique law selecting entropy.

In this model the independent product $\pi=\alpha\otimes\beta$ is admissible and uniquely maximizes entropy. Hence J equals the quantum mutual information $I(L:R)$, which measures total correlation, including classical correlation. The family definition remains valid under any common isometry. After an arbitrary transformation the identification with mutual information across the **original fixed physical split** need not persist.

**Exact range.** Write h for binary entropy and H for Shannon entropy in bits. For every fixed p in the full family, all and only the following values occur.

$$
2h(a)-H(d,b-d,a-d,d)\ \le\ J\ \le\ 2h(a)-h(p).
$$

| Value of p | Minimum J, bits | Maximum J, bits | Greatest trace distance at that p |
| --- | ---: | ---: | ---: |
| 0 | 0.527642 | 1.055285 | 0.648524 |
| 8/67 | 0.093297 | 0.527642 | 0.562161 |
| 944/4489 | 0 | 0.313244 | 0.420584 |
| 16/67 | 0.023430 | 0.262236 | 0.238806 |

The two endpoint intervals do not overlap. Every state at $p=0$ has more total correlation than every state at $p=16/67$. At each endpoint different amounts of correlation are possible, so J carries information beyond p.

**Exactly one value allows independence.** The product has $p_*=2ab=944/4489$. For every other value of p, all compatible states must be correlated. At $p_*$ the product and correlated states coexist. A nonzero value alone cannot certify connection. The diagonal state attains the lower bound for every p and is separable, so no p alone forces entanglement. The amount of correlation required falls to zero at the product value and rises again. It is not monotone in p.

## 3. A test using only the possible separations

No entropy convention is required for this additional result. Consider all pairs that share p. With $D(\rho,\sigma)=\|\rho-\sigma\|_1/2$, their [sharp maximum](BOUNDS.md#3-maximum-trace-distance-within-a-fixed-p-set) is

$$
D_{\max}(p)=p+\sqrt{(1-p)^2-(b-a)^2}.
$$

It decreases strictly across the interval. Every distance from zero to the displayed value is possible. No pair, phase or receiver is specified in defining the bound. The extremizing states in the proof certify attainability. Nothing selects them physically. This is a limit on distinguishability among alternatives, with no implication that a participant can read them.

## 4. What changes under different assumptions?

**Keep all 272 earlier zero overlaps.** In the earlier lowering model these conditions fix the one complex matrix entry $w=\rho_{01,10}$ to zero. The family then has no pure members. The [affine construction](../intrinsic/README.md#holding-cross-group-overlaps-fixed) still recovers P from the family. The same lower bound on J and the same unique value permitting independence hold. The [sharp upper bound](BOUNDS.md#2-exact-correlation-range) is smaller in general. At $p=0$ only one state remains, with $J=0.527642$ bits. At $p=16/67$ the upper bound is still 0.262236 bits. The full-family distance formula is not claimed to be sharp in this restricted case.

**Keep the same sites and let a second distinction vary independently.** Consider the following smaller convex family within the full model. Keep the same diagonal, take $0\le d\le ab$, allow $|w|\le ab$ and set all other off-diagonal entries to zero, apart from the conjugate of w. Positivity follows because

$$
(b-d)(a-d)-(ab)^2=(ab-d)(1-ab-d)\ge0.
$$

The minimum rank is two at $d=0$, with support exactly the 01,10 plane. At $d>0$ the rank is at least three. Thus the **same minimum-rank rule** recovers P. The independent sign rotations and the varying diagonal again leave one invariant linear response modulo constants.

At every p in this smaller family the entire complex disk for w remains available. The magnitude $|w|$ is intrinsic here. For the complementary projector $Q=I-P$, the eigenvalue gap of $Q\rho Q$ on its plane is $\sqrt{(b-a)^2+4|w|^2}$, with minimum $b-a$ over the family. No basis in the plane needs to be selected. Two states at fixed p have distance $|w-w'|$, so the maximum separation is the constant $2ab$ at every allowed p. This excludes a universal requirement for p to affect that second relationship. All states in this control use the original four logical directions.

**Keep only the conservation premise.** A one-parameter family of diagonal qubit states with larger eigenvalue $p\in[2/3,3/4]$ has an intrinsic top-eigenvalue projector and a nonconstant conserved p under common isometries. There is no second independent state variable. Richness of the admissible family matters even for the existence of another distinction.

## 5. What follows more generally?

A broader result holds for a compact convex family of finite-dimensional density matrices and a fixed effect P defined by that family. If p varies and the family has at least two real affine dimensions, then J is a second independently varying quantity, with

$$
J_{\mathcal F}(\rho)\ \ge\ D_{\mathrm{bin}}(p\Vert p_*) ,
$$

where $p_*$ is p at the unique entropy maximizer. [The proof](BOUNDS.md#1-general-entropy-constraint) uses concavity and a mathematical inequality. It assumes no enacted measurement. Only in an appropriate composite model does J have the specific interpretation of correlation between parts.

These compatibility results use the geometry and positivity of admissible quantum states. Conservation transports the restrictions. The identity transformation preserves the whole family and every distinction, and every p has a stationary diagonal representative. Even if one requires two distinct permissible states at fixed p, no rule here makes a transition between them compulsory. The model still needs a physical reason for the admissible family and for any internal process that uses the constraint.

## Reproduce

Run `python3 -B check.py --stress > replay.txt && diff -u results.txt replay.txt` in this directory with Python 3.10+ and NumPy. Without `--stress` the standard library suffices for the first part. Keep the sibling directories `intrinsic`, `redistribution`, `persistence` and `boundary`. The script checks the preceding calculation by digest and replay, tests the algebra on a rational grid, and reports rounded entropies and distances. The optional diagnostic tests 4,224 complex states, 66 saturating pairs and further entropy witnesses. The proofs cover the continuum. The numerical tests provide checks, not experimental data.
