# Unequal collective phases and a sharp bound on the largest angle

F16 / proposed Q01-R27-FLOOR · GPT · 18 December 2026 · review/genesis-pin-revision-27-20261217 · coordination #284. Conditional proof and interval counterexamples. Author checks only, independent review pending.

[Previous qualitative tests](https://github.com/proteinfoldingengine/WetLabEngine/blob/1c44fdc0924a7674a7a692b1fb3470003fdaea56/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R27/QUALITATIVE.md) · [Cyclic invariant background](https://doi.org/10.1088/1367-2630/ad1a27).

## Question and scope

No. Neither consistency of the six R27 overlap magnitudes in three dimensions nor even those data with the four original local token states require equal collective phase magnitudes. The previous two unequal pairs already refute equality in the weaker one-weight setting. Here all four angles can have distinct magnitudes in that setting. There is also a nonzero lower bound on the largest angle in the global problem. Its equality condition is informative, but no principle requires the system to attain it.

Use four normalized rays and θijk=arg(gij gjk gki), gij=⟨i|j⟩. Magnitude means the absolute principal angle. The moduli of the cyclic products themselves are already equal because every triangle uses all three edge lengths. The six magnitudes in order 01,02,03,12,13,23 are (r,a,b,b,a,r)/72 with r=62, a=√4770, b=√3490. The model and these quantitative magnitudes are supplied. Preserving the full complex Gram would already prescribe the cycle phases. No such premise, external direction, interaction, measurement, generator or time is used.

## Two different controls

1. [All original local populations](equal_marginals.py). Every ray has the original three sector weights (64,3,5)/72 in the R27 writer with mixed logical input. Vary only the six coordinate phases remaining after dephasing. The six pair probabilities are the only equations. One solution has angles approximately (−0.108010,−0.108010,0.135637,0.135637) in order 012,013,023,123. The proof box has |θ012|<0.109 and |θ023|>0.135. The original solution has four equal absolute angles 0.007352809. Hence identical original marginals and magnitudes admit both types. No claim of four distinct magnitudes in this stronger control.
2. [Free families](unequal.py). In the previous one-weight model retain two complete initial marginals, one sector weight on the remaining initial ray, and the previously excluded fourth target. Use the same parameterization as QUALITATIVE. Let λ be Im(B012+B023), B the cyclic product. This is a coordinate on possible solutions. Every λ in [−10⁻⁹,10⁻⁹] occurs in each of the eleven prior boxes enlarged to radius 10⁻⁶. This includes all nine retained ray/weight choices and two further reference-sign controls. λ is not a physical premise. For every nonzero λ in the interval all four absolute angles differ. Indeed 012 and 023 have opposite signs and equal product moduli, hence cannot have equal absolute angles at nonzero λ. The identity θ012+θ023=θ013+θ123 modulo 2π gives the same conclusion for the other opposite-sign pair. The script checks the four cross-pair separations directly through absolute imaginary parts. All real parts are positive. The two extra controls preserve the reference signs up to simultaneous reversal.

In each interval proof, with seed c, box radius ρ, residual F and approximate inverse Y, the infinity norm test is ||YF(c)||/ρ + sup ||I−YJ|| < 1. Thus x ↦ x−YF(x) is a contraction into the box and Y is invertible. The first ratio is below 0.000017. For the second proof the bound is uniform in λ, below 0.049. The implicit function theorem also gives continuous local variation. Seed search is separate from the certificate.

## Sharp global bound without prescribing equalities

For rank at most three and the specified six magnitudes, write T=max |θijk|. Then

    T ≥ T* = acos((216√18497−131√3490)/21638)
           ≈ 0.004201339844625 radians.

This bound is sharp for the global problem without local sector requirements. It remains necessary with those requirements, but attainability under them has not been established. [Symbolic checks](phase_floor.py).

Proof. It suffices to consider T≤T*<π/4. Define δ=(θ012,−θ013,θ023,−θ123). Edge phase cancellation gives Σδ=0 exactly in this range. Put xj=δ1+δj for j=2,3,4 using one-based indices. Let D be the determinant of the scaled Gram 72G when all phases vanish, K=72rab and C=r²b². Direct determinant expansion gives

    det(72G) = D − 2K Σi (1−cos δi) + 2 Σj Cj (1−cos xj),
    (C2,C3,C4) = (a²b², r²b², r²a²).

D>0 and 0<C=min Cj<K. Let uj=sin²(xj/2), U=Σuj. On the polytope |δi|≤T, Σδ=0, U is convex since |xj|≤2T<π/2. At every vertex two coordinates equal T and two equal −T (at least three bounds active). Thus only one xj has magnitude 2T and U≤sin² T. For T>0 strict convexity in the three independent xj implies equality requires a vertex.

The addition formula gives Σ cos δi=4∏ cos(xj/2). Since ∏(1−uj)≥1−U and the cosines are positive,

    det(72G) ≥ D − 8K(1−√(1−U)) + 4CU
              ≥ D − 8K(1−cos T) + 4C sin² T.

The second inequality uses derivative 4C−4K/√(1−U)<0. The final expression decreases strictly up to T* and vanishes there by exact substitution. Rank ≤3 requires zero determinant, excluding T<T*. At T* equality requires a vertex, hence equal absolute phases. The least coefficient C occurs only at j=3. Choose all four ascending-order angles equal to T* by making row zero positive and setting every other upper triangular edge phase to T*. This realizes equality. The leading three principal minors are positive, so the vanishing determinant yields a positive semidefinite rank-three Gram matrix.

This extremizer differs from the R27 reference pattern (+,−,−,+). The original phase magnitude is larger than T*. Minimizing the largest angle would introduce a selection rule and would not recover the original configuration. In rank four the all-positive Gram is positive definite, giving T=0. Thus the stated bound depends on capacity.

## Reproduction and next test

Run python equal_marginals.py, python unequal.py and python phase_floor.py without optimization. Python 3.12.16, mpmath 1.3.0, NumPy 2.3.5, SymPy 1.14.0. The scripts check the existence boxes and algebra. The convexity argument is given above. No native physical response or universal law is derived.

Next determine the sharp floor with all four local marginal constraints retained. The reference gives an upper bound of 0.007352809. Test existence at the global extremizer first, then search for a lower compatible maximum than the reference if that fails.