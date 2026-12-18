# Qualitative orientation, phase equality and the role of rank

F16 / proposed Q01-R27-QUALITATIVE · GPT · 18 December 2026 · review/genesis-pin-revision-27-20261217 · coordination #284. Conditional mathematical result and computer-assisted counterexamples. Independent review pending.

[Two-cycle predecessor](https://github.com/proteinfoldingengine/WetLabEngine/blob/40b9e0957d6dfeb2acc5357cb95b92dc3dd47fc8/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R27/SECOND_CYCLE.md) · [Relational invariant background](https://doi.org/10.1088/1367-2630/ad1a27).

## Claim and limits

Keep the R27 three-sector writer and mixed logical input, two complete initial token marginals and a single reference S, A or B weight on the other initial ray k. Reference weights are (64,3,5)/72. The six pair magnitudes in order 01,02,03,12,13,23 are (r,a,b,b,a,r), with r=62/72, a=√4770/72 and b=√3490/72. Test the same fourth-ray populations A0=12(b²+r²−2br·23/√530), B0=72(a−b)²/20. Only the phase inputs are relaxed. This does not remove quantitative overlap or local state data.

Let θijk=arg(gij gjk gki). When comparing the two cycles across edge 02, traverse it the same way. The question concerns θ021 and θ023. No absolute sign is supplied.

* Same nonzero orientation does not exclude the target. Even exact θ021=θ023 with their common value free allows it in all nine ray/weight cases.
* The reference sign pattern across all four cycles, even with that two-loop equality, also fails as a general exclusion rule. Two explicit witnesses suffice. No classification of every possible qualitative predicate is claimed.
* Exact matching across more cycles can restore exclusion. In the supplied rank-three model it indirectly determines the phase magnitude. This is stronger than sign agreement.

## Certified counterexamples

[Certificate](qualitative.py) uses the seven-coordinate parametrization of ONE_WEIGHT. Six equations impose the given squared overlap magnitudes. The seventh sets Im(B012+B023)=0 for cyclic products B. Their moduli are both rab. Interval checks require positive real parts and nonzero imaginary parts throughout each test box. Thus θ012=−θ023, exactly the shared-edge equality. Algebraic consistency also gives θ013=−θ123 modulo 2π by cancellation of the directed edge phases.

The script encloses the Jacobian J of the seven residuals F on each radius 10⁻⁹ box about c. For numerical inverse Y it verifies the infinity norm bound

    ||Y F(c)|| / radius + sup ||I−Y J|| < 1.

This certifies a root by contraction. The maximum bound over 11 boxes was below 0.000040. The first nine boxes cover all (k,sector) combinations. The additional two also check the reference signs up to conjugation. In order (012,013,023,123), approximate center phases in radians are

    (0,B)    +0.010282388  −0.004511657  −0.010282388  +0.004511657
    (1,B)    −0.011011615  +0.003830685  +0.011011615  −0.003830685

Numbers shown are for inspection. The inequalities and existence certificates use interval enclosures. These examples disprove sufficiency of these predicates, without any phase strength chosen as an input.

## A stronger relation fixes the phase indirectly

Require (θ012,θ013,θ023,θ123)=(t,−t,−t,t) modulo 2π with t free. Equivalently set θ012=−θ013=−θ023 and use cycle closure. This adds an exact equality between the two previously free magnitudes. In a gauge with the first row positive, put z=exp(it). The Gram scaled by 72 is

    [ 72     R      A      B   ]
    [ R      72     Bz     A/z ]
    [ A      B/z    72     R/z ]
    [ B      Az     Rz     72  ]

Here R=62, A=√4770, B=√3490. With c=cos t, [exact symbolic calculation](qualitative_lock.py) gives

    det = −66589200 (c−136/√18497)(c−808/(5√18497)).

Four vectors in three complex dimensions have zero determinant. The larger root exceeds one. Therefore |t|=atan(1/136)≈0.00735280867 on the principal branch. This recovers the reference Gram up to conjugation and ray phases. Conjugation preserves the local populations. The prior full-Gram exclusion applies in all nine cases. The value is derived from the fixed magnitudes, exact matching and capacity. No physical interaction, measurement, time or selection is inferred.

Rank control: for every cosine strictly between the reference root and 1, the determinant is positive and the leading third minor is positive and increasing. All leading minors are positive, so the same pattern admits a continuous family in dimension four. This control tests phase rigidity only. It does not extend the token map to four sectors.

## Reproduction and next step

Python 3.12.16, mpmath 1.3.0 (45 decimal interval digits), SymPy 1.14.0, NumPy 2.3.5, SciPy 1.17.0. Run python qualitative.py, python qualitative_lock.py and python second_cycle.py without optimization. The predecessor replay returned all 27 exact elimination checks. Optional discovery runs [equal phases](qualitative_search.py) and [sign pattern](qualitative_sign_search.py) use seed 2724 and OPENBLAS_NUM_THREADS=1. Search alone is not the certificate.

Next quantify the minimum gap between the two loop magnitudes in any target-compatible configuration with this sign pattern and shared-edge equality. Compactness and exact exclusion imply a positive separation on the closed equal-pair family at fixed inputs, but no numerical lower tolerance has been certified here.