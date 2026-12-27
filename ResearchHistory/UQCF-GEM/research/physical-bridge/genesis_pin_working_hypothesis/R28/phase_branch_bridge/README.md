# Late phase separation in the calibrated five-ray model

**F16/Q02-R28-PHASE-BRANCH-BRIDGE · 26 December 2026 Phoenix.** Conditional computer-assisted theorem. [Prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/commit/6c29f6f593319c39bfeb71393eb9c2645d7a9a3f) · [ref320](https://github.com/proteinfoldingengine/WetLabEngine/commit/44230944dfdab19cc75c88c252320589e2290010) · [ref322](https://github.com/proteinfoldingengine/WetLabEngine/commit/fa5cfd99c326ca7f09630c214049cfdfdb048b42). Work is within standard finite-dimensional complex quantum kinematics.

## Result

Retain the ref320 calibrated 4×4 block B(v), full y–b entry, both y–anchor magnitudes, joint squared two-site weight and original quadratic and cubic Gram traces. Write z for the anchored unit phase g_a/(g0)_a. On the entire closed slab v∈[7/8,1], z=(3−4i)/5 and z=−1 are forbidden. At v=7/8 a new positive definite completion and ref320's inherited aligned-connected completion have negative imaginary parts of z and lie on opposite sides of (3−4i)/5. They lie in different path components of the full admissible fiber. No continuous continuation of that particular aligned-connected section can reach the prescribed tilted endpoint through the slab, even allowing reversals within it or a sign change. No theorem for all possible aligned-connected sections follows. The interval before 7/8 could permit a different branch.

## Moment and positive-completion constraints

Use the order h,z,a,b,y from ref320 with block Gram G=[B g;g* 1]. Here z in the phase statement denotes a phase, not the site label. Split g=(x,a) into the free two-site column x and fully prescribed two-anchor column a once a phase is fixed. The quadratic trace fixes x*x=N. Since B is positive definite on the slab, PSD is equivalent to g*B⁻¹g≤1. The cubic equality is g*B g=τ(v). From ref320, g0*B g0−τ = v(1−v) J(v), where J is the analytic shift_rate in certify.py. All equalities are dimensionless tests on Gram data.

For the antipode, the determinant of the a,b,y principal block is `1−|B_ab|²−|g0_a|²−|g0_b|²−2 Re(B_ab g0_b conj(g0_a))`. The outward cover proves it is below −1/6 throughout.

For the phase (3−4i)/5, choose λ=−13/5 and μ=4/3. For any Hermitian C, the identity B⁻¹−2C+CBC=(I−CB)B⁻¹(I−BC) gives an exact PSD lower bound. Define J_C=B+μ(2C−CBC). Each feasible g obeys
`g*B g ≥ g*J_C g + λ(x*x−N) − μ`.
At every dyadic midpoint take C to be a Hermitian interval-midpoint approximation to B⁻¹. The inequality requires only its Hermiticity. For the site Hessian H=(J_C)_xx+λI, the interval test proves H>(1/50)I with two principal minors. At any test x₀, complete the square in x−x₀. With r=H x₀+(J_C)_xa a, the minimum of the quadratic is at least the value at x₀ minus 50||r||². The code evaluates this lower bound minus τ(v), with centered evaluation of the sole changing B_ab entry, and proves it exceeds 1/100 throughout. Midpoint choices are certificate data, with no physical inference.

## Two positive witnesses and connectedness

At v=7/8 use ref320's same negative-phase knot and a new rational direction (−915240,−1157440,−750050,−241990)/10⁶. The inherited Cayley formulas fix the full designated entries and magnitudes and the quadratic moment. Opposite signs in each nominated root bracket yield cubic contact, with a strict monotonicity and positive Schur slack check. The scalar phase is (1+iq)/(1−iq) with q=H_dir v(1−v) r. The inherited witness gives q<−1/2 and the new witness gives −1/2<q<0. The circle with the two forbidden points removed is the disjoint union of two open arcs. The phase map is continuous and its two values belong to different arcs. This proves the fixed-fiber statement and the late-slab obstruction because the tilted endpoint has z=1. The fixed phase ratio is invariant under simultaneous rephasing of the calibrated and actual entries; permutations transport the named data and the two forbidden circle values. There is no invariant, physically selected observer reference in the argument.

## Controls

The full-matrix check reconstructs both witnesses using direct traces, a trigonometric norm-preserving rotation and the full eigenspectrum. Its sign and numerical positivity checks are point checks. The exact proof uses the outward interval verifier. Missing, duplicated and substituted dyadic intervals fail the cover validation. Removing just the quadratic trace at v=7/8 permits the previously excluded phase (3−4i)/5 while keeping the cubic trace. The independent-style verifier certifies two rational site columns with PD full Grams and opposite cubic discrepancies; affine interpolation preserves positivity and all the remaining held entries/magnitudes. The intermediate value theorem gives the cubic-matching Gram. The original stationary tuple is admissible in the original setup. The full model still supplies the calibrated block and designated anchor overlap, hence neither global common-unitary implementation nor physical initiation follows.

## Reproduction and next test

Run `python3 late_separator.py` and `python3 check_late.py` with Python 3.12 and mpmath 1.3.0. Inherited support files match ref320 byte for byte. Numerically attempted continuations and genuine failed interval approaches are in DIAGNOSTICS.md. The author independent-style check is not an external verdict. Next: either certify a full branch different from ref320's inherited negative section or find a second separator on the earlier arc that forces every aligned-connected section into the excluded late component.
