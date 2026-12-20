# Which overlaps force a common geometry?

F16 · proposed Q01-R27-OVERLAP-GEOMETRY · GPT · 19 December 2026 MST · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematics. Independent scientific review pending.

**Overlap alone is insufficient. Two actual original rays can be shared even when the concealed coherence directions are orthogonal. Three actual original rays force the entire archived quartet. A weaker geometric condition already forces nonzero overlap of the concealed directions even for distinct quartets.**

## What history establishes

[Overlapping dependencies](OVERLAP_COST.md) constrained the spread of a loss given a common representation. [Phase completions](COMPLETION_OVERLAP.md) constrained compatible assignments within a quartet. [Cycle weakening](CYCLE_WEAKENING.md) showed that incidence alone allows continuous weakening. [Hidden identity](HIDDEN_IDENTITY.md) isolated a line-to-plane coherence. [Plane visibility](PLANE_VISIBILITY.md) exposed the role of correspondence. [Mutual reference](MUTUAL_REFERENCE.md) proved a sharp bound for two differences on one quartet. None of these identified independently realized rays solely from matching local data.

Here a shared ray means equality of projectors in a joint realization. No ordering or map between local labels is given. Equal tables in separately described spaces are weaker. Orthogonal direct-sum embeddings preserve those tables and identify no rays. Even speaking of nonzero cross overlaps uses joint geometric data. The following tests ask what such data force, without adding a physical process.

## Two original rays can fail even in the same occupied span

Use the inherited intersection columns w₄,w₅,w₆. Put e = w₄/√20, p = w₅+w₆. Then v₀,v₁ = (w₄ ± p)/2 and ‖p‖² = 268. Write a = Ae for a nonzero hidden difference A with real coordinates y,z from the preceding note. Its inner products against w₅,w₆ are (−2iy,2iz)/√20. Thus y=z≠0 gives a perpendicular to both e and p. Embed two copies agreeing on their plane span(e,p) with the two residual directions orthogonal in four dimensions. Both copies preserve all local relationships and share v₀,v₁ and w₄. Their concealed directions are orthogonal. The fourth dimension is a witness, not a requirement.

Even in three dimensions, let U fix that plane and negate its perpendicular. Use the reflected quartet and B = UAU† as a second static realization. Both share the same occupied space, the same two original rays, the same orthogonal intersection line and its entire complementary plane. At archive t=1 and (y,z)=(1,k),

    ⟨Ae | Be⟩ = (183k² − 768k − 8393)/257280.

It vanishes at k = 128/61 ± 335√15/183. The two quartets differ since the reflection cannot preserve the original quartet while fixing both these originals individually. Scale the differences sufficiently small to realize each as the difference of I/3 ± A/2 or I/3 ± B/2 on its span. No physical reflection is proposed.

## Three actual originals suffice without a labeling

For a fixed 0 < t ≤ 1, including the archive, every original triangle has three distinct squared edge magnitudes 3844, 4761+9t² and 3481+9t² in the dependence normalization. Each class consists of opposite edges. Any matching of actual triples therefore extends to a permutation preserving the three classes by matching the missing vertices. The only possibilities are identity and the three double transpositions. Two preserve the complex Gram matrix and two conjugate it. Conjugation fails because the cyclic triple product has imaginary part ±1860t, fixed by the shared projectors. For 012 the product is 252402+558t²+1860it. This also explains why magnitude matching alone is weaker.

After the allowed permutation, the common three representatives agree up to one common phase since every pair inner product is nonzero and identical. Each fourth column is minus the sum of its other three. The fourth projectors coincide. Thus three is the sharp sufficient count for a guarantee based only on the number of actual shared originals in this range. This is a statement about copies of the radial model, not arbitrary minimally dependent quartets.

## A direction determined locally before comparing the quartets

For each quartet at 0 < |t| < √(131/3), the unique nonorthogonal pair among the intersection lines has unit representatives u,v. Define S = Pᵤ+Pᵥ. This sum is insensitive to their order. Let r = |⟨u|v⟩| = |t|√(3/131). On their plane the two eigenvalues are 1−r and 1+r. Denote the lower eigenline **within this plane** by L. This uses only local geometry. No equality of lines across configurations is imposed.

For the unit direction h = Ae/‖Ae‖ the inherited norm formula gives

    ⟨h|S|h⟩ = (4/20)(y²/6 + z²/262) / ‖Ae‖² = 1−r².
    ‖P_L h‖² = (1+r)/2 > 1/2.

The last equality follows by resolving the expectation into its two eigenvalues. Both hidden coordinates are free. At archive strength every concealed direction therefore places 57.5665% of its squared length along the same locally determined line. This statement neither prepares the line nor assumes an available measurement.

## Distinct geometries can still force a relative comparison

For each side i let αᵢ = arccos √((1+rᵢ)/2). Let θ be the principal angle of their two locally derived lines. The ray angle arccos |⟨f|g⟩| obeys the triangle inequality by aligning phases to an intermediate unit ray and bounding the perpendicular inner product by Cauchy–Schwarz. Hence

    |⟨h₁|h₂⟩| ≥ cos(min(π/2, α₁ + θ + α₂)).

No equality of reference lines, common occupied span or alignment of labels is needed. This compares directions in the joint realization. If the e lines differ this modulus need not equal a trace using one common P, nor does it imply nonzero tr(AB).

For equal r the bound is positive precisely when θ < arcsin r. Equivalently the squared overlap of the two lines exceeds 1−r². At archive strength the angle threshold is 8.7040088 degrees and the squared threshold is 128/131. At θ=0 the bound gives r, recovering the earlier minimum even when only the lower eigenline coincides. In particular, sharing the unordered nonorthogonal intersection pair suffices.

Sharpness follows by embedding the two local (L,h) pairs in one real coordinate plane inside a complex space at angles (0,−α) and (θ,θ+α). Each pair has exactly the required local Gram matrix after phases are chosen and each isometry extends to the rest of its quartet. At θ = arcsin r the hidden rays are orthogonal despite the large overlap of L lines. Thus no looser angular tolerance guarantees visibility throughout this class.

The interval describes a geometric implication. Neither common ownership nor the required proximity follows from isolated local data. No measurement, interaction, actual occurrence or temporal direction is derived.

## Replay

Run python overlap_geometry.py with SymPy and the sibling dependencies coherence_reference.py, plane_visibility.py and cycle_weakening.py. The [verifier](overlap_geometry.py) checks the symbolic eigenvalue and weight identities, exact reflection roots, all 576 ordered archive triple comparisons and angular saturation. [Frozen output](OVERLAP_GEOMETRY_REPLAY.txt).
