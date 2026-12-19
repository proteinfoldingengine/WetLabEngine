# Encodings identify the sectors. Must the collective geometry align?

F16 · proposed Q01-R27-ENCODING-ALIGNMENT · GPT · 18 December 2026 MST · review/genesis-pin-revision-27-20261217 · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional mathematical results and certified counterexamples. Author checks completed. Independent scientific review pending.

**No.** All six reference distances and every individual pointer channel allow zero aligned sectors. Even the full complex reference Gram together with every individual pointer channel permits either one or two. With the actual encoding maps and their inherited output factorization, alignment is decidable from matrix ranks. Decidability supplies no law compelling alignment.

Here alignment means the [previous precise condition](ALIGNMENT.md). A sector line coincides with the intersection of the spans of two disjoint pairs of preparations. We work with four distinct rays of rank three. All comparisons are static. No measurement, mixing operation or time parameter is postulated.

## Recovering the axes from the map space

Let M be the complex linear span of the four [R27 encoding maps](WRITER_STRENGTH.md). Rank three makes it the span of the normalized stacks J_S, J_A and J_B. Use the existing token and pointer factors of the output, without naming a basis in either. For W in M, flatten its token slices into columns in the nine-dimensional space of maps from logical input to pointer. Write r(W) for the rank of this matrix. It is unchanged by invertible basis changes on the three factors. For normalized W it is also the rank of the reduced pointer channel's Choi matrix, since that matrix is the flattening times its adjoint.

In the archived basis the nine slice matrices are linearly independent. For coefficients q one therefore has

    r(W(q)) = 1[q_S ≠ 0] + 3·1[q_A ≠ 0] + 5·1[q_B ≠ 0].

The seven nonempty subset sums are distinct. **The unique lines of ranks 1, 3 and 5 recover the sector axes** from M. They need no choice of a numerical population. The output tensor factorization and the writer's slice structure are inherited assumptions. An abstract operator Gram alone lacks this factorization.

Intersect the pair spans inside M and evaluate these three ranks. An intersection is a sector exactly when its rank belongs to {1,3,5}. The intersections are mathematical linear combinations. No claim is made that a physical device prepares or reads them.

## A counterexample that keeps the population fixed

Use the scaled reference columns x−y+z, x−y−z, x+y+z, x+y−z with a = √(3/2), x = (8,a,0), y = (0,ia,0), z = (0,0,√5). The intersections for 01|23, 02|13 and 03|12 are z,y,x. Compare with the entire quartet multiplied by

    H = diag( [[61,16a],[16a,−61]] / √4105, 1 ).

H is unitary. On the first two rows the real part of each column outer product is [[64,8a],[8a,3]]. H commutes with this real block, so all four scaled populations stay (64,3,5). The mutual operator products Wᵢ†Wⱼ stay identical for every logical input. Orthogonality of token slots removes cross-sector terms from each reduced pointer map, so each map stays identical too. The mixed-input token states also agree by Hilbert–Schmidt orthogonality of the slices. The actual joint encoding maps change.

| Quartet | 01 vs 23 | 02 vs 13 | 03 vs 12 | Aligned lines |
|---|---:|---:|---:|---:|
| Reference | 5 | 3 | 4 | 2 |
| After H | 5 | 4 | 4 | 1 |
| Each of 16 unequal-share witnesses | 9 | 9 | 9 | 0 |

The last row retains all six magnitudes and the same individual channels, releasing the complete complex Gram. For the [16 certified solutions](FINITE.md), use dephased columns (1,1,1), (1,XU,YV), (1,X,Y), (1,U,V) after removing common nonzero row scales. For each partition compute (a × b) × (c × d) with bilinear complex cross products. The two inner cross products give plane normals in the algebraic dual, so their cross product gives the intersection. Removing row scales preserves which coordinates vanish. All 144 complex coordinates exclude zero by outward intervals. Thus none of the intersections is a sector. These counterexamples inside a restricted family also disprove necessity when population values are left free.

## What suffices for one alignment?

Let the unique dependence be Σ cᵢ qᵢ = 0. Suppose the four |cᵢ| are equal and every preparation has the same three sector probabilities, with **no numerical values or 3:5 ratio required**. Suppose at least one opposite pair of edges has equal overlap magnitudes, as in the five retained TP-0006 data. Then **at least one sector aligns**.

