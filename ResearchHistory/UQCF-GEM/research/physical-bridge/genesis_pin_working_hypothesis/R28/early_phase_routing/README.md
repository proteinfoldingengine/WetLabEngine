# Early phase exclusion and an opposite-sign path in a later fiber

F16/Q02-R28-EARLY-PHASE-ROUTING · 26 December 2026 Phoenix. [Prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/commit/89a11d0c439a6a65c4059924cd633532087bc99e), [ref320 two sections](https://github.com/proteinfoldingengine/WetLabEngine/commit/44230944dfdab19cc75c88c252320589e2290010), [ref322 endpoint signs](https://github.com/proteinfoldingengine/WetLabEngine/commit/fa5cfd99c326ca7f09630c214049cfdfdb048b42), [ref324 late separator](https://github.com/proteinfoldingengine/WetLabEngine/commit/8e0b8b82ac86b0bb06b663eba3a9302d1b3702af). Conditional computer-assisted theorem within finite-dimensional complex QM. Author verification only.

## Results and reachability consequence

Use the supplied five-ray calibration, fixed four-ray block B(v), fixed y–b entry, both y–anchor magnitudes, joint squared two-site weight and both original trace moments. Use normalized anchored phase z=g_a/(g0)_a, of modulus one. Every PSD completion for v in [1/16,1/8] has Im(z)<0. The real phase values ±1 remain impossible throughout [1/16,7/16]. Consequently any continuous section over the calibrated interval has negative phase over [1/16,7/16]. It cannot join the previously certified positive tilted-end section over its overlap [1/4,7/16], which includes the original benchmark. This argument requires continuity, not differentiability. Positive and zero local slopes at v=0 in ref322 are compatible with this result.

At the later fixed fiber v=3/4, there is a continuous positive-definite path through z=+1 with both original moments retained, joining phases of opposite signs. Thus sign change is possible in an interior fiber before the late slab. No relationship is proved between this path and the particular aligned-connected or tilted-connected branches. Full-arc existence remains open.

## Early exclusion proof

Write G=[[B,g],[g*,1]], g=(x,a), x the two free site entries, a the two anchors. B>0 so the positivity budget is g*B^(-1)g≤1. Need x*x=N and g*Bg=τ where τ=(Tr(G0³)−Tr(B³)−1)/3−||g||², with ||g|| fixed. The implementation uses the reviewed identity τ=g0*Bg0−v(1−v)J(v). With s in {+1,−1}, λ real and μ≥0, feasibility implies
`s g*Bg ≥ g*J_C g+λ(x*x−N)−μ`,
where J_C=sB+μ(2C−CBC) and C is any Hermitian approximation to B^(-1). This follows from B^(-1)−2C+CBC=(I−CB)B^(-1)(I−BC)≥0. C is chosen once at a dyadic midpoint and used as a constant on its cell.

Partition the site Hessian H=(J_C)_xx+λI. Fix the central site map X solving H_mid X=−(J_C)_xa,mid and put V=[X;I]. For a given anchor column a, complete the square in x−Xa. If H>ρI, the minimum over x is bounded below by a*K a−λN−μ where K=V*J_C V+λX*X−L*L/ρ and L=HX+(J_C)_xa. The code checks ρ>0 by outward Sylvester minors. It evaluates shifts of the sole varying B_ab entry before contraction to control cancellation. Once a=(z(g0)_a,(g0)_b), the positive margin a*K a−λN−μ−sτ has the form c+Re(conj(z)w). The negative of the anchor principal determinant is another sufficient exclusion of the same form. Every point needs at least one positive outward margin; different dyadic cells can use different valid duals.

Parameterize the entire closed upper semicircle once by z=((1−t)+it)/((1−t)−it), 0≤t≤1. Multiplying the margin by the positive denominator gives the explicit quadratic c((1−t)²+t²)+Re(w)(1−2t)+2 Im(w)t(1−t). Dyadic interval checks cover every angular cell on each v cell. At real phase ±1 evaluate t=0,1 alone on the longer band. Coverage guards reject missing, duplicated and substituted cells. A direct inverse with Bernstein bounds checks both early endpoint slices independently of the centered inverse envelope.

## Fixed-fiber sign change and controls

At v=3/4, reuse the norm-preserving Cayley map from ref320 with rational direction (−532549,−706160,−519471)/10⁶ and H∈[−1/100,1/100]. For each H the outward proof gives opposite cubic discrepancy signs at r=97/100 and 103/100, strictly decreasing cubic across the entire root bracket and positive factored Schur slack. Existence, uniqueness and compactness give a continuous root as H varies. Its phase equals (1+iq)/(1−iq), q=H v(1−v)r, with r>0, so the path passes exactly through +1. The alternate code directly reconstructs three full Grams with trigonometric site rotation, matching both moments and testing positive eigenvalues, relabeling and simultaneous rephasing. These are point checks, distinct from the interval proof of the whole local phase path.

At v=1/16, dropping the quadratic trace, equivalently releasing the fixed joint site weight, restores a cubic contact with the original phase z=1. The original anchor-fixed column is PSD and puts the cubic above target. The conditional ellipsoid center B_:a B_aa^(-1)a has a strictly positive full Gram and cubic below target. The affine segment preserves the fixed anchors and gives exact cubic contact by continuity. This violates the quadratic constraint by the early theorem. The inherited negative feasible section is a comparison throughout the early band; the exclusions are not empty-fiber assertions.

Stationary identity on the original tuple remains admissible. The constrained geometry has a supplied chart, endpoints and calibrated phase reference. Matching two traces does not imply common-unitary realization, a physical observer reference, process, time or onset. A useful next test is to certify a connection from the aligned-start component at 7/16 to the 3/4 sign-switch component, or give a new component obstruction before that slice; sign alone is insufficient.

## Replay

Python 3.12 and mpmath 1.3.0. From this directory run `python3 early_separator.py point`, `python3 early_separator.py`, `python3 early_separator.py sign`, `python3 check_early.py` and `python3 sign_switch.py` in that order. The early phase-band cover has 149 v cells and 9,677 angular cells, and the real-phase cover has 485 v cells. The inherited support files are byte-identical to ref324. The exploratory files require SciPy and NumPy and do not establish the result.
