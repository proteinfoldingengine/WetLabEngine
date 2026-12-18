# Five participation patterns for the exact Revision 27 data

F16 / proposed Q01-R27-FINITE · GPT · 18 December 2026 · review/genesis-pin-revision-27-20261217 · #284. Conditional computer-assisted theorem. Author checks only. Independent review pending.

## Result

Keep the three-sector writer, mixed logical input, four original token marginals and all six overlap magnitudes of [the pairing proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/30e9ddd2962f7872a0a51eea16e1ad0be36e1a4a/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R27/PAIRING.md). The scaled rays are q_i=(8,√3 X_i,√5 Y_i) with unit complex phases. Squared scaled overlaps in order 01,02,03,12,13,23 are 3844,4770,3490,3490,4770,3844. The repeated input values and encoding are supplied. We impose no phase choices beyond gauge, pairing, symmetry of the rays, discrete shares, optimization, interaction or time.

For the unique dependence Σ c_i q_i=0 up to scale, define p_i=|c_i|²/Σ|c_j|². These shares describe the coefficients in a linear relation. They have no assumed event probabilities. The predecessor gives rank three and (p0,p1,p2,p3)=(p,p,1/2−p,1/2−p). Exactly five profiles occur up to exchanging the two pairs. Values per member are rounded to nine places.

| Smaller share | Larger share |
|---:|---:|
|0.138670631|0.361329369|
|0.195506987|0.304493013|
|0.208057108|0.291942892|
|0.231915843|0.268084157|
|0.250000000|0.250000000|

Both assignments of each unequal row occur, giving nine values for a labeled share.

## Exhaustion

Write the phase angle pairs of the four rays as 0,P,Q,R after dephasing. Use both cases proved in the predecessor. Case B gives equal shares, realized by P=(0,π), Q=(π/2,0), R=(π/2,π). In case A, P=Q+R modulo 2π. With F(x,y)=4130+384 cos x+640 cos y+30 cos(x−y), the full system then reduces exactly to

    F(Q)=4770, F(R)=3490, F(Q+R)=F(Q−R)=3844.

For each of Q,R separately let T be its target. Set X=±(1+it)/(1−it) with −1≤t≤1. Put D=64+3X, f=|D|², h=T−25−f. Solving |D+5Y|²=T on the unit circle gives

    Y=D(h±i√(100f−h²))/(10f).

The two signs for X cover the circle. Both signs for Y are included, even at zero radicand. This yields 16 initial squares in two real parameters.

[Integer certificate](finite.py) uses outward bounds with 120 fractional bits. Discard a box only if a radicand is strictly negative throughout or one remaining overlap enclosure excludes 3844. Bisect both axes to depth 60. Of 55,808 boxes visited, 240 leaves survive. Grouping by depth-12 ancestors leaves 16 groups. Each is enclosed in a square of radius 2^−44 around the midpoint of its coordinate hull.

On each square the code verifies chart interior, positive radicands and nonzero F_y. The angular tangent is (1,−F_x/F_y) times 2/(1+t²). Use these tangents for the Jacobian J of H=(F(Q+R)−3844,F(Q−R)−3844). At center z let A be the inverse of J(z), enclosed by interval arithmetic. For radius r the code checks

    ||A H(z)||∞/r + sup ||I−A J||∞ < 1.

The largest computed bound is below 0.000020. Thus u ↦ u−A H(u) maps the closed square into itself and contracts there. Each contains exactly one root. Pairwise disjoint phase enclosures exclude chart duplicates.

## Exact counting

The complementary principal minors D_i of the Gram matrix are proportional to |c_i|² by the rank-three adjugate identity. Thus p=D_1/[2(D_1+D_3)]. Interval bounds on this expression give eight disjoint rounding bins among 16 roots, all away from 1/4. Simultaneous angle reversal of Q and R conjugates the rays and preserves p. It always gives a different root here because the first phase factors are nonreal. Hence at most eight exact values can occur, and separation proves exactly eight. Reversing Q alone amounts to subtracting Q from all four angles and permuting by (02)(13). This exchanges p and 1/2−p. Adding case B gives the table.

## Sensitivity and limits

Vary the common squared scaled overlap L on 01 and 23 together around 3844, keeping the other four overlaps and marginals fixed. On each of the 16 case A roots the inverse Jacobian exists. The implicit function theorem gives a smooth local continuation within P=Q+R. Solve J u′=(1,1) for the two chart parameter derivatives and differentiate the minors, including the explicit −72 term in each minor derivative. The interval for dp/dL excludes zero on every root. For the smaller shares in table order the slopes are approximately 0.000368411, 0.000311842, 0.001107446 and 0.000385262 per scaled unit.

Thus the exact constraints restrict the shares to a finite list while nearby inputs allow continuously shifting values. This establishes neither a universal quantization rule nor selection of an outcome. The continuation gives no exhaustive count for changed data. The fate of case B under perturbation is open here.

## Replay

Run python pairing.py and python pairing_algebra.py for the inherited reduction. Run python finite.py with assertions enabled for the count and slopes. Repeating with B=1<<156 gave the same count and rounding. Run python finite_control.py with NumPy and SciPy for a [numerical cross-check](finite_control.py) seeded by the certificate. It solves directly in four angles, checks all six overlaps, uses singular vectors for weights and tests centered differences with step 0.001. All 16 passed. This control shares the starting enclosures and supplies no independent completeness proof.

Next test the equal branch for splitting or disappearance under perturbations, then release repeated overlap values separately to locate the assumptions responsible for pairing and finiteness.
