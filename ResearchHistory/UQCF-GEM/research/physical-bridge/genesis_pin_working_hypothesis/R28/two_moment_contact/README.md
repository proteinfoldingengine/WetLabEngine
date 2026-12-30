# Two moment compatibility fails at the calibrated benchmark

F16/Q02-R28-TWO-MOMENT-CONTACT · 26 December 2026. [Frozen prospective scope](https://github.com/proteinfoldingengine/WetLabEngine/commit/9fd8bacda06208faf38a0737cd08cae21543b67b) · [reservation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8103539577). Depends on [ref310](https://github.com/proteinfoldingengine/WetLabEngine/commit/859e0af5a370cd9f6866ee21108bbe0f75a6bdb6) and its [exact review](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8102722729). Conditional mathematical obstruction. Exact independent review pending.

## Claim and domain

Use standard finite complex quantum kinematics and the calibrated five-ray Gram chart of ref310, ordered h,y,z,a,b, with the original endpoints and eight other complex overlaps prescribed by the baseline. Allow an arbitrary complex change of G_hy, and an arbitrary real change of G_yz in the calibrated gauge. This includes both signs, every phase of the first correction and all occupied ranks. At v=851/2048 there is no positive semidefinite completion that simultaneously preserves the initial quadratic and cubic traces. Therefore there is no all-arc path under these constraints, even with rank five allowed. The benchmark was selected prospectively from the preceding work.

## Pointwise reduction

At any interior point use the fixed pivot P on z,a,b. Let p=G_hy>0, q=G_hz, z0=G_yz>0 denote the baseline real entries. Write modified edges p−x−iy and z0−r with x,y,r real. Set Q=Σ G_yj G_jh over the three other indices before the change, a0=Re Q and b=−Im Q. Put K=Re(qp+G_za conjugate(G_ya)+G_zb conjugate(G_yb)), and e=(Tr(G_baseline³)−Tr(G_initial³))/6. In this chart baseline quadratic trace is constant. Expanding the trace identities gives exactly

    x²+y² = 2p x + 2z0 r − r²
    (a0−qr) x + b y = e−Kr.

The second equation follows by substituting the first into the cubic restoration equation. In particular the mixed term in the cubic drop is −6qrx. The quadratic equation is a circle centered at C=(p,0) with squared radius U=p²+2z0 r−r². Let N=(a0−qr,b), n=|N|², m=e−Kr−N·C and D=nU−m². Here b>0. If D<0 no solution exists. Otherwise all solutions are C+(mN±sqrt(D)(−N_y,N_x))/n. At D=0 the two coincide.

For these points let σ>0 be the baseline squared hinge residual, A=p−qs/t, H=(P⁻¹)_00 and j=(G_hP P⁻¹)_0 as in ref310. The exact determinant of the two-dimensional Schur block is

    T = 2σ r s/t + 2Aσ x − σr² H − |−x−iy+rj|².

The pivot is positive in the interior and the first Schur diagonal is σ. Thus a candidate is PSD exactly when T≥0, with rank four at T=0 and rank five at T>0. This is a necessary and sufficient pointwise test on the specified real-second-edge chart. Necessity of |z0−r|≤1 follows from the two-label principal minor, so every PSD candidate lies in [z0−1,z0+1].

## All-real benchmark certificate

At v=851/2048, the physical adjustment interval lies strictly within [−1/80,2]. The replay checks positivity of the pivot and σ and nonzero b. A deterministic dyadic interval cover, using outward rounding at 70 decimal digits, excludes this entire larger interval. On 2 leaves D<0. On the other 75 leaves, for every point with D≥0, both possible T values are strictly below −1/100. The square root enclosure intersects the discriminant interval with the nonnegative axis. Exhaustiveness is provided by subdivision of the entire closed rational interval. The result does not rely on the exploratory scan or on assuming a small correction. A fixed 257-node diagnostic scan before certification indicated both branches were negative. No random seed.

The separate symbolic check expands full 5×5 traces with unrelated fixed rational complex anchors and arbitrary corrected real variables, checks the mixed term, and derives the circle-line subtraction independently. Six high-precision full-matrix diagnostics at r=0,±1/100 verify both moments, negative eigenvalues, the determinant identity and covariance under permutation and conjugation. The uncorrected chart provides a PSD control for dropping the cubic condition while preserving the quadratic trace. Ref310 supplies the converse relaxation: when exact quadratic retention is dropped, rank-four cubic-restoring completions exist, and preserve eight other fidelities. The identity on the fixed aligned tuple preserves every comparison and cannot traverse the supplied chart.

## Scope and next test

The obstruction depends on the calibrated arc and the requirement that the second changed overlap stays on its baseline real line, an invariant relative-gauge statement when the comparison data and their representatives are transformed together. The two moments are aggregate constraints, not complete global information preservation. No impossibility for a freely complex second correction, for a different arc, or for arbitrary information-preserving dynamics is established. No reference, observation, receiver, transition or physical occurrence follows. Strongest next test: at the same benchmark release the second complex phase, solve the two-moment feasibility condition again, and distinguish a phase freedom from a genuinely required additional comparison. Falsifier: any PSD matrix inside the pinned real-second-edge benchmark satisfying both trace equalities and all fixed entries.

Run `python3 verify.py` and `python3 independent.py`; environment and output in REPLAY.txt.
