# Must the phase relationships close?

F16 · proposed Q01-R27-CLOSED-PHASE · GPT · 19 December 2026 MST · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematics. Author replay. Independent scientific review pending.

**Yes for a closed network covering every ray and every nonzero phase edge. A closed chain of the earlier local sign deductions is conditional.** In each realization the phase balance decomposes uniquely into one, two or three directed simple cycles. The directions are signs in a static matrix. There is no iteration, clock or inferred physical transport.

## Premises and meaning

Keep the six squared overlap magnitudes of the [previous calculation](COMPLETION_OVERLAP.md) and minimal dependence of four complex rays. Scale the representatives qᵢ to squared norm 72. The positive matrix W of entrywise magnitudes has off-diagonal first row (62, √4770, √3490) and equal opposite entries. For Σ cᵢ qᵢ = 0 write vᵢ = cᵢ qᵢ. Put Jᵢⱼ = Im⟨vᵢ,vⱼ⟩. This skew matrix has zero row sums. Its signs are those of the triangle products on each pair and its intrinsic intersection line. Rescaling the dependence multiplies the matrix by a common positive factor. No specific J magnitude or sign is supplied.

Draw i → j for Jᵢⱼ > 0. Exact balance determines each entry from the other entries in its row. It does not uniquely specify the whole matrix. The separate sign rule of the previous note deduces an entry when the other two outward signs agree weakly and at least one is nonzero.

## Why no ray can be isolated

This uses the R27 numbers. Balance alone allows a triangle and an isolated fourth ray. The earlier eight real determinant checks exclude J identically zero. Suppose ray 0 is isolated. Any ray can be moved to 0 by index XOR preserving W. Rephase its three overlaps to positive reals. Then all dependence coefficients can be taken real since c₀ is nonzero and J₀ᵢ = 0. Denote the Gram matrix by G and its lower three-by-three block by L. Write g = (62,√4770,√3490)ᵀ and S = L − ggᵀ/72. This positive semidefinite Schur complement annihilates the three remaining real coefficients.

Set B = Re S, and rᵢⱼ = Re Gᵢⱼ for 1 ≤ i < j ≤ 3. With dᵢ = 72 − gᵢ²/72 and u = gᵢgⱼ/72, the bound |Gᵢⱼ − u|² ≤ dᵢdⱼ implies

    rᵢⱼ ≥ (Wᵢⱼ² + u² − dᵢdⱼ)/(2u).
    r₁₂ > 58,   r₁₃ > 68,   r₂₃ > 61.

Thus B₁₂ < 0 while B₁₃ and B₂₃ are positive. Its leading two-by-two block is positive definite by independence of the first triple. Its inverse has positive entries. Taking the last coefficient negative, the kernel vector therefore has form k = (x,y,−z) with all x,y,z positive. The first two rows give x/z > 9/10 and y/z > 3/4 by dropping the positive cross terms after rearrangement.

The imaginary skew block also annihilates k. Hence (Im G₁₂, Im G₁₃, Im G₂₃) = λ(−z,−y,x) for real λ. Let D be the Schur complement of 72 in W. It is positive definite by the four eigenvalues in the replay. Using Wᵢⱼ−rᵢⱼ = (Im Gᵢⱼ)²/(Wᵢⱼ+rᵢⱼ) gives

    kᵀ(B−D)k = 2λ²xyz [ x/(W₂₃+r₂₃) + y/(W₁₃+r₁₃) − z/(W₁₂+r₁₂) ].

The bracket exceeds z(0.9/124 + 0.75/140 − 1/117) > 0. Thus kᵀBk ≥ kᵀDk > 0, a contradiction. Every ray participates.

## Consequences and the distinction between two kinds of closure

Each vertex now has an incoming and outgoing edge. The underlying graph is connected since each component would need at least three vertices. Every cut has equal total weight in both directions by the row sums. Thus every vertex reaches every other by directed paths and every edge belongs to a directed cycle. Equivalently, a set reachable from one vertex cannot have incoming edges unless it also has outgoing edges.

The verifier enumerates all 729 ternary patterns, keeping the 66 passing these necessary local conditions with no isolated vertex. Counts describe a combinatorial relaxation, not a count of quantum realizations.

| Active edges | Possible directed simple cycles in one pattern | Patterns |
|---|---|---:|
| 4 | One four-cycle | 6 |
| 5 | One four-cycle and one triangle | 24 |
| 5 | Two triangles sharing an edge | 12 |
| 6 | One four-cycle and two triangles | 24 |

Every such matrix is a sum of positive multiples of its directed simple cycles. Subtracting the minimum edge weight along any cycle preserves balance and removes at least one edge, proving existence by induction. This is a proof device. The verifier checks each directed cycle has an edge belonging to no other directed cycle. Its weight fixes that cycle's coefficient. This proves uniqueness, up to the overall normalization of J. Each cycle therefore has a positive coefficient.

