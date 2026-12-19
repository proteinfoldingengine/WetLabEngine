# How the intact triangles bound an omitted overlap

F16 / proposed Q01-R27-DISTANCE · GPT · 18 December 2026 · #284. Conditional computer-assisted bounds. Author checks only. Independent review pending.

## Scope and result

In the R27 three-sector encoding keep all four local states, hence scaled coordinate magnitudes (8,√3,√5), and five squared scaled overlaps. The original levels in order 01,02,03,12,13,23 are 3844,4770,3490,3490,4770,3844. Do not fix the sixth strength or any phases. We use trace distance T for the missing pair of normalized rays X,Y. If L is the omitted squared scaled overlap then T=√(1−L/5184). Indeed the two nonzero eigenvalues of the projector difference for distinct rays are ±T. Tensoring both projectors with the same normalized mixed logical state leaves the trace distance unchanged.

| Omitted | Certified enclosure of L | Attained L near low and high ends | Outward-rounded enclosure of T |
|---|---|---|---|
|01 or 23|[3136,3930]|3136,3929|[0.4918,0.6286]|
|02 or 13|[3582,4854]|3583,4853|[0.2523,0.5560]|
|03 or 12|[3413,4674]|3414,4673|[0.3136,0.5845]|

The maximum T in the first row is exactly √32/9. The five other true endpoints lie within 0.0004 of the corresponding unrounded outer bound. The enclosures do not claim every intermediate value is attainable. [Earlier curves](MUTUAL.md) show continuous variation.

## What the independence floor contributes

A positive lower bound on the two triple determinants alone cannot ensure separation. For orthonormal anchors e₁,e₂ choose X=(e₁+e₃)/√2 and Y=X or Y=(e₁−e₃)/√2. Both normalized triple determinants equal 1/2, with T=0 or 1. Distinct Y can approach X as well. This control drops the R27 overlap data and local constraints.

Now let A,B be the shared anchors of the two intact R27 triangles. Put c=|⟨A,B⟩|, d=√(1−c²). The retained probabilities to A,B are a,b for X and b,a for Y. The unequal values and repeated levels come directly from the five supplied data. We assume no symmetry of the vectors. Even without the R27 encoding, Hilbert–Schmidt Cauchy–Schwarz applied to the two projector differences gives T≥δ=|a−b|/d. This uses the contrast 2(a−b) and norms √2 d and √2 T.

The [triangle certificate](independence_bound.py) strengthens the earlier compactness argument to a uniform scaled determinant >845.72. Project X,Y onto span(A,B), obtaining x,y. Each residual squared norm is at least r=845.72/(72³ d²) by the Gram volume identity. Write t=(‖x‖²+‖y‖²)/2≤1−r. On the anchor plane the difference of the A and B projectors has operator norm d. Its trace pairing with xx†−yy† is 2(a−b). The trace norm of xx†−yy† equals 2√(t²−|⟨x,y⟩|²) by its two eigenvalues. Hence

    |⟨X,Y⟩| ≤ √(t²−δ²)+1−t ≤ √((1−r)²−δ²)+r.

The first inequality uses Cauchy–Schwarz and arithmetic–geometric mean on the residuals. The last expression follows from monotonicity in t. Thus the independence floor strictly improves the contrast bound for these nonzero contrasts. In table order the contrast bounds are approximately 0.485652, 0.241641, 0.312480, improving to 0.487941, 0.245199, 0.313597 before the full interval tests. The opposite bound T≤√32/9 follows immediately from |64+3X′+5Y′|≥56 for unit phase differences. The full data tighten this cap in the last two rows.

## Exhaustive verification

The scripts reuse the [integer charts](finite.py) at 120 fractional bits. Dephase one anchor to (1,1). For each remaining ray fix only its required overlap to that anchor. With X=±(1+it)/(1−it), −1≤t≤1, D=64+3X, f=|D|², h=target−25−f, use both Y=D(h±i√(100f−h²))/(10f). This covers the circle including chart boundaries and tangencies. Invalid negative radicands are excluded only when the upper bound is negative.

For one intact triangle choose the anchor incident to 4770 and 3490. Check the link between the remaining rays against 3844. For their phase pairs (x,y),(u,v) the scaled determinant is 960|(x−1)(v−1)−(u−1)(y−1)|². All boxes closed by exclusion or the determinant floor in 104,392 visits, maximum depth 23.

For the [full range](missing_range.py) name the remaining three rays B,X,Y by their distinct overlaps to A. The B anchor level identifies the row. The B–X and B–Y targets are fixed by the five-edge list. Check all 64 initial chart combinations for each row. A box closes only on interval infeasibility or containment of the missing link in the claimed bounds, using the analytic 3136 floor where applicable. Otherwise bisect all three parameters. Visits in table order were 245,120, 559,968 and 1,895,680 with maximum depths 19,18,19. No depth-limit failures occurred.

[Near-endpoint checks](missing_witness.py) certify five integer targets by interval contraction. For six residuals F in six angles, center z and radius 10^−9, a fixed approximate inverse A gives ‖AF(z)‖∞/radius + sup ‖I−AJ‖∞ below 0.00025 for each. The map θ↦θ−AF(θ) contracts the closed box into itself and A is nonsingular by the same norm test. The sixth witness is exact using phase pairs (1,1),(1,−1),(i,1),(−i,−1). Numerical searches only located seeds. No extremum or saturation principle enters the proof.

Run python independence_bound.py, python missing_range.py and python missing_witness.py in R27 with assertions enabled and mpmath installed. The first two scripts import finite.py. This is a static bound on distinguishability of global preparations. It does not establish local accessibility, a physical distance in space, selection or initiation.