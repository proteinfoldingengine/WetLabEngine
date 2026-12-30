# A continuous complex hinge path with lower peak fidelity loss

F16/Q02-R28-COMPLEX-HINGE-CONTINUUM · 26 December 2026 · author proof pending exact-version independent review. [Frozen scope](https://github.com/proteinfoldingengine/WetLabEngine/commit/18a77a3309e219823c929cfad6edf78a690dede0) · [reservation](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8098855803). Depends on [ref305](https://github.com/proteinfoldingengine/WetLabEngine/commit/fb7ac2b073a2960f14a2b4c0e47cc1770c0a1090), its calibrated ref303 arc, and [Grok's prior pointwise phase comparison](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8097825862).

## Claim and domain

Use the same normalized five-ray finite complex Gram chart, two endpoints and complete fixed-table baseline arc as ref305. Change only the complex hinge-to-y overlap. There is a continuous PSD path with unchanged full cubic trace and nine pairwise fidelities, and with occupied ranks 3→5→4. Its peak fidelity loss is in (0.016096321, 0.016096322), about 6.3% below ref305's real-only peak. The formula is an existence witness and upper bound within this comparison. It leaves global optimality open.

## Proof

Retain ref305's notation: p=G_hy, q=G_hz, y=(p−qs/t)h+(s/t)z, A=p−qs/t>0. Parameterize the baseline arc by u=1+8i+d(1−iκ), d=(16κ−2)/(1+κ²), 1/8≤κ≤−Re B/Im B, with G_ab=u/9 and |u|=sqrt(65). Put E=Tr(G_baseline³)−Tr(G_start³)=(2/3)d(Re B+κ Im B) and ρ=1−8|α|²κ. Let Q=Σ_j G_yj G_jh, summing over z,a,b. Those overlaps are fixed, so Q is constant.

1. Change G_hy by w=−η(1+i/2) and G_yh by its conjugate. Enumerating the repeated-index and distinct-triple terms of the trace gives the cubic difference from baseline as 6[2p Re w+|w|²+Re(wQ)]. Thus with J=5/4 and L=2p+Re Q−Im Q/2, the full cubic is restored by the continuous root η=E/[3(L+sqrt(L²−2JE/3))]. The denominator is positive everywhere. The endpoints have E=0 and η=0.
2. Pivot on (z,a,b) with determinant D_z>0 on the open arc. Ref305 gives squared hinge residual σ=t²k⁴dρ/(32D_z) and other residual A times the hinge residual. The new Schur block has diagonal entries σ,A²σ and off-diagonal entry Aσ+w. Its determinant is η(2Aσ−Jη). Thus 0<Jη<2Aσ suffices for full rank and positivity.
3. Uniform certificate. Divide the inequality by d>0 before bounding it. The supplied radical-axis calibration gives A>0.16069, ρ>0.29864, D_z<0.16111, Re B+Im B/8<0.11794, L>1.21787 and sqrt(L²−2JEmax/3)>1.16554. The D_z bound uses |u|=sqrt(65) and an absolute upper bound for the mixed triple. Consequently Jη/d<0.013746<0.013789<2Aσ/d. The inequalities apply arbitrarily near either endpoint. The endpoints retain their original ranks. Continuity of the positive Gram square root gives a five-dimensional ray realization.
4. The loss is ΔF=2pη−Jη². Since η increases with E and η(Emax)<p/J, ΔF is increasing in E over the entire domain. Substitute the established exact Emax=(2/3)sqrt(65)|B|−(2/3)(Re B−8 Im B). For stable enclosure, evaluate as (2/3)(Im B+8 Re B)²/[sqrt(65)|B|+Re B−8 Im B]. The script certifies the exact peak bracket above without sampling it.

## Controls and premise ledger

- Direct matrix controls use sixteen uniform subintervals and two extra endpoint-near nodes; evaluate powers directly and inspect PSD, ranks, unchanged fidelities, opposite phase handedness and joint conjugation plus relabeling. These are deterministic checks supplementary to the interval proof. Removing the complex change recovers the baseline cubic excess in every tested interior node. Removing the imaginary component and restoring the cubic recovers the ref305 route. Complex conjugating the entire chart conjugates both Q and w and leaves the inequalities intact. A common relabeling transports the chosen edge.
- The supplied data are the calibrated ray chart, selected hinge edge, fixed baseline arc and shared cubic constraint. The derived objects are the continuous feasible path, its lower peak and a uniform positivity margin. This is not a basis-free prescription selecting a physical reference. The pure states are mathematical alternatives. This path changes Tr(G²) in the interior, since exactly one fidelity varies. Cubic preservation alone therefore supplies no isospectral or global-unitary map of the ray tuple. The full tuple's stationary identity remains admissible under the static premises.
- Strongest falsifier: a sign/orientation error in the trace expansion, or an interior κ that defeats the uniform Schur bound for the frozen calibration. The next mathematical distinction is a lower bound on the minimax loss over all phase changes on this edge, followed by a test of whether relaxing the fixed-table premises changes that bound. No native occurrence, actual comparison effect, receiver, timing, initiation or adopted thesis change follows.

## Replay

Run `python3 verify.py` with mpmath and SymPy. See `REPLAY.txt` for the captured author output. The bounds are outward-rounded interval enclosures of explicit radicals, followed by exact symbolic and analytic identities.
