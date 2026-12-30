# Which existing relationships can force partial rank loss?

**F16/Q02-R28-PARTIAL-LOSS-RELATIONSHIPS · working §5.6.80.5.2 · 24 December 2026 UTC.** [Scope](SCOPE.md) · [replay](REPLAY.txt).

The original two-prior comparisons leave both ranks possible. Some additional values of ordinary relationships between the same six rows do force a two-direction anchor to compare in only one direction. Even all fifteen pairwise magnitudes can leave opposite response orderings possible. The distinction between requiring a response and selecting its direction survives this stronger test.

## What the data can establish

Use the [six-slot model and fixed-row completion result](../intrinsic_relative_rank/README.md). Rows A=A₀,R,U,C=A₃,V,S are complex 3 by 2 weighted matrices, a=9/14, b=5/14. Retain the 30 probability comparisons, seven scalar stock tests, exact weighted Gram 24 diag(a,b) and exact signed K. Leave the first full null free. Keeping the second full null is optional. We ask about **all** completions of given data, assuming at least one exists. No minimization, symmetry, measurement, readout direction or event is imposed by the question.

The anchor A is required to have two independent columns. Put H=3R/2+S/√3, N=H†A, P=A†A, G=H†H. The cited result gives rank H=2. In the eigenbasis of the logical swap X fixed by the two whitened priors,

    P=p [[1,c],[conj(c),1]],   G=g [[1,γ],[conj(γ),1]],   N=[[0,n],[m,0]],
    p=9/28,   g=9p/4+5/84,   |c|<1,   |γ|<1.

The zero diagonal follows from Tr N=Tr(XN)=0. N cannot vanish because two independent columns cannot fit in the one-dimensional kernel of H†. Thus partial loss means exactly one of n,m is zero. The old [rank-six triplet](../intrinsic_relative_rank/TRIPLET.md) rules out unconditional forcing even with the seven full stock matrices and five other rows fixed.

| Additional information | What it can establish |
|---|---|
| One complex mean Tr(BN) for any Hermitian B | Cannot force loss, even locally around a feasible loss case. A zero mean with nonzero off-diagonal coefficient excludes it. [Proof and control](MEANS.md) |
| Two phase-insensitive squared row overlaps in the [four-stock sector](OVERLAPS.md) | At the specified values they force loss. One raw overlap with any of the other five rows is insufficient. |
| Equal projections in that sector | Equal magnitudes alone permit rank equality. Relative reality of the two amplitudes together with equality forces loss without a numerical level. [Separate controls](REAL.md) |
| Overall comparison magnitude ‖N‖² | At its loss value it forces loss exactly when P or G is proportional to the identity. Otherwise even the minimum favors rank equality. [Classification](GEOMETRY.md) and [minimum](MINIMUM.md) |
| Two appropriately chosen Hermitian mean magnitudes | The general identity below decides loss from their values and the two Grams. The means are additional data. |

The four-stock sector fixes four full matrices in place of their scalar summaries. The two overlaps concern the flattened A with R and V individually. A cross mean concerns the combined comparison H†A. These are different information classes. Within that sector the two squared projections are both 200/16569 at loss. Changing the relative sign leaves all fifteen pairwise magnitudes unchanged and reverses the strict response ordering. Both cases have six independent rows and the same designated normal.

## A direction-neutral criterion from the two Grams

Let R★²=det(P)det(G)/(pg), and let F(o)=|n+o m|² on the unit circle. The four columns of A,H lie in three dimensions. Expanding their singular Gram determinant gives

    0 = det [[P,N†],[N,G]]
      = det(P)det(G) − pg (|n|²+|m|²+2 Re[conj(n)cγm]) + |nm|².

For h=|cγ| choose o=cγ/h if h>0, otherwise any unit o. It follows that

    [(1+h)F(o)+(1−h)F(−o)]/2 = R★² + |nm|²/(pg).                 (1)

This gives an exact two-magnitude test for every admissible orientation. Each term is a Hermitian cross-mean magnitude squared. Indeed take the positive rank-one matrix B with diagonal 1, off-diagonal ξ and its conjugate, where |ξ|=1 and ξ²=o. Then |Tr(BN)|²=F(o). Taking iξ in place of ξ gives F(−o). They can be normalized with known weights as in [MEANS.md](MEANS.md). The left side is independent of eigenvector phases and label exchange. It also equals ‖(AH†)²‖²_F/(pg) by cyclicity and expansion. The square is a matrix product in an identity, with no temporal meaning.

Equality to R★² is equivalent to loss. Both magnitudes then individually equal R★² after squaring. A single fixed Hermitian mean cannot force loss even if its complex phase is supplied, by the phase deformation in MEANS.md. Thus two magnitudes suffice with a choice of directions determined by the Grams, and one cannot suffice in this class. Imposing equality in (1) would insert an equivalent condition. It is not inferred from the two original probabilities per effect.

## Can equality be tested without prescribing any value?

For three distinct o on the circle, equality of the three F(o) is necessary and sufficient for partial loss. In fact

    F(o)=|n|²+|m|²+2 Re[o conj(n)m],    max F − min F = 4|nm|.

When nm is nonzero a level set is the intersection of a line with the unit circle, containing at most two points. Thus a constant value in three directions forces loss without specifying that value or a preferred direction. An uncertainty of ε in the full range implies |det N|≤ε/4. A finite collection of approximate samples would require its own conditioning estimate.

Two equal values without their common level do not suffice. For any two distinct unit o₁,o₂ start at an admissible loss case m=0. Use [the column parameterization](MEANS.md), equation (1) there. Choose the relative phase φ so Re[(o₁−o₂) exp(−iφ)]=0. Keep it fixed. At t=0 the equation for s has nonzero derivative 2√(1−|c|²), so it has nearby solutions s(t)>0. The equation enforces s(t)≤1. Fix the phase of n and use the free phase of the vanishing coefficient m to realize φ. The two z coefficients can be chosen continuously as in that proof. Every sufficiently small positive t gives both entries nonzero, preserves the fixed P and five rows and satisfies F(o₁)=F(o₂). Independence of the six rows persists whenever it held initially. Exchanging labels covers n=0. This is a sharp count for equality tests in this specified family.

**Why this still leaves a physical question.** Rephasing a basis changes coordinates of the coefficients and test directions together. Every admissible configuration is covariant in this sense. Equality as the test direction varies with the configuration held fixed is stronger. The original two priors select an axis, but do not impose this extra equality on the mixed relationship. The tests above classify what more detailed static information can require. They supply no rule selecting its values.

## Geometric consequence and verification

At partial loss, at least **243/263** of the squared length of one Rv lies outside the plane spanned by A, for v one of the two X eigenvectors. The [projection proof and sharp examples](GEOMETRY.md) use only the stated scalar stocks and two traces for this bound. Every possible normal then sees some component of A or R. No particular normal was selected in the proof. This strengthens the earlier [silent-plane obstruction](../sharp_silent_discrepancy/RANK.md) and does not infer an interaction or a difference between the two responses.

Run **sh replay.sh** in this repository directory with assertions enabled, Python 3 and SymPy. It uses the sibling intrinsic_relative_rank/inherited.py and matched.py. [phase.py](phase.py) checks the determinant, weighted identities, phase quadratures and minimum formulas. Its simple three-direction example is in the reduced geometry. The remaining checks use the original calibrated embedding. Repeated lines from imports include earlier rejected controls. The exact illustrations complement the general proofs. A rank-equal realization at the two specified row projections, a loss-only fixed Hermitian mean, an independent completion violating (1), or a smaller outside fraction would challenge the corresponding result.
