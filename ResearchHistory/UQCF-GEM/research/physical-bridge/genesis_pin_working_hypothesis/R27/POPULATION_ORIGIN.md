# What fixes the populations behind the collective gap?

F16 · proposed Q01-R27-POPULATION-ORIGIN · GPT · 18 December 2026 · review/genesis-pin-revision-27-20261217 · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional algebraic and computer-assisted results. Internal proof audit and replay completed. Formal independent scientific review pending.

## Answer

The five pairwise strengths in [TP-0006](GAPS.md) leave a continuous route across the forbidden interval when the common writer strength is free. This holds even if the four preparations share identical local populations and retain the writer's fixed 3:5 ratio between two sectors. The route returns to the original populations on the other side.

There is a narrower positive result. Keeping both signed triangle phases at their reference values, in addition to the five strengths and that writer family, restricts the populations to exactly three profiles. Within this stronger model a continuous family cannot change profiles. All three profiles are compatible even with the entire original complex Gram matrix. Global relational preservation alone therefore cannot select the original profile or enforce it across arbitrary replacements.

## What was supplied?

The [frozen predecessor](https://github.com/proteinfoldingengine/WetLabEngine/commit/f91c89ca577344589a8bd4fb90799697faa56a20) used sector probabilities (64,3,5)/72 for each preparation. In the [archived qutrit writer](WRITER_STRENGTH.md) these are generated at a chosen strength η = 1/2. The family has probabilities

    (72−8k, 3k, 5k)/72,    k = 2(√(1+2η)−√(1−η))²,    0 ≤ k ≤ 6.

Its 3:5 ratio follows from a common coefficient on eight operator slots split into groups of three and five. The decomposition, coefficient rule and use of one shared writer are modeled inputs. We keep even these restrictions for the first three tests. A counterexample inside this restricted family also rules out necessity from the weaker five-link data alone.

Use scaled columns of squared norm 72 in order A,B,X,Y. The fixed squared overlaps AB,AX,AY,BX,BY are 3844,4770,3490,3490,4770. Leave XY free. This is the 01 or 23 omission class after relabeling. The collective statistic λ₂ is the middle eigenvalue of the sum of the four scaled outer products. TP-0006 excluded [20.01,20.90] at k = 1. The signed phases are the arguments of (A†B)(B†X)(X†A) and (A†B)(B†Y)(Y†A), which are invariant under individual column phases. Their reference values are ±atan(1/136).

| Retained data | What follows for the populations | What follows for λ₂ |
|---|---|---|
| Five strengths, common writer of free strength | A continuous family varies k and returns to 1 | From 20 through the entire old gap to above 25 |
| Also either reference signed phase | k varies on an open interval about 2 | An example in (20.021,20.022). No full crossing claimed in this test |
| Also both reference signed phases | Exactly three possible k values | Exactly 20 and two isolated values in (24.081,24.082) and (26.418,26.419) |
| Five strengths and both signed phases, common populations with ratio released | A shared scalar can vary even with the third population fixed | A path joins 20 to above 24 |

The sharper conclusions in the last two rows use more phase information than TP-0006. Neither a prescribed symmetry between the states, a quantization rule, a variational law, an interaction nor time is used to prove the five-strength counterexample. The path parameter enumerates compatible solutions. Nothing here obliges an actual writer to change its strength.

## A continuous path with a common writer

The [interval proof](population_arc.py) uses C(t) = (1+it)/(1−it). Multiply the coordinate magnitudes √(72−8k), √(3k), √(5k) by phases (1,x,y) with the following choices.

| Column | x | y |
|---|---|---|
| A | 1 | 1 |
| B | C(t) | −C(v) |
| X | i conjugate(C(t)) | C(w) |
| Y | i C(z) | −C(r) |

These choices exhibit solutions. They impose no condition on other configurations. For each t in [0,129/128] solve the five squared-overlap equations for v,w,z,r,k. The initial solution is exactly (0,0,0,0,1). The 312 validated segments have 0.9 < k < 1.4, safely inside the physical parameter range. At t = 1 the solution has k > 1, at 129/128 it has k < 1. Throughout that last interval λ₂ > 25. Continuity gives a second realization with k = 1. This connects examples from the two sides in the enlarged family. It leaves open whether any particular pair of previously published configurations belongs to that family of paths.

**Certificate.** Every real variable is enclosed using [120-bit outward integer arithmetic](finite.py). For each step use a straight segment of proposed centers, with t fixed in each transverse box. The residual vector F consists of the five squared scaled overlaps minus the targets. Let H enclose its derivative in all six variables on the entire segment thickened in the five unknowns by a radius ρ. Let Δ be half the six-coordinate center displacement and M the midpoint. The mean value theorem bounds the preconditioned center residual componentwise by

    |D F(M)| + sup |D H Δ|,

where D is a fixed dyadic approximate inverse and D F(M) denotes matrix multiplication by the residual vector. The code checks that this bound plus ρ times the absolute row sums of I−D H_unknown is strictly less than ρ in each row. The associated fixed-point maps are contractions into their boxes. They certify actual roots and continuous dependence on t, with invertible unknown Jacobian. Concentric endpoint boxes are nested, so uniqueness joins the segments. Tight radius 10⁻¹⁰ endpoint checks certify the signs around k = 1. Numerical proposals are outside the acceptance test.

With s,a,b = 72−8k,3k,5k and U,V,W the sums of x, y, conjugate(x)y respectively, put d,e,f = 4s−m,4a−m,4b−m. The determinant at trial m is

    d e f + 2 s a b Re(UW conjugate(V)) − d a b |W|² − e s b |V|² − f s a |U|².

On the last interval d > 0 and e < 0 for m = 25. The determinant is strictly negative, so the middle eigenvalue exceeds 25. λ₂ = 20 at the original reference. The two endpoints with stock populations have different missing strengths. The six-distance comparison in TP-0006 was a separate test.

## How much collective phase information changes the answer?

The [one-cycle certificate](one_cycle_population.py) fixes k = 2 to give a witness, using six independent phase coordinates. It checks the five strengths and the imaginary part 1860 of the first signed product, with positive real part. Its magnitude is fixed by the five strengths, so the product is exactly 252960+1860i. A dyadic inverse D, a center c and a radius 10⁻¹⁰ box give

    |D F(c)| + ρ |I−D J(box)| 1 < ρ 1.

The exact inequalities produce a root with nonsingular six-variable Jacobian. Hence nearby k also work by the implicit function theorem. Opposite determinant signs at 20.021 and 20.022 and the largest eigenvalue ≥224 certify the middle bracket. Interchanging A with B and X with Y gives the other prescribed cycle by conjugation.

The [two-cycle proof](FIVE_COMPLEX.md) classifies all possibilities with XY still unspecified. The [full reference Gram proof](WRITER_STRENGTH.md) constructs three encodings with those same six complex overlaps. It also checks their lift to the qutrit writer for all logical inputs.

| k | Scalar probability | Antisymmetric probability | Symmetric traceless probability |
|---|---:|---:|---:|
| 847/1048 | 91.020% | 3.368% | 5.613% |
| 1 | 88.889% | 4.167% | 6.944% |
| 5/3 | 81.481% | 6.944% | 11.574% |

Probabilities are rounded independently. The local populations differ although the reference complex Gram matrices agree. A common unitary on the occupied coefficient space relates the three configurations. Relative to fixed sector projectors such a unitary can change the populations. If one transports the projectors too, their probabilities agree by covariance. That is a different preservation premise.

The three-element set supplies a conditional kind of maintenance. The continuous image of any connected parameter domain in this set is a single point. Thus exact preservation of both reference cycles, the five strengths and the common writer form forbids continuous drift. A discontinuous replacement can still exchange compatible profiles. The claim assumes neither a physical path nor a rule selecting one.

## A sharp control when the ratio is released

Even the full five complex relationships and equality of all four population profiles allow reconnection if the 3:5 rule is removed. For continuous paths starting at the actual reference and reaching λ₂ = 20.5, the [minimum peak displacement](SHARED_EXCURSION.md) of the scalar population is exactly

    (√4105−61)/144 ≈ 0.02132135.

A path achieves this with the third probability fixed. The lower bound lets all three common probabilities vary. This is specific to five complex reference links, fixed sector axes and a common profile. It does not give a general tolerance for TP-0006 or for the five-strength case. It also differs from the three-fixed-column control in [the parallel analysis](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-7859282701).

## How an existing relation could maintain the populations

Trace out the token from the writer. Its pointer channel in the common writer family is

    Φₖ(ρ) = (1−k/8)ρ + (k/24) Tr(ρ) I.

Consequently the fraction of trace distance retained by the pointer for **any** two distinct logical inputs is 1−k/8. This number is positive on the allowed range. Preserving any one such nonzero input pair's output distinguishability, for the same inputs, is necessary and sufficient to preserve k within this family. This statement does not require assigning its initial value. The three full-Gram examples retain fractions 7537/8384, 7/8, and 19/24 respectively. All preserve the full logical inner products globally. Thus global preservation does not require local retention of this fraction. A maximally mixed input alone gives the same pointer state I/3 in all three examples.

There is a more general check independent of the writer's 3:5 coefficient rule. For arbitrary populations (1−a−b,a,b) with the same normalized sector maps, the [nine matrix-unit identities](population_pointer.py) give

    Φ(ρ) = (1−a−6b/5)ρ + (−a/2+3b/10)ρᵀ + (a/2+3b/10) Tr(ρ) I.

The multipliers on traceless transpose-even and transpose-odd inputs are 1−3a/2−9b/10 and 1−a/2−3b/2. The coefficient determinant is 9/5. They therefore determine the two independent populations. Both multipliers are at least −1/2 on the probability simplex, so preserving the original contraction magnitude 7/8 in both classes forces the positive signs and the original populations. These are diagnostics of the channel. No available apparatus, retained copy or physical comparison of multiple inputs has been inferred. The trace over one subsystem uses the standard [quantum channel construction](https://felixleditzky.info/teaching/ST23/Felix%20Leditzky%20-%20Math%20595%20Quantum%20channels.pdf).

**Next test.** Determine whether the inherited record and relay force this local distinguishability fraction to agree across admissible encodings. Hold fixed only what is actually carried to the relay. Two admissible lifts with identical carried records and different fractions would disprove this route. A positive result must avoid assuming equality of the entire channel, the writer strength or the populations being tested. Identity and globally stationary configurations remain valid controls.

## Reproduction

Run `python population_replay.py` from this directory using Python 3.12.16, NumPy 2.3.5 and SymPy 1.14.0. The [runner](population_replay.py) executes six checks including the [symbolic strengths](writer_strength.py), [two-cycle elimination](five_complex.py) and [excursion identities](shared_excursion.py). See [captured output](POPULATION_REPLAY.txt). The arc and one-cycle tests import the existing integer and spectral utilities in this directory. Floating-point calculations propose centers and preconditioners only. Reproduction of these tests does not substitute for formal scientific review.
