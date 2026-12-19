# When collective distinguishability detects incompatibility

F16 / Q02–Q03 · 19 December 2026 · Proof and exact controls · Independent review pending

## Answer and scope

Follow-up to [PR 409](https://github.com/proteinfoldingengine/WetLabEngine/pull/409). Distinct identities alone cannot protect incompatibility. Knowing every original pairwise trace distance also fails. But in finite dimensions the qualitative shape of distinguishability across mixtures determines whether two signed differences commute. It does not force the operator equality required in PR 409. This is a statement about static data and requires no particular transformation. It uses the standard quantum mixture rule and trace distance. Neither is derived from mere identity.

## Three curves suffice for a triangle

For states A,B,C consider the three functions formed by cyclic permutation of

    f_A(t) = ½ ‖A − ((1−t)B+tC)‖₁,      0 ≤ t ≤ 1.

Then [A−B,B−C]=0 if and only if all three curves consist of finitely many straight segments. Thus the pattern of exact midpoint equalities on all subintervals suffices. Numerical distance values need not be preserved. This is a qualitative preservation condition over a continuum. A single strict midpoint inequality may straddle a corner and does not certify noncommutation.

Proof. Set X=A−B and Y=B−C. Every xX+yY is a combination with coefficients (x,y−x,−y) summing to zero. Up to a sign and nonnegative scaling it is one state minus a mixture of the other two. The six sign cones are spanned by these segments and their negatives. By homogeneity, finite piecewise linearity of the three curves is equivalent to finite piecewise linearity of N(x,y)=‖xX+yY‖₁ on the plane.

If X,Y commute, simultaneous diagonalization writes N as a sum of absolute values of linear forms. For the converse, use the following general argument valid for any finite-dimensional Hermitian X,Y.

Split into mutually orthogonal common reducing subspaces until each block is irreducible. Trace norm adds over these blocks. If a block has dimension greater than one, its two matrices must be linearly independent. Their real span contains a nonzero traceless matrix, hence one with both positive and negative eigenvalues. Indefiniteness persists on an open set. Choose a point there in the interior of a linearity cone of N. Take S to be the sign of the full pencil at this point, zero on the kernel.

For a Hermitian M, Tr(SM) ≤ ‖M‖₁. Equality holds at the chosen point. The difference between these two functions of the coefficients is linear and nonnegative nearby, hence vanishes nearby. Equality forces each positive eigenvector of M into the +1 eigenspace of S and each negative eigenvector into the −1 eigenspace. This follows by expanding the trace in an eigenbasis and using −I ≤ S ≤ I. Thus every nearby M commutes with S, even if singular. So X and Y both commute with S. On the selected block S has both signs, contradicting irreducibility. All blocks are one-dimensional. This proves the equivalence.

The same proof applies to any two zero-sum combinations whose coefficient correspondence is retained. For general label sets each such combination is a positive multiple of the difference of two normalized mixtures, unless all coefficients vanish. Related work on polyhedral geometry and commutation uses joint numerical ranges [Li, Poon and Wang](https://arxiv.org/abs/2002.02768). The proof above concerns the trace norm directly. No literature priority claim is made.

## Replay of PR 409

For the inherited qutrits in label order, the first curve is

    f_A(t) = ½ [(1+t)/6 + √((1513t²+138t+369)/1620)].

The two-dimensional upper block of the pencil has determinant −(367t²+12t+81)/1620. Its two eigenvalues have opposite signs. The third entry is −(1+t)/6. For the radicand r, the numerator 2rr″−(r′)² equals 15376/18225, strictly positive. Thus this single curve is strictly convex over the whole interval. Any finite-dimensional realization matching its strict midpoint inequalities throughout the interval has incompatible differences. This conclusion does not prescribe their commutator.

## Pairwise data fail

Three diagonal qutrits, uniform on different pairs of coordinates, have all trace distances 1/2. Three pure qubit states embedded in a qutrit, with Bloch vectors at equally spaced azimuths, radius 1/√3 and height √(2/3), also have all distances 1/2. Both support intersections are zero. The first difference commutator vanishes, the second has squared Hilbert–Schmidt norm 3/8. Their first midpoint distances are 1/2 and √3/4. These triples also have identical affine independence. The single midpoint distinguishes these particular constructions only.

## Why exact compensation does not follow

Take core states A=(I+X)/2, B=(I+Z)/2 and C=I/2, with Pauli X,Z. Compare the two families ρᵢ ⊗ τ and ρᵢ ⊗ ω with τ=I/2 and ω=diag(3/4,1/4). Both occupy four dimensions with zero common intersection. The extra factor is independent of the label. Discarding and replacing this factor implements the comparison in either direction. Every decision procedure on one family can be simulated on the other by prefixing the appropriate channel. This illustrates statistical equivalence as studied in [Kuramochi](https://doi.org/10.1063/1.4986247). Tests about the choice of realization itself are outside this equivalence.

For a fixed ancillary density κ, the pair commutator is [ρᵢ,ρⱼ] ⊗ κ². Only AB changes, since C commutes with both. The difference commutator changes with it. Its squared Hilbert–Schmidt norm goes from 1/16 to 41/256, excluding even unitary equivalence of those operators. The two possible values are both nonzero. No literal enlargement is needed between the two descriptions.

Therefore PR 409's conditional lower bound of n−1 changed pairs remains valid with its fixed triangle operators, but fails under operational equivalence alone. The difference is attributable here to a label-independent component. Treating that change as a physical redistribution of distinguishing information would overstate the result.

## Why a finite sample is insufficient without further constraints

For any finite choice of directions in the (x,y) plane, the noncommuting pencil from the pure triple has norm √(x²−xy+y²), the support function of a centered ellipse. Take the convex hull of its supporting points at the sampled directions and their negatives, adding further opposite boundary points if needed for dimension two. This centrally symmetric polygon matches the sampled support values exactly. It is a sum of centered segments, as seen by taking one edge vector from each opposite pair and adding the segments with those edge vectors. The resulting polygon has the same ordered edges and center. Its support function is a sum of absolute linear forms. Each term |ax+by| is realized by a diagonal pair of entries ±(ax+by)/2. They define traceless diagonal X and Y. Use states I/d+εX, I/d, I/d−εY with ε small enough for positivity and shrink the original triple toward its common maximally mixed reference by the same factor. All sampled trace norms then agree exactly while commutation differs. This rules out a fixed finite sampling list universally deciding the question with unrestricted dimension, not a finite certificate under additional promises.

## Verification

Run python distinction_geometry.py with Python 3 and SymPy, assertions enabled. The text output records exact checks of both controls and the inherited curve. The general equivalence and finite sampling argument are analytical. No interaction, physical access to mixtures or dynamical initiation follows.
