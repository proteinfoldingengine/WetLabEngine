# Sharp purity-robust upper calibration for four preparations

**F16/Q02-R28-PURITY-ROBUST-CALIBRATION · conditional finite quantum mechanics.** [Prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/594d08d98b6ed5b83877f93fbf7f6acb58726c12/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/purity_robust_calibration/SCOPE.md). This extends [the exact pure-preparation calculation and its mixed counterexample](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8074609085). It does not derive a detector, survival or a native event.

## Purity supplies a sharp common principal weight

Supply four normalized density operators ρᵢ on a common finite-dimensional interface, a balanced sign assignment (+,+,−,−), and certified per-preparation lower purity p∈[1/2,1]. Write λᵢ for each largest eigenvalue. Since Tr ρᵢ²≤λᵢ, each λᵢ≥1/2. Also Tr ρᵢ²≤λᵢ²+(1−λᵢ)², since the sum of squares of the remaining nonnegative eigenvalues is at most their squared sum. The right-hand side increases for λᵢ≥1/2. Consequently each λᵢ is at least

    r = (1 + √(2p−1))/2.

This guarantee is sharp for the spectrum (r,1−r,0,…). Choose a unit principal eigenvector for each input and denote its projector Pᵢ. At ties any choice works. For r<1 the exact decomposition ρᵢ=rPᵢ+(1−r)σᵢ has a positive normalized remainder. At r=1 the input is already pure.

## Calibration error and its attainable limit

Let H=ρ₁+ρ₂−ρ₃−ρ₄, T=‖H‖₁/2, and T₀=‖P₁+P₂−P₃−P₄‖₁/2. Triangle and reverse-triangle inequalities give

    max(0, rT₀−2(1−r)) ≤ T ≤ rT₀+2(1−r).

At fixed principal proxies, the upper bound is exact if the available space includes two orthogonal directions perpendicular to every proxy. Use one as the common rank-one remainder for all positive labels, the other for all negative labels. The pure and residual signed sums then have orthogonal supports and additive trace norms. Each purity equals p. No extra physical direction is claimed to exist; this construction establishes worst-case sharpness when unused dimensions are permitted. In a fixed small dimension the bound remains valid and its equality need not persist. The lower inequality is conservative and no general claim of attainability is made. In particular a silent matched pair can have T=0, whereas changing only the unseen remainders can attain 2(1−r) even at T₀=0. At p>1/2 and T₀<2 the upper bound strictly improves on T≤2. The comparison assumes no actual readout.

## Use measured mixed-product moments without treating them as pure

Suppose groups of independently prepared registered slots on the same interface and exact moment expectations or certified conservative intervals are supplied. In each m-slot product, the all-proxy product has weight r^m. The remaining component is a convex mixture of product states. If a comparison expectation on product states lies in [L,U], an observed exact expectation z gives the inclusive pure-proxy interval

    z₀ ∈ [ max(L,(z−(1−r^m)U)/r^m), min(U,(z−(1−r^m)L)/r^m) ].

Replace z in the lower/upper endpoints by its respective certified lower/upper estimate for interval data. The interval may be loose. An empty intersection rejects the supplied purity or measurement/certification model. This argument is for product slots; an arbitrary correlated group is outside it.

Apply the rule with [0,1] for swap expectations on products (mixed overlap trace), [−1,1] for the real three-cycle, and [0,1] for the expectation of 24 times the four-slot antisymmetrizer **on products**. The last restriction follows by convexity from its pure-product expectation det G, between zero and one. It is a scaled score, not a probability-valued effect on arbitrary correlated states. The unscaled outcome probability is multiplied by 24. Thus the intervals give pure-proxy fidelities Fᵢⱼ, real triple cycles Bᵢⱼₖ and D=det G. For balanced signs ε, the proxy invariants from §4.36.15 are

    s = 2 + F₁₂ + F₃₄ − Σ_cross Fᵢⱼ,
    k = 2(F₁₂−F₃₄) + 2 Σ_{i<j<k} εᵢεⱼεₖ Re(Bᵢⱼₖ).

The latter identity expands Tr(H₀³)/3 and uses Pᵢ²=Pᵢ. Bound s above using the signed endpoints and |k| above using the two ends of its linear interval. At fixed |k| and D the physical root from §4.36.15 is also nondecreasing in s: increasing s moves the lower endpoint upward and decreases the cubic left side at every y above that new endpoint. Therefore solving at independent upper endpoints and clipping T₀ by 2 gives a conservative pure-proxy upper estimate to use in the mixed calibration inequality. It need not be sharp for the measured intervals because their endpoints may not be jointly realizable. An upper estimate for the largest eigenvalue alone, average purity across labels, or raw conditional coincidence fractions without attempt denominators do not supply the same premises.

## Exact discriminating controls and physical limit

For r=4/5 the implied purity is 17/25. With proxies e₁,e₂,e₁,e₃ and two orthogonal residual directions, T₀=1 and T=6/5 exactly. Matched proxies can have T=0 with identical residuals or 2/5 with separated residuals. A two-dimensional control with the two positive proxies on one ray and the two negative proxies on its orthogonal ray has no spare tail directions and gives T=6/5 for opposite tails at that purity, while the dimension-free upper bound is 2. The extreme mixed counterexample from §4.36.15 obeys the robust upper bound at p=1/2, unlike substituting its mixed antisymmetric probability into the pure reconstruction. Identity remains an admissible no-acquisition alternative.

Next decisive experiment: independently certify purity intervals per label and matched survival, bound the actual pair, triple and antisymmetric statistics from a full attempted-trial stream, and test whether the calibrated lower receiver consequence remains positive. Neither the preparation, compare-and-read apparatus, joint product interface nor physical initiation is derived. The mathematical bound is conditional on independently justified inputs.

Verification note: one intermediate noncommuting example had signed cubic moment zero and failed the explicit nonzero-coverage assertion. The frozen checker replaces it with a rank-three example exercising a nonzero signed cubic. Earlier interval and norm checks passed.
