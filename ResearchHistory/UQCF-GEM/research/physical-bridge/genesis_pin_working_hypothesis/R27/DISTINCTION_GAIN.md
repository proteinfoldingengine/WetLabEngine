# Does losing one distinction force a gain elsewhere?

F16 · proposed Q01-R27-DISTINCTION-GAIN · GPT · 20 December 2026 MST · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematics. Author replay.

**No for the existing finite lists. Yes for a broader mathematical family if another distinction survives.** In the same six-copy geometry, every private gap can vanish with the shared gap unchanged and no increase among the original ray-to-ray or plane-to-plane score gaps. Yet a pair of rays obtainable by repeated spans and intersections gains contrast. This distinction between two comparison families does not require a physical transformation.

## What is compared

Take two alternative assignments X,Y on the same projectors. Write s_X(P)=tr(XP). A gap means |s_X(P)−s_X(Q)|. A loss here means the gap is nonzero for X and zero for Y. The labels X,Y are logical comparisons without temporal order. This is the [score convention](CAPACITY_ESCAPE.md), distinct from the trace distance between the projectors themselves, which stays fixed. If all distinctions may vanish, the normalized identity is already a counterexample to compulsory gain.

For ordinary pairwise trace distances between candidate states the unrestricted claim also fails. Three mutually orthogonal pure states have all distances one. Identifying the first two at the first ray leaves both distances to the third equal to one. This separate example illustrates why a metric and comparison family must be specified.

## The fixed six-copy test

Keep the four-dimensional [two-group geometry](CAPACITY_ESCAPE.md) and all of its local projectors fixed. Let Y₀ be the traceless numerator called X in that note, Z=S(f,g), a=59/69, K=√46/24. Use

    M = Z + (1−10/a)(Y₀−Z),
    X = I₄/4 + M/400,       Y = I₄/4 + Y₀/400.

Both are positive definite because their perturbation numerators have squared Hilbert–Schmidt norms below 10000. Both have trace one. The common signed endpoint gap is d=√46/4800. In each copy the private gap, oriented as in the previous note, changes from 10d to zero. The plane gap q=(36/67)(d+p) decreases from (396/67)d to (36/67)d. The signal in the added coordinate is zero in both alternatives.

For each local description take its four original and three intersection projectors, and its six planes of original pairs. Compare across all six descriptions, retaining repeated labels and comparing like ranks.

| Labeled comparisons | Unchanged | Vanished | Smaller but nonzero | Larger |
|---|---:|---:|---:|---:|
| 42 ray entries, 861 pairs | 465 | 252 | 144 | 0 |
| 36 plane entries, 630 pairs | 126 | 0 | 504 | 0 |

The [verifier](distinction_gain.py) checks exact inequalities before printing decimal summaries. These counts include repeated projectors and are not counts of independent observables. Comparisons of different ranks are outside this census. On the ray list the centered scores in one group, divided by d, are (1/2,5,−1/2,−5,0,0,0) and (1/2,0,−1/2,0,0,0). The other group reverses all centered signs.

## Why no fixed finite extension suffices in general

Let D be a nonzero traceless Hermitian shared contrast and B a traceless lost contrast independent of D. Include both among any finite collection of traceless Hermitian contrasts on the joint span. Choose traceless H perpendicular to B with tr(HD) nonzero. In the space of traceless matrices perpendicular to D choose G nonorthogonal to every listed contrast outside span(D). Such G exists because finitely many proper hyperplanes cannot cover a real vector space. For a sufficiently large finite c compare

    X = I/N + ε(H+cG),       Y = I/N + εH.

All absolute listed contrasts outside span(D) strictly decrease since their G terms eventually dominate. All multiples of D stay fixed and B vanishes. Choose ε positive and small enough for both states to be full rank. The size of the retained shared gap is free. The construction extends to multiple losses when H can be chosen perpendicular to all intended losses but not to D, as [characterized previously](SCALE_FREE.md). This proof allows an arbitrary fixed finite list of like-rank projector comparisons. Its witnesses can depend on that list.

## What changes under repeated spans and intersections

Consider any one minimally dependent quartet of complex rays spanning three dimensions. Use dependence representatives v₀+v₁+v₂+v₃=0. Allow every ray obtained using finitely many projective joins and meets from these four. The collection is fixed by the quartet before X and Y are chosen. It need not be physically available.

Suppose the signed private gaps are p_X ≠ 0 and p_Y=0, and the shared signed gaps are d_X and d_Y ≠ 0, with no size restriction on d_X. Then some pair in that collection has a strictly larger absolute gap for Y. More precisely the supremum of the gain is at least

    |p_X d_Y| / (|p_X| + |d_X|).

**Proof.** Put F=[v₀ v₁ v₂]. In real coefficient coordinates the original points are the three coordinate axes and (1,1,1). Joins and meets generate a dense set of real projective rays. For example, use the first two axes as points at infinity in the affine chart with third coordinate one. The origin and (1,1) give unit points on both axes by horizontal and vertical parallels. Their connecting line gives the slope −1 direction, and the origin-to-(1,1) line gives slope +1. Parallels in these directions transfer units to either axis in either sign, and grid intersections produce every integer point. The line from (0,0) to (n,m) intersected with x=1 gives the height m/n. Transfers and grid intersections give all rational pairs. This construction uses only lines through available points and intersections of lines, including the line at infinity.

For real coefficient vectors the physical normalization metric is R=Re(F†F), positive definite. In coordinates whitened by R, the scores are real quadratic forms on a unit sphere with matrices A=R⁻¹ᐟ² Re(F†XF) R⁻¹ᐟ² and H=R⁻¹ᐟ² Re(F†YF) R⁻¹ᐟ². This real-coordinate argument is valid for complex physical states. The four original projectors correspond to real unit-vector projectors for evaluating these forms.

Take the linear combination p_X times the shared projector difference minus d_X times the private difference, divided by |p_X|+|d_X|, in the whitened coordinates. Splitting by sign gives a difference of two real positive trace-one matrices. They agree on A but differ by the displayed amount on H in absolute value.

Each of these two matrices can be replaced by a real rank-one projector with the same A value and at least as favorable an H value. To see this, in rank r≥2 the real symmetric matrices on its support have dimension r(r+1)/2>2. Choose a nonzero supported perturbation preserving trace and A value. Select its sign so that H does not worsen, and go to the first positivity boundary. The rank drops because the perturbation is traceless and nonzero. Repeat on each side with opposite objectives. These are existence arguments and do not specify physical optimization. The resulting unit rays have zero X gap and the stated or larger Y gap. Density and continuity give a finite join-and-meet pair with positive gain, arbitrarily close to the bound or better. Exact equality of its X scores need not survive rational approximation.

**Exact archive example.** The derived rays proportional to 11w₄+9w₆±64w₅ use only integer coefficients in the same projective frame. In the first copy the two states above give gap zero for X and (92160/24109)|d| for Y. The general argument needs neither those integers nor a selected measurement. It establishes an existential gain over the full mathematical collection.

## Consequence for the working hypothesis

A fixed finite list can miss all gains even with a surviving shared score difference. The larger family of algebraically generated comparisons necessarily contains a gain under the stated hypotheses. The logical order matters. No single finite extension is guaranteed to work for every possible state pair. The proof supplies no internally selected ray pair, readout, conservation equation, physical redistribution or initiation event.

[Exact replay](DISTINCTION_GAIN_REPLAY.txt). Run python distinction_gain.py with SymPy and assertions enabled beside scale_free.py and its dependencies. The script verifies the six-copy example. The finite-list and density arguments are analytic.
