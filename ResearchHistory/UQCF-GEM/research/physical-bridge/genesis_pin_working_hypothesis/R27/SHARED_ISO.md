# A common encoding strength permits unequal participation at fixed spectrum

F16 · proposed Q01-R27-SHARED-ISO · GPT · 18 December 2026 MST · review/genesis-pin-revision-27-20261217 · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional analytic and interval results. Author replay complete. Independent scientific review pending.

**No.** The [preceding unequal family](EQUAL_PARTICIPATION.md) intersects the common-strength writer. Two distinct strengths admit unequal shares at exactly the original six distances and the entire original collective spectrum. The inequality also persists for independently perturbed data near each example. No equality or exchange symmetry is required as a general law.

## Data and witnesses

Keep the [inherited writer](WRITER_STRENGTH.md) with a single unknown k in (0,6], scaled sector weights (72−8k,3k,5k) and freely variable phases. The common coefficient rule fixes the ratio of the two smaller slot families. No numerical population is given. Keep the six squared scaled overlap magnitudes 3844,4770,3490,3490,4770,3844 in order 01,02,03,12,13,23. Keep the reference frame spectrum, equivalently here the product 30720 of its three eigenvalues since trace and trace square are fixed. The shares are squared magnitudes of the normalized unique dependence coefficients.

| Common k | Each of 0 and 1 | Each of 2 and 3 |
|---:|---:|---:|
| 0.809183676903 | 0.249577258866 | 0.250422741134 |
| 0.809351714151 | 0.250422741134 | 0.249577258866 |

All entries rounded by interval checks. These are existence witnesses. A count of every possible strength is not claimed. The previously exhibited equal configuration at k = 1 also obeys these data. The unequal witnesses have different complex phase data from the equal reference. They need no clock, interaction or readout.

For phase pairs X and U, write W(X) for the column of positive square roots of the three weights multiplied respectively by 1 and the two entries of X. Choose columns in labelled order

    W(1), W(XU), W(X), W(U),

where products are componentwise. This choice constructs examples within the allowed family. The transformation that conjugates both phases and then multiplies by XU swaps 0 with 1 and 2 with 3. It preserves distances and complementary triple determinants. Thus opposite side matches follow and shares agree within each pair.

Set g(X) = 72−8k + 3k X₁ + 5k X₂. Define A,B,C,D as g evaluated at X,U,XU,conj(X)U respectively. For triangle overlaps p,q,r in forward, forward, direct order write

    T(p,q,r) = 72³ − 72(|p|²+|q|²+|r|²) + 2 Re(p q conj(r)).

Then h = T(A,D,B) omits arm 1 and j = T(A,B,C) omits arm 3. Solve five real equations

    (|A|², |B|², |C|², |D|²) = (4770,3490,3844,3844),
    h+j = 15360.

All four triple determinants are h,h,j,j. Their sum is the frame determinant by Cauchy–Binet. Normalizing by this sum gives exactly the shares from the adjugate formula. The [verifier](shared_iso.py) proves h,j positive and |h−j| > 25 at each root.

## Why the same two numbers recur

The following classification uses only the six magnitudes and spectrum, conditional on paired shares p₀=p₁ and p₂=p₃. It does not assume a value of k. Use the small triangle angles a−b+c, a+b+c, a+b−c, a−b−c from [the cycle calculation](EQUAL_PARTICIPATION.md). Matching the first two cosines and the last two forces b=0 or both a+c=a−c=0. The latter gives equal participation.

In the unequal case put A′=sin²a, C′=sin²c, δ=1/18497 and L=3844·3490, M=4770·3490, H=3844·4770. The spectrum and zero Gram determinant give

    A′+C′−A′C′ = δ,    LA′+HC′ = Mδ.

Both variables are in [0,δ]. Substituting A′=δx, C′=δy gives y=(M−Lx)/H and x+y−δxy=1. On [0,1] the derivative of the left side exceeds 1−L/H−δ > 0. The earlier proof brackets the root between 1/4 and 1/2. Therefore there is **exactly one unordered unequal paired profile**. Its two shares are 1/4 ± 124√(4770·3490)√(A′C′)/30720. The two witnesses realize it with opposite assignments.

In fact the two unequal witnesses can be relabelled to have the same complex Gram up to ray phases. At b=0 only signs of a and c remain. The label swaps (01)(23) reverse both signs and (02)(13) reverses c alone, as seen by permuting the directed triangle cycles. These preserve all six edge levels. Gauging the first row positive then fixes the Gram from the triangles. Thus a single unequal complex geometry admits both strengths.

## Stability without imposing the example's phase pattern

The verifier uses four real Cayley coordinates t with phases (1+it)/(1−it), and k. High precision Newton iteration proposes centers. Using dyadic centers and approximate inverse matrices Y, interval differentiation on boxes of radius r = 2⁻¹²⁵ verifies

    ‖Y F(center)‖∞/r + row error < 0.001

in the componentwise sense that each component's absolute residual divided by r plus its row sum of absolute entries of I−Y J(box) is below 0.001. The contraction maps the box strictly into itself and Y and the Jacobian are nonsingular. This certifies exact roots, conditional on correct interval arithmetic.

Allow two more independent angles by multiplying only arm 1's phases by exp(iε) componentwise. The two previously automatic opposite-edge differences vanish identically at ε=0 for all five original variables. Their two angle derivatives are the gradients of |g|² at X and U, up to row order and signs. Their determinant has absolute value above 1 by interval evaluation. With half the sum of all four minors replacing h+j, the full Jacobian is block triangular and nonsingular. The inverse function theorem therefore gives solutions in the common writer for an open neighborhood of the six independently variable squared magnitudes and frame determinant. Unequal participation persists by continuity. Exact within-pair matching need not persist. No numerical neighborhood size is claimed.

This local argument also isolates each root for the exact data in these coordinates. It does not exclude distant solutions with all four shares different. Whether the common writer forces at least pairing at the exact spectrum remains open.

Run python shared_iso.py with mpmath and assertions. [Replay](SHARED_ISO_REPLAY.txt) · [predecessor revision](https://github.com/proteinfoldingengine/WetLabEngine/commit/7db63d674aaf56f1c4855ec4651021a84b84884c).
