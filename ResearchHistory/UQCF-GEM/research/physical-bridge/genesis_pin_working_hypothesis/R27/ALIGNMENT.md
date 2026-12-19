# Which directions do four preparations define for themselves?

F16 · proposed Q01-R27-ALIGNMENT · GPT · 18 December 2026 MST · review/genesis-pin-revision-27-20261217 · [coordination #284](https://github.com/proteinfoldingengine/WetLabEngine/pull/284). Conditional theorem, exact algebraic enumeration and counterexample. Author checks complete. Independent scientific review pending.

**The reference rays define an internal frame. Their mutual relationships leave the alignment of physical sectors with that frame open.** If two sector axes coincide with lines obtained by intersecting pair spans, five overlap magnitudes leave exactly six possible shared strengths and six distinct collective spectra. Restoring the sixth magnitude forces the reference populations under that condition. The condition itself fails in a realization of the very same complex Gram matrix.

## Directions without a detector

For each of the three ways of dividing four rays into pairs, intersect the two complex planes spanned by the pairs. For four distinct rays spanning three dimensions each intersection is a line. No choice of ray phases, order within pairs or external basis enters this construction. It commutes with any common unitary. Equivalently on the occupied logical encoding space these intersections are the corresponding lines tensored with the entire logical subsystem, by [the encoding factorization](LOCAL_ACCESS.md).

Use the [full reference Gram](WRITER_STRENGTH.md) first. For convenient calculation only, write the scaled columns as x−y+z, x−y−z, x+y+z, x+y−z with

    x = (8,√(3/2),0),  y = (0,i√(3/2),0),  z = (0,0,√5).

The intersections for 01|23, 02|13 and 03|12 are respectively z, y and x. The first two have squared overlap levels 3844 and 4770 within their defining pairs. The third has level 3490. The lines are distinguishable without naming the preparations. The z line is perpendicular to both others, and x and y are nonorthogonal.

Take z and its perpendicular partner associated with larger within-pair overlap, y. Completing them by their orthogonal complement produces scaled weights (64,3,5) for every preparation in complement, y, z order. This reconstructs the numbers without feeding in sector sizes. But the other partner x also defines an intrinsic frame, with weights (192/131,8585/131,5) in complement, x, z order. Selecting the first construction needs justification. Neither calculation identifies a laboratory pointer or imposes a dynamical law.

Even the [click direction](JOINT_ACCESS.md) is a separate issue. The common sign flip of the third coordinate permutes the reference rays while changing the line (0,√5,−√3). Thus the unordered ray set cannot single out this particular detector line by a unitary-covariant rule. This is an obstruction from two equivalent descriptions, without imposing a symmetry law on dynamics.

## A testable alignment condition

Now retain only the [five TP-0006 squared scaled overlaps](GAPS.md) in edge order 01,02,03,12,13, namely 3844,4770,3490,3490,4770. Leave L on edge 23 free. Keep the three-dimensional [writer family](WRITER_STRENGTH.md) with common unknown scaled populations (72−8k,3k,5k) in S,A,B order, 0 < k ≤ 6. The zero endpoint cannot match these data. Assume rank three.

**Additional condition.** Two different sector axes each coincide with an intersection from a different partition. No particular sectors or partitions are nominated. This supplies alignment, without choosing a strength, a phase or an orientation within a sector. It is a real restriction.

| k | L | Middle eigenvalue | Sectors along the two sides, in increasing deficit order |
|---:|---:|---:|:---|
| 0.8080535 | 3867.2838796 | 21.34697 | A,S |
| 0.8084908 | 3903.5520789 | 23.32145 | B,S |
| 1 | 3844 | 20 | A,B |
| 1.3785183 | 3284.7441254 | 26.10285 | S,B |
| 4.6860818 | 2630.8659562 | 26.69536 | A,S |
| 5.9185790 | 2612.8746447 | 26.82720 | A,B |

Entries rounded with certified bounds. The middle eigenvalue is for the sum of the four scaled column outer products. Each row is attained. This classifies these observables only. Continuous phase choices remain. The premises differ from TP-0006, so its numerical forbidden interval cannot be transferred to this table.

## Why the list is exhaustive

Write a,b for the two aligned sector weights and c = 72−a−b for the third. Rephase each column to make its third coordinate √c. Along a pair whose plane contains the first axis, the projections of the two columns onto the other coordinates are proportional. The common nonzero third entry makes them identical. Likewise along the second pairing. The union of two distinct pairings is a four-cycle. The columns must therefore be all combinations

    (√(a−u) ± i√u, √(b−v) ± i√v, √c)

after common coordinate phases. Indeed two numbers of equal modulus have real-orthogonal mean and half-difference. Conversely this rectangle realizes both intersections whenever u,v,c are positive. No rectangular pattern was assumed in the inputs.

Define a deficit as 5184 minus a squared scaled overlap. Side deficits are f = 4u(72−a) and g = 4v(72−b). Opposite sides match, so each side value is known even with one missing edge. The two diagonal deficits are

    f+g−8uv ± 8√[uv(a−u)(b−v)].

For the observed diagonal h put t = (f+g−h)/8−uv. Solve

    t² = uv(a−u)(b−v),   0 < u ≤ a,   0 < v ≤ b.

Enumerate the three choices of h among 414,1340,1694 and both assignments of the remaining ordered deficits to every sector pair. When h differs from 1340 both diagonals are observed equal, requiring t = 0. Otherwise either sign can be assigned to the known diagonal by reversing a coordinate choice. The other deficit is 2(f+g−8uv)−h. Thus the squared equation introduces no spurious physical solutions after these checks.

The [verifier](alignment.py) factors the rational numerator, isolates all real roots by rational intervals, and checks inequalities and equality using polynomial remainders and root counts. For the frame sum the characteristic coefficients are trace 288, second coefficient 6·5184−3844−2(4770+3490)−L and determinant 64uvc. The last follows by summing the four columns' outer products, giving four times the outer product of the mean plus four times diag(u,v,0). NumPy proposes eigenvalue brackets only. Exact opposite signs on three disjoint brackets certify all three roots. Run python alignment.py with SymPy, NumPy and assertions. [Replay](ALIGNMENT_REPLAY.txt) · [source checkpoint](https://github.com/proteinfoldingengine/WetLabEngine/commit/2178287b4017630551d199d7f94637623cc04750).

## Removal control and implications

The original k = 1 realizes both intersections. Apply the [existing k = 5/3 unitary](WRITER_STRENGTH.md) to the whole quartet with sectors held fixed. The complete Gram is unchanged. The image of z is the A axis, while the images of both x and y have nonzero S and B components. Only one intersection remains a sector axis. Thus even one aligned intersection plus every complex overlap fails to force the second or select k = 1. Without the alignment rule the [regular solutions](NEARBY.md) also allow nearby strengths under fixed six magnitudes.

Consequently the physical identification cannot follow from source overlaps alone. The six-value result trades a numerical population input for a geometric incidence condition within the shared writer family. It neither derives that condition nor supplies an interaction, temporal stability or population selection. A next test is whether the actual logical encoding maps or their reduced channels distinguish the incidence condition without specifying an external sector frame. That would require information beyond their mutual operator Gram, which is identical in the control.
