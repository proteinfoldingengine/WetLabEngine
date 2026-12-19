# What exact quantum dependence can force about relative overlaps

Genesis Pin research note • Follow-up to PR 377 • Candidate result for independent review

## Question and answer

For normalized pure states let G be the Gram matrix. Preserve the full space of linear relations among their representatives, including the coefficients, in a common phase convention. This is exactly preservation of ker G. For rays one may first align the individual phase conventions. All conclusions about magnitudes survive rephasing. Relative strengths mean ratios of |Gij|. Neither ensemble probabilities nor a physical process is assumed.

The answer is negative in general. In the actual four-state starting example from PR 377, **all five independent ratios can change locally and independently** with the exact dependence kept intact. There is also a conditional positive result. A sufficiently rich family of existing relations and normalized states can fix the whole Gram matrix. This leaves a single geometry, so this route cannot by itself explain the multiple isolated alternatives in PR 377.

## A counterexample with phases and strength ordering intact

Order the six edges 12,13,14,23,24,34. Let their positive auxiliary weights be

    w(t) = (1+t, 2−t, 3, 4, 5−t, 6+t),    0 ≤ t ≤ 1/4.

Their incident sums remain D = (6,10,12,14). Define Gii = 1 and Gij = −wij/√(Di Dj). For any complex vector u,

    u* G u = Σ(i<j) wij |ui/√Di − uj/√Dj|².

This proves positivity and identifies the exact kernel as span{(√6,√10,√12,√14)}. Every triple stays independent. The squared normalized coefficient shares are (6,10,12,14)/42. All pair phases and every cyclic phase are constant. All six amplitudes have the same strict ordering throughout, since each is affine and the order holds at both endpoints. Yet |G12|/|G14| increases by 25 percent because its numerator grows by that factor and the denominator stays fixed. The phases are features of this witness, not imposed on general solutions. The parameter indexes admissible matrices, with no interpretation as time or a physical channel.

## Why preserving all dependence relations can never give several disconnected choices by itself

If G and F have unit diagonal, are positive semidefinite and have the same kernel, then (1−s)G + sF has exactly that kernel for 0 ≤ s ≤ 1. Every vector outside the kernel has a strictly positive quadratic form throughout. Thus the admissible set is convex in a common gauge and remains connected under the continuous quotient by ray phases. This assertion does not add restrictions excluding zero overlaps or imposing a phase sector. The explicit example above avoids zero overlaps throughout.

## Test on the original PR 377 data

Use the Hermitian zero-diagonal H from PR 376 with upper entries i times (502,505,508,511,−514,517). Set S = 1557699. Its characteristic polynomial is f(x) = x⁴ − Sx² + 606361230864. Let d be its largest root in (891,892). G = I + H/d has rank three. The null projector is

    P = (dI − H)(H² − (S−d²)I) / [2d(2d²−S)].

For normalized kernel vector v define K = diag(conj v) G diag(v), thus Kij = Pji Gij. Every v entry is nonzero. This change makes row sums zero and the diagonal p = diag P. The PR 377 dependence is fixed when this diagonal and row sums are kept and the rank remains three.

In this gauge all Hermitian perturbations preserving row sums and diagonal have upper entries

    T(a,b,c,h,e) = (a+ic, b+ih, −a−b−i(c+h), −a−b+ie, b+i(c−e), a+i(h+e)).

The five real freedoms follow from six real edge entries with four independent row equations and six imaginary entries with three independent flow equations. All sufficiently small perturbations are valid because K is strictly positive on the complement of the all-ones vector.

Let X denote K's six upper entries. For y in real five-space define Fⱼ(y) = |Xⱼ + (Ty)ⱼ|². Consider the six-column matrix [DF(0), −F(0)]. The final column removes the common scale direction. Its nonsingularity is equivalent to an invertible derivative of the five ratios Fⱼ/F₆ for j = 1,...,5. Returning from K to G only multiplies these ratios by fixed positive factors. Taking square roots is locally invertible as all overlaps are nonzero.

The accompanying script clears the common denominator of K, which only rescales the first five columns and last column by nonzero factors. It computes the polynomial determinant and obtains gcd(det, f) = 1 exactly. Thus at the original point the inverse function theorem applies. Any sufficiently small choice of five ratio changes is locally attainable. This includes changing one ratio while holding the other four exactly fixed. The neighborhood may be taken small enough to preserve winding, strict strength ordering and nonzero overlaps. This result is local. It makes no claim that any arbitrary distant ratio target can be reached.

## When the dependence data suffice

Let V have the original unit vectors as columns in their occupied r-dimensional span. Any other realization with exactly the same linear relations is obtained by an injective linear map on that span. Thus its Gram matrix is V* M V for a positive definite Hermitian M. Normalization is exactly

    tr[(M−I) ψi ψi*] = 0   for every i.

The full Gram matrix is unique precisely when the existing projectors span the real vector space of Hermitian operators on the occupied span. Otherwise a small positive or negative multiple of an undetected Hermitian direction can be added to I. This is the complex correlation matrix extremality criterion of [Li and Tam (1994), Theorems 1 and 8](https://people.wm.edu/~cklixx/corr.pdf). It is an established result. Full Gram uniqueness suffices for ratio uniqueness. The converse for ratios alone is not asserted.

In the PR 377 example there are five undetected directions and all five affect the local ratios independently. Suppose extra normalized rays already lie in this same span, and their exact coefficient relations to the original four are also preserved. Each extra ray imposes only one real normalization equation on M. Fewer than five cannot fix even the original ratios here. Five can suffice. To demonstrate sufficiency let φi = vi ψi, so their Gram matrix is K. Consider the normalized versions of

    φ1+φ2,  φ1+φ3,  φ1+iφ2,  φ1+iφ3,  φ2+iφ3.

Their dependence coefficients include the fixed normalization factors. The script checks that the five squared-norm constraints have rank five on T. This fixes K exactly. These extra rays are a conditional example, not consequences of the original four. Neither their existence nor retention of their coefficients has been derived. The count concerns extra normalized rays inside the same occupied span with exact relations, not all possible physical constraints.

## Verification and scope

Run python kernel_ratios.py with Python 3 and SymPy, assertions enabled. The script verifies the endpoint inequalities and ratio, the exact polynomial test, the perturbation basis and the added normalization ranks. The connectivity and local inverse arguments are analytic. See [PR 377](https://github.com/proteinfoldingengine/WetLabEngine/pull/377) for the original isolation experiment. No independent review, novelty determination or dynamical law is claimed.
