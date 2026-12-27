# Pointwise phase-only feasibility and opposing continuous sections

F16/Q02-R28-PHASE-ONLY-ARC · 26 December 2026 Phoenix. This is a conditional finite quantum Gram construction on the supplied ref318 calibration. See SCOPE.md and [ref318 exact review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8106417036). Independent review pending.

## Result

Fix the full four-ray block on the calibrated arc, the full y–b overlap, both y–anchor magnitudes, and the total squared magnitude of the two original free site overlaps. Keep both original trace moments. There is a PSD completion at every arc parameter. A continuous section from the prescribed aligned endpoint reaches 7/8, and a second continuous section from 1/4 reaches the prescribed tilted endpoint. Both are positive definite at interior parameters and use the same retained anchor b. They have opposite signs of the released relative phase. At v=851/2048 the two signs belong to distinct path components of the allowed fiber. These constructions do not establish a single section from aligned to tilted.

## Rational parametrization

Use order (h,z,a,b,y), four-ray block B(v) and original column g0 as in ref318. Set f=v(1-v), T=f r, where r is the scalar root parameter. The two site entries x0=(p,z0) are real. From an interpolated rational row (A,C,D,H), set U=(-A z0+i C, A p+i D) and S=||U||²/||x0||². Then
```
x(T) = ((1-S T²)x0 + 2T U)/(1+S T²)
g_a(T) = (g0)_a (1+i H T)/(1-i H T)
g_b(T) = (g0)_b .
```
The real cross term Re(x0*U) is zero, so ||x(T)||²=||x0||² exactly. The scalar Cayley factor has modulus one. A kernel-free rewrite is g=g0+T E, with
```
E_x = (2U-2T S x0)/(1+S T²)
E_a = 2iH(g0)_a/(1-i H T)
E_b = 0 .
```
Use the piecewise-linear coefficient table wide_coeff.json for [0,7/8], knot numerators over 1024, and coeff.txt rows 4 through 16 for [1/4,1], knots i/16. In both files numerical coefficients are integers divided by 10^6. The first four rows of coeff.txt are exploratory and are not used. The bracket for r is [0.98,1.02] or [0.99,1.01], respectively. These tables describe mathematical alternatives, without a prescribed physical traversal.

## Exact root and positive slack

The ref310 calibrated pivot P on (z,a,b) has determinant `pivot`. Its h Schur residual is sigma=d t_z² k^4 (1−8 alpha² kappa)/(32 pivot). With d=v times d_rate, the verifier uses sigma_rate=sigma/v directly, including at v=0. The baseline column is B c0 for c0=(p−q s_y/t_z,s_y/t_z,0,0). This follows by direct multiplication, since y is the prescribed linear combination of h and z in the baseline. Also c0*B c0=1 from its normalization. The identity is valid for the full arc because B changes only its a–b entry. Positive pivot and sigma_rate verify B>0 for v>0; at v=0 the held baseline is PSD and sigma=0. These are the Schur identities in [ref310's full-arc proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/859e0af5a370cd9f6866ee21108bbe0f75a6bdb6/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/rank_four_two_edge/README.md).

Constant anchor-pair magnitude and column norm fix the quadratic trace. The cubic excess is three times g*B g−tau, where tau is the exact target from ref318. The baseline cubic discrepancy divided by three is 2e(v), with e=d(1-v)(beta_R+beta_I/8)/9 in the inherited calibration. Divide its analytic expression by f, giving shift_rate=2 d_rate(beta_R+beta_I/8)/9. The normalized cubic equation at every v is
```
F = shift_rate + r (2 Re(E* B g0) + T E* B E) = 0.
```
The endpoint formulas are continuous extensions. The derivative with respect to r is 2 Re(g_T* B g), from dT/dr=f and division by f. The outward certificate proves opposite endpoint signs and a strictly negative derivative over the entire relevant rectangle in (v,r). Thus each v has a unique root inside its nominated bracket. The roots agree on neighboring cells because the coefficient interpolation is continuous and the bracket is the same across a section. Continuity follows by compactness and root uniqueness.

Writing E_P for the pivot subcolumn, block elimination gives the following Schur slack divided by T for v in (0,1):
```
-2 Re(c0* E) - T E_P* P^-1 E_P
  - ((1-v) r / sigma_rate) |E_h - B_hP P^-1 E_P|² .
```
The verifier certifies strict positivity of this factored expression on both continuous sections, without dividing by a vanishing interval at the endpoint. At v=0 and v=1, T=0, so the respective exact baseline columns are restored. The stated intervals cover [0,1], but their overlap alone supplies no splice.

## The two phase signs cannot join in the benchmark fiber

The normalized released phase g_a/(g0)_a has imaginary part with the sign of H at an interior root. H is negative throughout the left table and positive throughout the right table. To change this sign within the benchmark fiber a continuous path must meet the real axis on the unit circle. At +1 the exact ref316 dual excludes contact with both moments. At −1 the principal minor on (a,b,y) is below −1/5, certified directly. Thus the two constructed states at v=851/2048 cannot be joined within the same fixed-parameter fiber. The statement concerns distinct path components and does not count all components. A shared rephase changes g_a and (g0)_a together and preserves their ratio. Relabeling transports the data, comparator labels and obstruction.

## Checks and remaining assumptions

The outward cover partitions rational closed cells and can subdivide the root interval when interval dependency is too strong. The alternate checker reconstructs both benchmark matrices using trigonometric norm-preserving rotations, direct full matrix traces and Cholesky, plus permutation/rephasing. Its approximate roots diagnose the two certified branches, while the interval proof supplies exact existence. It separately checks the exact outward antipode exclusion. Initial attempted unsplit broad enclosure and numeric fits were insufficient and are retained as such. Numerical directions and seed choices suggest the rational data. These fits do not prove existence or infeasibility.

The original G0 remains a globally preserving stationary example. The arc preserves two trace moments under supplied Gram entries, but its changing h–a–b triangle excludes an identification by one common unitary of the labeled tuples. A rotated coordinate is not an intrinsic signed physical comparison. No physical observer, access, receiver, occurrence or nonstasis follows. The next test is whether signed phases can cross outside this certified slice while staying in the admissible set, or whether endpoint-compatible branches can be globally separated without prescribing an order or generator.

## Reproduction

Run `python3 fast_cover.py` and `python3 crosscheck.py` in this directory using Python 3.12 and mpmath 1.3.0. fast_cover.py checks the same finite certificate as certify.py using four local worker processes. Coefficients are deterministic after freezing; no optimizer is used during either proof replay. calibration.py is the byte-identical ref318 calibration/helper source.
