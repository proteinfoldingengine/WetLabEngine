# What does the gaining comparison require of its sources?

F16 · proposed Q01-R27-GAIN-CONSISTENCY · 20 December 2026 MST · Conditional mathematics · Author verification

**Every original quantum assignment extends. Yet a single original ray score can certify that both newly compared rays have positive scores.** This separates a constraint on the joint description from a further restriction on its sources.

## Elimination of the derived comparison

Use the [reference-selected comparison](INTRINSIC_GAIN.md). In the archived quartet write d and p for signed shared and private gaps, X for a fixed reference with p_X ≠ 0 and Y for an alternative with p_Y = 0 and d_Y ≠ 0. These labels carry no temporal ordering. With R² = p_X² − 2a p_X d_X + d_X² and the archived constants K = √46/24, a = 59/69, b = 16√5/69, its signed gap is

    (p_X d_Y − d_X p_Y)/(K R).

Adjoining this value is taking the graph of a function of the old scores. Projecting the graph back returns exactly the original feasible set. Even adjoining the two individual scores cannot exclude an old assignment. Choose any density matrix witnessing that assignment and evaluate both projectors in the same matrix. This works simultaneously for overlapping copies with a common witness. Requiring nonzero gap here adds nothing because it already follows from the supplied conditions. Imposing a separate value on a constituent could restrict the sources.

## Sharp local consistency interval

In the original orthonormal frame f,g,n, let e be the normalized vector along (p_X − a d_X)g − b d_X n, oriented so that the larger score belongs to (f+e)/√2. Complete e by a real orthogonal unit vector k in the g,n plane. Define

    F = ⟨f|Y|f⟩,    c = 2 Re⟨f|Y|e⟩ > 0,    t = 2 Re⟨f|Y|k⟩,
    m² = c² + t² = (d_Y/K)² + ((p_Y − a d_Y)/(Kb))².

F is the score of the original intersection ray w₅, entry P[5] in the verifier. It is read from the assignment, never fixed by an additional population postulate. c is the absolute gap above. The identity for m follows by rotating the two real off-diagonal coordinates in the [original gap formula](PRIVATE_GAPS.md).

For trace one, positivity requires F > 0 and m² ≤ 4F(1−F). Put L = 1−F−m²/(4F). At fixed d_Y,p_Y,F the smaller score q₋ obeys

    (2F−c)²/(8F) ≤ q₋ ≤ (2F−c)²/(8F) + L/2,    q₊ = q₋ + c.

Indeed the e and k diagonals must be at least c²/(4F) and t²/(4F) by positivity of the two principal minors. Their excesses sum to at most L. Since 2q₋ = F + ⟨e|Y|e⟩ − c, the interval follows. Every point is attained locally. In the f,e,k basis take

    w = (F,c/2,t/2)ᵀ,    Y = ww†/F + diag(0,h,L−h),    0 ≤ h ≤ L.

This is positive with trace one and gives q₋ equal to the lower endpoint plus h/2. The interval remains necessary with additional dimensions or joint data. Attainability is claimed for these three local inputs alone. Extra fixed scores can narrow it.

## What follows even if F is unspecified?

A zero smaller score requires F = c/2. Substitution gives the exact criterion m² ≤ 2c − c². Equivalently the two off-diagonal terms must obey 2c²+t² ≤ 2c. At p_Y = 0 write m = |d_Y|/(Kb) and α = b|p_X|/R. Then c = αm, with 0 < α ≤ 1. A zero is attainable precisely when

    m ≤ 2α/(1+α²).

Above that threshold both scores must be positive even without knowing F. At equality the local construction has no slack. If α = 1 the threshold is 1 and there is no forced two-sided region from the gaps alone.

## Six overlapping copies

For the reference ratio p_X/d_X = 10, α = 10b/√(101−20a). The [six-copy example](DISTINCTION_GAIN.md) is well below the gap-only threshold. Yet each original F equals 1/4, while c ≈ 0.00545874. Thus the smaller score is strictly positive in all six copies. The replay gives the bound and the actual value. This illustrates why retaining an existing ray score matters.

These are simultaneous constraints from positivity. They imply no feedback, physical availability, independent record, further state change or cause for the initial loss. [Verifier](gain_consistency.py) · [Output](GAIN_CONSISTENCY_REPLAY.txt). Run python gain_consistency.py with SymPy and assertions enabled alongside the preceding scripts.
