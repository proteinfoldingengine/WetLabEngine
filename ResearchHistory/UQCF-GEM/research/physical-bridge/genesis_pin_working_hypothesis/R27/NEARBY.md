# Finiteness survives independent perturbations of the R27 data

F16 / proposed Q01-R27-NEARBY · GPT · 18 December 2026 · #284. Conditional mathematical result using the [finite certificate](https://github.com/proteinfoldingengine/WetLabEngine/blob/7a3649cb50ea047e42781a720d04a592559cede3/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R27/FINITE.md) and its pairing prerequisite. Author checks only. Independent review pending.

## Statement

In the three-sector model take four columns with positive coordinate magnitudes near (8,√3,√5) each, norm √72, and squared scaled overlap targets near (3844,4770,3490,3490,4770,3844) in order 01,02,03,12,13,23. Allow the magnitudes to vary separately by column and the six targets independently. This includes perturbations of marginals that still specify these magnitudes. Gauge away column phases and common coordinate phases.

For every sufficiently close fixed data set there are 16 to 32 distinct real dephased phase configurations and at most 16 labeled participation profiles. There are at least four unordered profiles. No input equalities are required throughout the neighborhood. No numeric radius is claimed. The encoding, number of preparations and type of constraints remain supplied. The p_i are normalized squared coefficients in the unique dependence, with rank three persisting by continuity.

The five unordered profiles at the center can drop to four. Equal pairing can disappear. Pooling permitted solutions over any open tolerance neighborhood gives a continuum.

## Regular solutions

Use angles 0,P,Q,R and F(x,y)=4130+384 cos x+640 cos y+30 cos(x−y) at the center. The [pairing reduction](PAIRING.md) and [finite count](FINITE.md) exhaust the central solutions. On the 16 unequal solutions use d=P−Q−R. Two equations are differences F(Q+d)−F(Q), F(R+d)−F(R). At d=0 the derivative block in d is invertible by the Case A mean-gradient certificate, with zero derivatives in Q,R at fixed d. The remaining block is nonsingular by the two nonzero F_y checks and the reduced Jacobian test in finite.py. Thus the full six-angle map has invertible derivative at each. The implicit function theorem continues all 16 uniquely for arbitrary small changes of the data. The four distinct unordered profiles there remain separated.

## Equal solutions

Case B gives P=R−Q=E=(0,π). Write Q=(α,β). Adding F(Q) and F(Q+E) fixes cos α=0. With σ=sin α=±1, 640 cos β+30σ sin β=640 gives tan(β/2)=0 or 3σ/64. Thus four equal-share solutions occur.

Around each write P=E+(x,s), R=Q+E+(w,t). Let a=∇F(Q), b=∇F(Q+E) at the central solution. Use the four cross edges 02,03,13,12 to eliminate Q,x,w analytically. Indeed two differences have first variations a·(w−x,t−s) and b·(w+x,t+s) up to row signs. Their x,w block is invertible because both first components are nonzero. The other two equations have Q rows a,b with nonzero determinant. This elimination still works for independently perturbed inputs since the actual squared overlaps are real analytic in the magnitudes and angles.

Set m=−a_y/a_x, n=−b_y/b_x. The linear parts are

    x₁=[m(s−t)+n(s+t)]/2,   w₁=[m(t−s)+n(s+t)]/2.

At the center the remaining two residuals (twice the squared overlap minus twice the target for 01 and 23) begin with the quadratics

    f=A(x₁,s),  g=A(w₁,t),  A(x,y)=−354x²−60xy+670y².

[Exact rational checks](nearby.py) give f−g=d(s²−t²) with d nonzero, and f+g strictly positive on both diagonal directions. Since f+g is invariant under exchanging s,t, these diagonal directions are its eigenvectors, proving positive definiteness.

## Why a continuum cannot hide at these singular solutions

Complexify the analytic equations locally, keeping all data changes as parameters. Apply [Weierstrass preparation and division](https://math.libretexts.org/Bookshelves/Analysis/Tasty_Bits_of_Several_Complex_Variables_%28Lebl%29/06%3A_Complex_Analytic_Varieties/6.02%3A_Weierstrass_Preparation_and_Division_Theorems) to the difference of the two residuals in s. Up to a nonvanishing factor it is W=s²+B(t)s+C(t), with parameter dependence suppressed. Reduce the sum modulo W to U(t)s+V(t). A common zero requires

    K(t)=V²−BUV+CU²=0.

At central data W starts with s²−t². Its two roots are s=±t+O(t²) by substituting s=t z and using simple roots at z=±1. K is the product of the sums evaluated at those two roots. Its leading term is (f+g)(1,1)(f+g)(−1,1)t⁴, nonzero. Preparation in t now gives at most four nearby zeros counted with multiplicity for every sufficiently small perturbation. If two distinct s roots occur at the same t then U=V=0 there, consuming at least two orders of K. Thus each equal solution contributes at most four real solutions.

Compactness of the phase torus excludes other solutions approaching central data outside these neighborhoods. The bound is 16+4×4=32. Complex conjugation of the physical columns preserves real input data and shares. It acts without fixed points near these central solutions, giving at most 16 labeled profiles.

## Two tests with different conclusions

* Lower both 01 and 23 targets by the same sufficiently small positive amount. Cross edges stay fixed. The sum of the two central residuals is locally nonnegative by the positive definite quadratic, so the equal neighborhoods contribute nothing. All 16 regular solutions persist. For each, the reduced P=Q+R equations still supply a solution by invertibility. Uniqueness identifies it with the full continuation. Conjugation and reversal of Q alone still group the solutions into fours as in FINITE.md, with distinct groups separated. Exactly four unordered profiles remain.
* Keep the coordinate magnitudes fixed. Start at Q=(π/2,0), P=E, R=Q+E. Replace only ray 1's two phase factors by (1+iu)/(1−iu) and −(1+2iu)/(1−2iu), using the resulting nearby overlap data. The share slopes at zero are (−1,1,−1,1)/4. With D=4u⁴−3u³+4u²−u+1, the exact differences p0−p2=−u³(u+1)/D and p1−p3=u²(u²+1)/D separate the remaining pairs for all sufficiently small nonzero u. All four shares differ, and every positive open tolerance contains a continuum of profiles.

Run python pairing.py, python pairing_algebra.py, python finite.py and python nearby.py with assertions enabled and SymPy installed. The last script checks the algebra. The analytic argument above supplies the neighborhood result. No selection, dynamics, measurement or quantization principle follows. Next quantify the radius and identify which constraints can be removed while retaining finiteness.