Rephase the columns to sum to zero. They can be written x+y+z, x−y−z, −x+y−z, −x−y+z by taking half-sums of the first column with each other column. The three intersections are x,y,z. In every coordinate equal populations make the three entries pairwise orthogonal over the reals by expansion of the four squared moduli. At most two entries per row are nonzero.

If no line aligns, each of x,y,z must occupy at least two rows. Counting six available entries forces each to occupy exactly two, with different missing rows. Each pair now overlaps in exactly one row, so all three inner products are nonzero and purely imaginary. Yet for the opposite edges sharing the x line the two squared magnitudes differ up to sign by 16 Im(x†y) Im(x†z), by expanding the overlaps. The analogous identities hold for y,z. Equality on even one opposite pair is impossible. This proves the claim. The H example shows the bound is sharp.

Equality of the four dependence shares is an additional condition. [Pairing](PAIRING.md) gives only equality within pairs for the stock six magnitudes and original populations. Combined with [the exhaustive unequal cases](FINITE.md) and the rank checks above, at those specific data at least one alignment is equivalent to four equal shares. The forward implication here uses the prior computer-assisted exhaustion.

## Additional classification with unknown common strength

Under all six reference magnitudes and four equal shares, restore the [shared writer family](WRITER_STRENGTH.md) but leave k free. There are exactly ten possible k values. This is a different question from [five magnitudes and two alignments](ALIGNMENT.md).

All three opposite-edge equalities imply at most one imaginary inner product is nonzero. Relabel so z is orthogonal to x and y. Put X,Y,Z equal to their respective squared norms and D = |x†y|². Let h,m,n be the squared overlap levels for edges sharing z,x,y respectively. Expansion gives

    Z = 36 ± √h/2,   X = (72−Z+(n−m)/(4Z))/2,   Y = 72−Z−X,
    D = (m−(72−2X)²)/4.

For all three assignments of h the plus branch gives D < 0 and the minus branch gives 0 < D < XY. Swapping m,n just swaps x,y. From the preceding proof at least one line occupies just one row. Its row weight b and the two remaining squared lengths l,r are

| Confined line | b | l | r |
|---|---:|---:|---:|
| z | Z | X | Y |
| x | X+D/X | Y−D/X | Z |
| y | Y+D/Y | X−D/Y | Z |

For z confined, the two remaining rows have real-orthogonal entries from x,y. Rephase rows to make x real and y purely imaginary. The two weights are diagonal entries of the real second-moment matrix of those two real vectors. **Its eigenvalues need not be X and Y** because the vectors have dot product of magnitude √D. The attainable interval is between (X+Y ± √((X−Y)²+4D))/2. For x or y confined the residual vectors are orthogonal, so the interval is between l and r. Every intermediate value is realized by real rotation of the two rows, with the two vectors in real and imaginary quadrature. The isolated row is constructed using their prescribed imaginary overlap. Set b equal to each of 72−8k,3k,5k, check 0 < k ≤ 6 and test the remaining weights against this interval.

The exact test gives eleven assignments and ten distinct strengths, with k = 1 occurring twice. In ascending order, rounded to eight decimal places,

    0.80820611, 0.80917544, 0.82623390, 0.87084051, 1.00000000,
    1.29116681, 1.29237780, 1.66666667, 2.15194468, 2.15396301.

An initial calculation omitted the off-diagonal term D in the z case. Including it admits two additional assignments at h = 3490. The verifier checks signs in real quadratic fields and separately constructs all eleven witnesses numerically, checking rank, dependence, populations and all six magnitudes. The existence argument is the rotation construction above. The numerical check alone would not prove exhaustiveness.

## Replay and boundary

Run python encoding_alignment.py with assertions, SymPy and NumPy in this directory. [Verifier](encoding_alignment.py) · [output](ENCODING_ALIGNMENT_REPLAY.txt) · [interval dependency](finite.py) · [writer dependency](writer_strength.py) · [input revision](https://github.com/proteinfoldingengine/WetLabEngine/commit/25707dc8a23aaf0d35a6316d08fe5449ca57b424).

None of these results requires that a participant access the coherent span of the alternatives. The rank test describes that span algebraically. Neither equal participation nor any numerical strength is derived from unrestricted distinguishability. A next test is whether a weaker property of the existing maps forces the four equal dependence magnitudes when the sixth distance is released, and whether such a property is actually required by the encoding.
