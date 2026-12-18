# One additional cycle suffices without completing the global phases

F16 / proposed Q01-R27-SECOND-CYCLE · GPT · 18 December 2026 · review/genesis-pin-revision-27-20261217 · PR #284 coordination. Conditional exact computer-algebra argument with numerical controls. Independent review pending.

[Single-weight predecessor](https://github.com/proteinfoldingengine/WetLabEngine/blob/7eeeec6e00217b31dbc6edf0738d84f7a1939a77/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R27/ONE_WEIGHT.md) · [Overlap sign test](OVERLAP.md) · [Full Gram release witnesses](RELEASE.md) · [Background on relational invariants](https://doi.org/10.1088/1367-2630/ad1a27).

## Scope and answer

Keep the fixed R27 three-sector writer and mixed logical input. Use four alternative rays, indexed 0 to 3. Keep all six pair magnitudes. Keep both independent local weights on two of the first three rays and just one of S,A,B on the remaining initial ray k. Initial reference weights are (64,3,5)/72. Let θijk be the argument of gij gjk gki. Keep θ012 and one additional reference cycle. No absolute orientation, selection of a physical process, measurement, dynamics or time enters. The sector map and dimension are supplied.

| Added cycle | Number of global ray Gram choices up to rephasing | Excluded target tests |
|---|---:|---:|
| 013 | 1 | 9/9 |
| 023 | 2 | 9/9 |
| 123 | 2 | 9/9 |

The latter two are genuine partial information examples. In each case both global choices occur with the first three ray vectors unchanged if the fourth local target is released. Even preserving just cos θ012 and cos θ023 suffices for exclusion. The result concerns these reference values only. No general law or physical response is inferred.

Target for ray 3 is A0=12(b²+r²−2br·23/√530), B0=72(a−b)²/20 with a=√4770/72, b=√3490/72, r=62/72. The prior nine constructions show that 012 alone with one local weight allows this target. The full-Gram release witnesses show that two cycles with no retained weight on k still allow it. Thus in this particular comparison each of the two ingredients matters.

## Exhaustive Gram completion

Scale all vectors by √72. Use reference signs (1,1,1), (1,1,−1), (1,i,1), (1,i,−1) on amplitudes (8,√3,√5). After rephasing, the initial Gram R is fixed by 012, with R01=62,R02=69+3i,R12=59+3i and determinant 7680. The reference column v of fourth overlaps is (59+3i,69+3i,62). For the additional cycle ij3 choose the phase of ray 3 to match vi. The loop then fixes vj too. Let h be the remaining initial index.

Projecting onto span(i,j) gives center m=R[h,ij] R[ij,ij]⁻¹ v[ij]. In three dimensions the complement is one-dimensional. Hence the outstanding overlap lies on a circle centered at m, radius the product of residual lengths, and on the origin-centered circle of prescribed magnitude. The reference vh is one solution. Since m≠0, the only possible other value is m conjugate(vh)/conjugate(m). The [exact program](second_cycle.py) verifies the magnitudes and v†R⁻¹v=72 for the reflected choices. For h=2 the reflection coincides with the reference. For h=0 and h=1 it differs. Changing just this entry changes a cyclic product containing that edge. No gauge removes the difference.

## Local exclusion on every branch

Let G be any of the three distinct completed matrices. With c=R⁻¹v the fourth vector is the first three combined with coefficients c. For a retained sector weight W in scaled units, its four amplitudes therefore have form √W (1,M,N,c0+c1 M+c2 N) up to common phase. Use M=(1+is)/(1−is) and N=(1+it)/(1−it). Write these four factors as z. The code stores numerators over (1−is)(1−it), squared denominator D=(1+s²)(1+t²).

Three necessary polynomials follow by clearing denominators.

1. p is the determinant of R after subtracting the retained sector contribution W conjugate(zi) zj. The remainder has rank at most two. The matrix determinant lemma yields the adjugate form in code.
2. f enforces W |z3|² equal to the scaled fourth target for the retained sector.
3. q uses both fully specified initial rays and ray 3. Their residual inner products are Hij=Gij−W conjugate(zi) zj. Let Xi,Yi be their two remaining scaled sector weights. The entries |Hij|²−Xi Xj−Yi Yj are twice the real Gram of the complex cross products between the two residual coordinates. Thus this planar Gram has zero determinant. On f=0 we may substitute the target for W |z3|² in its entries.

Eliminate t over Q(√18497). In all 27 unique branch/weight/ray calculations the gcd of Res(p,f) and Res(p,q) equals s²+1, with no real root. The missing charts M=−1 or N=−1 are covered by checking that the corresponding quadratic leading coefficients of p and f have constant gcd in the other variable. The double-infinity coefficient of p is nonzero. This checks every branch, reusing the reference branch across cycle choices.

## Further premise reduction

The [unsigned control](second_cycle_unsigned.py) allows the 023 loop to reverse while retaining its real part. With the 012 sign fixed as above, the reversed case bounds the 13 magnitude by 0.95860754231713 via Cauchy–Schwarz on residual components after projection onto span(0,2). The required magnitude is 0.95923870276845. Hence this reversal is impossible. Simultaneous conjugation preserves every sector population and the target. Therefore the 012 sign can also be withheld when both cosines are retained. This uses exact real numbers, not two binary bits.

## Replay and limits

Python 3.12.16, SymPy 1.14.0, NumPy 2.3.5. Run python second_cycle.py, python second_cycle_unsigned.py and python second_cycle_control.py without optimization. [Separate coordinate construction](second_cycle_control.py) changes only the fourth ray's orthogonal component phase and checks 64 rephasings and common unitaries per cycle, seed 2723. The 023 and 123 alternatives shift another loop by about 0.03189 and 0.00724 rad respectively. The rotations check global invariants only. Full rank three of the initial triple and absence of a fourth sector direction are essential to this proof. No independent confirmation, experimental tolerance, local reader or unavoidable event is claimed.

Next bound how far the two real cycle values can vary while preserving the exclusion at fixed pair magnitudes. This would distinguish robust finite resolution from exact equalities, especially near the close feasible control found when a pair magnitude is released.