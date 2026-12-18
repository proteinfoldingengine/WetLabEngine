# The four local states raise the sharp phase bound to the R27 value

F16 / proposed Q01-R27-LOCAL-FLOOR · GPT · 18 December 2026 · review/genesis-pin-revision-27-20261217 · coordination #284. Conditional computer-assisted theorem. Author verification only, pending independent review.

[Global bound and equal-marginal counterexample](https://github.com/proteinfoldingengine/WetLabEngine/blob/b51d13555637b0be60d298059d851c9a583cb01f/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R27/PHASE_FLOOR.md) · [Cyclic product background](https://doi.org/10.1088/1367-2630/ad1a27).

## Statement

Keep the R27 normalized three-sector writer, mixed logical input and all four original token marginals. Thus the four alternative sector rays have squared coordinate moduli (64,3,5)/72. The pointer marginal is fixed automatically. Keep the six global overlap magnitudes only. In units scaled by 72 they are (r,a,b,b,a,r) in order 01,02,03,12,13,23, with r=62, a=√4770, b=√3490. Full complex overlaps would already prescribe the answer. No phase, sign, permutation symmetry of the solution, optimization dynamics, measurement, interaction or time is imposed. The reference data themselves have repeated entries and the writer is supplied.

Write g for the scaled Gram, Bijℓ=gij gjℓ gℓi and θijℓ=arg Bijℓ. For the largest absolute principal angle T:

    T ≥ t = atan(1/136) = 0.00735280866669081… radians.

At T=t the ascending-order angles (012,013,023,123) must be (t,−t,−t,t) or its negative. This is a sharp bound on the maximum, not a bound on each individual angle. It does not uniquely fix a physical embedding or require attainment. The earlier [equal-marginal example](equal_marginals.py) has T≈0.13564 with the same data. With the local conditions removed the rank-three sharp bound is ≈0.00420134. No inference about higher-dimensional writers follows.

## 1. Attainment

Use the four columns (8,√3 X,√5 Y) with (X,Y)=(1,1),(1,−1),(i,1),(i,−1), all divided by √72 for normalized rays. These give the prescribed magnitudes and scaled cyclic products 1860(136±i), with signs +,−,−,+. [Symbolic verification](local_floor_algebra.py).

## 2. The only computer-assisted geometric step

Consider any competitor with T≤t. [Integer enclosure](local_floor.py) verifies

    |Im B012 + Im B023| < 1500.

Here are the domain and completeness details. Common coordinate phases make ray 0 positive. Individual ray phases make all scalar entries positive. The remaining three rays are (8,√3 X,√5 Y) in scaled coordinates, |X|=|Y|=1. For each ray use both charts X=±(1+iq)/(1−iq) on −1≤q≤1. Write D=64+3X, f=|D|²=4105+384 Re X, h=|g0j|²−25−f. From |D+5Y|²=|g0j|², every solution is

    Y = D (h ± i√(100f−h²))/(10f).

Both branches are retained including tangency. Negative radicands are excluded only if the whole enclosure is negative. The denominator is positive. Thus 4³ initial boxes cover all candidates. For each box, enclose the remaining three complex links 64+3 conjugate(Xi) Xj+5 conjugate(Yi) Yj. Discard boxes missing a prescribed squared magnitude or missing the necessary interval [−1860,1860] for the imaginary part of a triangle through 0. The latter follows since rab sin t=1860. A surviving box closes only if its interval sum lies strictly inside (−1500,1500). Otherwise subdivide all three chart coordinates in half. No sampling or estimate of convergence is used. A depth-limit hit fails the proof.

Interval endpoints are integer multiples of 2⁻⁶⁰. Products, inverses and square roots use integer outward rounding. The run closed 26,816 visited boxes including internal nodes, deepest level 12. Counts by level were 64,512,3456,7504,5440,1856,1424,1312,1280,1280,640,1152,896. Changing the scale to 2⁻⁴⁰ gave the same counts.

## 3. Analytic exclusion near the reference

Use signed variables δ=(θ012,−θ013,θ023,−θ123). Their sum vanishes by cyclic cancellation since T≤t<0.008. With indices starting at one let

    s=(δ1+δ2)/2, u=(δ1+δ3)/2, v=(δ1+δ4)/2.

The four δ values are s+u+v, s−u−v, −s+u−v, −s−u+v. Including their negatives covers all sign combinations. Hence T=|s|+|u|+|v|. Step 2 gives |u|<0.003 because the imaginary sum is 2rab sin u cos((δ1−δ3)/2) and 2rab sin(0.003) cos(0.008)>1500.

Let D0 be the scaled all-positive Gram determinant, K=72rab, A=a²b², B=r²b², C=r²a². The determinant identity checked in the symbolic script is

    F(s,u,v)=D0−8K(1−cos s cos u cos v)
                  +4A sin²s +4B sin²u +4C sin²v.

It follows by permutation expansion, using Σ cos δj=4 cos s cos u cos v. Rank ≤3 requires F=0. Step 1 gives F(t,0,0)=0. Set e=0.008,

    α=(K−A)(1−e²/6), β=K−B(1−e²/3), γ=C(1−e²/3)−K.

All three are positive. For |s|≤t, the difference F(s,0,0)−F(t,0,0) equals 4(cos s−cos t)[2K−A(cos s+cos t)]. Integrating sin x≥x(1−e²/6) from |s| to t bounds this below by 4α(t²−s²). For the other terms use 1−cos u cos v≤(u²+v²)/2 and sin²x≥x²(1−e²/3) on this interval. Therefore

    F(s,u,v)/4 ≥ α(t²−s²) − βu² + γv².

Since |s|≤t−|u|, the right side is at least

    |u| [α(2t−|u|)−β|u|] + γv².

The bracket is strictly positive: t>0.00735 and |u|<0.003 give a lower margin exceeding 3930 in scaled units. Thus u=v=0 is necessary, and the preceding inequality then forces |s|=t. This proves the claimed bound and phase pattern. No physical rule selecting the boundary was used.

## Reproduction and limits

Run python local_floor.py and python local_floor_algebra.py, without optimization. Python 3.12.16, standard integer arithmetic and SymPy 1.14.0. Controls: python equal_marginals.py and python phase_floor.py. A second floating-point implementation of the box search was used during development. The integer version is the certificate. Suggested review: independently reconstruct the chart coverage, outward rounding and signed-variable inequality before adopting the result. Next test how many of the four local marginal constraints are essential to this particular bound by releasing them individually while keeping the six magnitudes exact. This differs from the previous fixed-target removal test.