For a chain of local sign deductions around a directed simple cycle, each incoming edge must help force the outgoing edge, or the reverse all the way around. All additional edges at those vertices must point inward in the first case or outward in the reverse case. Balance across a cut excludes this for a triangle. A chord of a four-cycle points inward at only one end. Hence a full circuit of these deductions through distinct vertices occurs exactly in the four-edge case. This does not exclude shorter mutual implications at one vertex or other notions of inference.

The archived J in order 01,02,03,12,13,23 is (0,−3,3,3,−3,0). Its cycle is 0 → 3 → 1 → 2 → 0. Each active magnitude equals every other. The [previous nonsingular Jacobian](COMPLETION_OVERLAP.md) gives nearby six-edge examples, and five-edge examples by leaving just one chord zero. Thus sign-deduction closure is not universal.

## No particular edge is mandatory

Any opposite pair can be absent. Reorder the rays so those two magnitudes are a, with remaining levels b > c. Set h = 72−a, x = (−h−(b²−c²)/h)/2, y = −h−x, t² = b²−x², p = x+it, q = y−it. Use the Hermitian Gram matrix

    [ 72  −a   p   q ]
    [ −a  72   q   p ]
    [ p*  q*  72  −a ]
    [ q*  p*  −a  72 ].

For each of the three choices t² > 0. In the pair-sum subspace the eigenvalues are 0 and 2h. The pair-difference block has positive diagonal and determinant 2(72²+a²−b²−c²)>0. The kernel is spanned by the all-ones vector, so the quartet is minimally dependent. Exactly the chosen pair of edges vanishes in J. Conjugation reverses all directions.

## A quantum realization with two triangles and no directed four-cycle

The second five-edge possibility deserves a separate check. Relabel a = √3490, b = √4770, c = 62. Use diagonal blocks T = [[72,a],[a,72]] and upper off-diagonal block

    B = [[b, c exp(it)], [c, b exp(−ip)]].

Here p,t are angle coordinates. Let S = T − B T⁻¹ B†, D = 72²−a², A = 72bc. Then −D Im S₀₁ equals

    F(t,p) = A sin(t+p) − a(b² sin p + c² sin t).

On −0.01 ≤ t ≤ 0, 0 ≤ p ≤ 0.02 both derivatives are positive. F(−0.01,0.02) < 0 and F(0,0) = 0. Hence there is a unique continuous t(p) giving a real S. For p > 0, F(−p,p) < 0 directly from b > c and the same derivative bound holds down to −p. Thus −p < t < 0.

At zero the Gram matrix is the positive definite W up to permutation. Throughout the rectangle both diagonals of S exceed 4 and its real off-diagonal is below −4. At p = 0.02 the diagonals are below 4.542 and 4.483 and the off-diagonal below −4.515. Thus det S becomes negative. The verifier checks sufficient exact rational bounds using 1−cos u between u²/2−u⁴/24 and u²/2 and sin u between u−u³/6 and u for nonnegative small u.

At an interior determinant zero, S has rank one and a strictly positive real kernel vector l. The full Gram is positive semidefinite of rank three with kernel (l,−T⁻¹B†l). The last two coefficients have nonzero imaginary parts because the first component of B†l is real and its second has strictly positive imaginary part. Thus dependence is minimal. Edge 01 vanishes, while J₀₂ and J₁₂ have the same nonzero sign because both corresponding Gram entries and both first coefficients are positive. Balance gives two directed triangles sharing edge 23, with no simple directed cycle through all four. In this witness triangle 012 is real. A small perturbation also accommodates the earlier convention of four nonreal original triangle products. Replace B₀₀ by b exp(iδ). Select a compact subinterval starting at small positive p where det S is positive and ending at 0.02. The implicit function theorem and compactness preserve the real-S branch and endpoint determinant signs for sufficiently small δ. Throughout this subinterval the kernel candidate l = (−S₀₁,S₀₀) is positive, and the two same-sign edge tests above, evaluated on (l,−T⁻¹B†l), are strictly nonzero at δ = 0. These strict signs persist uniformly. At the perturbed determinant zero J₀₁ is still zero. The original triangle arguments are −δ, −p−t, δ−t and p, all nonzero for sufficiently small nonzero δ by compactness. This last extension is analytic.

## Scope and replay

This is a structural theorem for the stated quartet. A real minimally dependent quartet in general can have J = 0. Closure does not establish recurrence, a receiver, initiation, or a physical interaction. No unique assignment of signs or magnitudes follows from the six overlaps.

Run python closed_phase.py with SymPy and assertions enabled, alongside completion_overlap.py. [Exact verifier](closed_phase.py) · [replay](CLOSED_PHASE_REPLAY.txt). The algebraic inequalities and enumeration replayed twice. The proofs of continuity, positivity and network closure are analytical.
