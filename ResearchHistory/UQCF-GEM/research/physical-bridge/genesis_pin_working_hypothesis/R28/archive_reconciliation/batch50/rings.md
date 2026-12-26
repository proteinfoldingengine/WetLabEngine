# How close can the readings be?

**A conditional result from this recovery.** In the archived 7 × 7 model, two admissible rules can agree on the circulation around all 18 squares within two steps of the changed edge, yet differ farther away. Three particular circulation readings within three steps determine the entire rule. The radius applies specifically to single-face circulation readings for that input.

## Fixed assumptions

Work over the reals with vertices modulo seven, oriented edges in the positive coordinate directions and counterclockwise faces indexed by their lower left corner. Let B give head minus tail, C give the boundary of each face, and Q be the zero-sum vertex vectors. A rule J maps Q linearly to currents, obeys B J(q) = −q and respects all translations, coordinate exchanges and reflections. Edge reversal carries a minus sign. The response to the unit horizontal defect from (0,0) to (1,0) is probed using ordinary signed sums around faces, Cᵀ J(q). Measure distance by steps between faces sharing an edge, starting at either incident face (0,0) or (0,6), with wraparound.

Take J₀ to be the gradient solution. It respects the symmetries and has zero circulation. Every admissible J differs from J₀ by a linear equivariant map Q → ker B. The [two character computations](symmetry.md) give this difference space dimension 3. The test below also constructs three independent maps.

## Three adjustable currents

For an edge from v to v+e in unit direction e, set F(q)(v,e) = q(v+2e) − q(v−e). This reverses sign with the edge. Let A sum values over the four neighboring vertices. Define

`Kᵢ(q) = C Cᵀ F(Aⁱq),   i = 0, 1, 2.`

Every Kᵢ has zero boundary because BC = 0. All respect the group because A commutes with the action, F uses oriented displacements, and the face orientation signs cancel in CCᵀ. These maps are a convenient basis for the comparison. Their construction does not postulate that the model implements them.

Apply Cᵀ to these three currents for that same unit defect. The relevant rows are

| Face | Distance | K₀ | K₁ | K₂ |
| --- | ---: | ---: | ---: | ---: |
| (0,1) | 1 | −10 | 12 | −24 |
| (0,2) | 2 | 2 | −12 | 26 |
| (1,2) | 3 | −1 | 7 | −19 |

Their determinant is −364, proving independence and giving a complete three-reading test. Any fewer than three *scalar linear* readings leave a nonzero kernel. The [integer replay](rings.py) obtains these entries directly by edge differences and checks the four group generators on every oriented basis edge's boundary.

## Why all 18 nearby readings still fail

The combination **6K₀ + 53K₁ + 24K₂** gives zero circulation through distance two and −91 at (1,2). Adding it to J₀ changes neither the imbalance nor any of those 18 readings. The [full signed array](rings.json) lists rows in increasing y and columns in increasing x. For an independent short check, by reflection one need only test (0,0), (1,0), (0,1), (2,0), (1,1) and (0,2). The six rows in order are

`(0,0,0), (5,−6,12), (−10,12,−24), (−6,12,−25), (5,−6,12), (2,−12,26).`

Their dot products with (6,53,24) vanish. For the incident faces, write the dipole as the difference between two point sources, each with its uniform mean removed. For each endpoint separately, reflection in the face diagonal through that endpoint fixes its centered source and reverses the orientation of the face, forcing zero circulation. The first nonzero row gives rank one. The first two rows of the table give rank two. Cumulative ranks at distances 0 through 3 are therefore **0, 1, 2, 3**, on 2, 8, 18 and 31 faces. Translation and rotation carry the counterexample to every other single unit edge with the same observation rule. We make no assertion that individual edge currents, or arbitrary combinations of sources measured elsewhere, are indistinguishable.

## What can select the distributed response?

If the three specified readings are zero, the rule must equal J₀ throughout Q. No separate inner-product optimization enters this identification. The *requirement* that those readings vanish remains an extra condition. The balance equation alone gives no such values.

A related result holds on every square periodic grid of side L ≥ 3. Require balance and zero circulation on every face for every input. Two solutions can still differ by a constant flow in each direction. If the choice of current is additive and translation-equivariant, each constant coefficient relative to J₀ is an additive translation-invariant function of q. Summing q over all translations gives zero. Additivity therefore forces L² times each coefficient to vanish. The gradient is unique under these conditions.

Both qualifications matter. [Fixing one cut](cuts.md) gives an additive choice that fails translation covariance. Without additivity, one may add a constant flow with vector components

`hₐ(q) = Σᵥ q(v)² [q(v+eₐ) − q(v−eₐ)].`

This is odd, translation invariant and transforms as a vector under the square symmetries. It preserves balance and all face circulations. For the specified unit source it gives (2,0), and doubling the source multiplies it by eight. Thus even all zero circulations can allow a different nonlinear response. None of the supplied conditions derives a physical field, order or interaction.
