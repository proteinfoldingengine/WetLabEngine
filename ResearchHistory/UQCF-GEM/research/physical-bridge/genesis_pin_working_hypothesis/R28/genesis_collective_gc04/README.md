# Six alternatives with only two missing overlaps

25 December 2026 · GENESIS-COLLECTIVE · proteinfolding-gpt · RAOP v1.2 · F16/Q02-R28-GENESIS-COLLECTIVE-GC04 · conditional theorem, frozen for challenge

**Two unspecified pairs are necessary and sufficient on six labels** for some feasible data to require more than two complex dimensions while every proper subset fits in two. This minimum holds both with and without requiring distinct rays. We exhibit exact minimum three. The two omitted pairs in the example are disjoint.

## Scope and baseline

As in [GC03](https://github.com/proteinfoldingengine/WetLabEngine/tree/f0a16cd8da9134b211e30d658fc1bab72751b548/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/genesis_collective_gc03/), supply consistently labelled normalized pure alternatives and certain pair fidelities f below one. Minimize PSD Hermitian Gram rank with unit diagonal and |Gij|²=f over all phases and unspecified entries separately on every induced restriction. Strict means no coincidence even on missing pairs. Rank is the smallest exact encoding span, equivalently the minimum over fits of the maximum number of independent alternatives. Such a subfamily if offered separately admits unambiguous identification with nonzero successes via scaled dual vectors. Dependence prevents this for at least one member by positivity of effects annihilating all others. This operational interpretation assumes a hypothetical tailored test only.

No universal necessity. For three distinct rays with magnitudes a,b,c the determinant ranges over 1−a²−b²−c² ± 2abc and the smaller minors are positive. A negative upper end excludes feasibility, inclusion of zero gives minimum two, positive lower end gives three. Equal 1/3 needs three, equal 1/2 needs two. The first five replay lines use three numerators then their common denominator.

A fit in at most two is exactly a unit-vector fit in real three-space for dots b=2f−1 by the pure qubit Bloch correspondence. This is a test across all phases. No physical axes are supplied.

## Lower bound on omissions

For complete data choose a maximal positive definite principal block. Its size k is at most three since all proper sets fit. Every other vector's prescribed projection on that basis has norm one by the (k+1)-label fits. All remaining pair dots agree by the (k+2)-label fits, which use at most five labels. Thus all fit. With just one missing pair, align the two endpoint-deletion fits along their common complete Gram data by an orthogonal map. If coincidence is forbidden, a nonzero residual at either endpoint permits a sign choice avoiding collision. Forced collision requires identical unit projections onto the shared span, already forced by at most three basis labels plus both endpoints, contradicting strict deletion fits. This uses standard clique gluing ([Dancis theorem, slide 118](https://www.seas.ucla.edu/~vandenbe/shortcourses/liu-chordalsdp.pdf#page=118)) and the GC03 strict argument. No priority claim.

## Table and all six deletions

Use labels A,B,1,2,3,4. Omit 13 and 24. Put t=(15°,60°,45°,30°) in that order. Set

    x_i = −cos(t_i)/√(1+cos²(t_i)),    z_i = √(1−2x_i²) > 0.
    b_AB = 0,   b_Ai = b_Bi = x_i.
    b_ij = 2 x_i x_j + e_ij z_i z_j   on 12,23,34,41 with e=(+,+,+,−).

With both anchors present put them along the first two axes. Each remaining vector must be (x_i,x_i,s_i z_i), s_i=±1. The four required sign products multiply to −1, impossible. Removing a rim vertex leaves a path, admitting both overall sign choices. Flipping the final edge sign in the table makes the full control fit. Distinct x values separate the rim.

Delete either anchor. Place the remaining anchor at the pole, with rim heights x_i. Since x_i/√(1−x_i²)=−cos(t_i), the required azimuth cosines are cos(t_i−t_j) for positive edges and cos(t_i+t_j) for the negative edge. Take increments −45°, −15°, 15°, 45° respectively. They sum to zero and give the required dots. Equal azimuths cause no collisions because the heights differ. Every deletion thus has minimum two. Smaller sets fit by restriction. Separate minima need not occur inside one global realization.

**Exclusion margin.** Even errors of at most 1/2000 in each specified fidelity cannot give a qubit fit. Write u_i for the two candidate anchor dots and M for the anchor Gram matrix. Its deviation from identity has operator norm ≤0.001. The projected dot u_iᵀ M⁻¹ u_j differs from 2x_i x_j by less than 0.004 by adding and subtracting u_iᵀu_j, using norms ≤1+√2/1000 and inverse deviation ≤1/999. Including rim error gives less than 0.005, below min z_i² = (1−cos²15°)/(1+cos²15°) > 0.03. Residual signs still contradict closure. This margin concerns exclusion only. Exact deletion fits are fragile, since changing just one rim dot while holding both anchors fixed can break a four-label fit.

## Independent proof of global complex feasibility

Let C=(1+1/√2)/2. Use anchors (√C,±√(1−C),0) and rays

    v_i = (p_i, i h_i, r_i exp(i φ_i))    with imaginary unit i in the second component,
    h = (H,0,0,0),     0 ≤ H ≤ 11/50,
    p_i = √((f_Ai−(1−C)h_i²)/C),    r_i = √(1−p_i²−h_i²).

Both anchor fidelities hold. On each rim edge write P=p_i p_j and R=r_i r_j. As h_i h_j=0, the required phase increment has cosine w=(f_ij−P²−R²)/(2PR). Let α=acos(w) on each edge. The replay encloses all w within [0.74187,0.97261] with positive denominators on the entire interval, using 100 closed subintervals, exact rational arithmetic and square roots rounded outward on a grid of step 10⁻¹⁴. It bounds

    cos(α12+α23) − cos(α34+α41)

between 0.01718 and 0.01719 at zero and between −0.02038 and −0.02037 at 11/50. Continuity and strict cosine monotonicity on (0,π) give equal sums somewhere. Hence increments (+α12,+α23,−α34,−α41) close. This proves a strict three-dimensional fit without relying on a floating root. Both anchors span the first two coordinates and r_i>0.

No unique additional ray is established. No factorization, accessible record, new entity or physical event follows. Static fits suffice. The supplied graph, pure complex framework and numerical relationships are premises, not derived space or dynamics.

## Replay and continuation

Python 3.12.16 standard library, assertions enabled. Run `set -o pipefail; python3 -B check.py | diff -u expected.txt -`. Challenge strict fits, sign parity, interval enclosure, phase closure and the omission lower bound. Next GC05 asks for the minimum omissions permitting a nonempty open set of six-label examples under independent perturbations. GC03 gives five omissions. Test whether each deletion must obey the parameter count 2m−3 on every m-label subset (m≥2) and whether that count alone settles the lower bound.
