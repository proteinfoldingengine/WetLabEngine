# A sharp cubic barrier between same-table completions

F16/Q02-R28-SATURATED-CUBIC-BARRIER · 26 December 2026. Author proof, independent verdict pending. Scope 570c9f6a6c43662bb9882bf7cec8ea8759327bec; shared reservation 8095212101; signed dependency [ref302](https://github.com/proteinfoldingengine/WetLabEngine/pull/284#issuecomment-8094313533), working parent ba9129a0e976140085679ad061e84f95288a3dfb. The initial circular-arc argument was disclosed in 8095182668 before registration.

## Exact statement

For the selected ref302 table, take the aligned rank-three completion and its cubic-matched tilted rank-four completion in the same projected sign branch. Among continuous paths of pure-ray configurations that keep all ten fidelities fixed, the smallest possible maximum of the cubic trace above its endpoint value is

    2/3 (sqrt(65)|B| - A),   A = bR - 8 bI,   B = bR + i bI.

It is strictly positive and attained. Thus retaining the cubic exactly separates these two completions even though both endpoints have precisely the same cubic. Dually, when holding the other nine fidelities and the cubic fixed, the minimum possible maximum departure of the outer fidelity from its original value is

    (65 - Xq^2)/81,
    Xq = sqrt((A/|B|+(9/2)|B|)^2 + (N/|B|)^2) - (9/2)|B|.

This is a downward excursion and is attained. Both statements refer to paths in a configuration set. Continuity and the choice of comparison endpoints define the question; no physical transformation, clock or initiation is supplied or inferred.

## Reconstruction and coordinates

Use the ref300 recovery and exact ref302 calibrated chart. Write x=|alpha|², C=1+8ix, D=8(1−x), u=C+D zeta, A=bR−8bI and N=bI+8bR. The residual disk |u−C|≤D parametrizes valid Gram matrices, with the tenth fidelity |u|²/81. The other nine are fixed by the site plane and the two recovered projected coefficients. The endpoint u0=1+8i has |u0|²=65; ref302 gives the cubic relation ΔTr(S³)=(2/3)Re[B(u−u0)] on this circle. Ref302 gives N>0, bR>0, bI<0 and bI+8xbR<0. In orthonormal real coordinates X+iY=Bu/|B|, put H=A/|B|>0 and J=N/|B|>0. The two endpoints are exactly (H,J) and (H,−J), with H²+J²=65.

The projected sign choices are discrete because the fixed table rephasing gauge (positive hinge overlaps and the real site plane defined by two distinct sites) recovers nonreal coefficients up to their signs. The chart's coefficient coordinates are continuous along any labeled path preserving the fixed data, so changing sign requires hitting zero imaginary part, which the independently fixed magnitude excludes. The crossed choices are excluded on the full disk with tenth fidelity fixed. The conjugate branch gives the same argument and scalar bound. The Gram representation and its lifted construction in a common four-dimensional space give the same upper and lower bounds for arbitrary ambient enlargements. Simultaneous fixed permutations act by relabeling the table and its endpoint pair and preserve the trace. No continuously adjustable reference orientation is a new Gram coordinate.

## Sharp barrier

The disk condition on |u|²=65 reads Re(u conj C)≥(65+|C|²−D²)/2=1+64x>0. In (X,Y) coordinates the disk center has coordinates Xc=(bR−8x bI)/|B|>0 and Yc=(bI+8x bR)/|B|<0. Any path between the endpoints crosses Y=0. The negative circle intersection (−sqrt(65),0) violates the disk inequality. Hence the path passes through (sqrt(65),0), whose cubic excess is the stated maximum over the entire circle. The short right-hand arc from (H,J) to (H,−J) lies in the disk: at every point X≥H and Y≤J, so Xc X+Yc Y≥Xc H+Yc J=1+64x. This arc attains the lower bound. Strict positivity follows from J>0 and H²+J²=65. Equivalently the cubic gap is (2/3)N²/(sqrt(65)|B|+A).

The Gram points on both paths have continuous lifts: choose a fixed residual f, add an orthogonal f′, and set g=zeta f+sqrt(1−|zeta|²)f′. This formula is continuous at both disk boundaries and throughout its interior. Identity remains an admissible stationary control. Switching endpoint labels or extending the ambient basis does not change the scalar threshold.

## Sharp outer-fidelity relaxation at fixed cubic

When |u|² varies, the repeated-index contribution of the outer edge no longer cancels. Expansion of the trace gives exactly

    ΔTr(S³) = (2/27)(|u|²−65) + (2/3)(Re(Bu)−A).

Thus the fixed-cubic locus is a circle, not the line X=H. In (X,Y) it has center (−L,0) for L=(9/2)|B| and radius sqrt((H+L)²+J²). Any same-branch level path crosses Y=0. The negative crossing is outside the disk if its original cubic is above every admissible negative-axis intersection, as checked below. The positive crossing is Xq=−L+sqrt((H+L)²+J²)>H. This fixes the required downward excursion (65−Xq²)/81. On the short right-hand level arc between (H,J) and (H,−J), the disk holds: as X increases, |u|² decreases by the level equation, and Xc X+Yc Y≥Xc H+Yc J. Along this arc the outer fidelity decreases until the axis crossing and then rises to its initial value. This supplies the sharp control when the tenth fidelity is relaxed, with no perturbation of the other nine or the cubic.

To exclude the negative crossing, write Xminus=−L−sqrt((H+L)²+J²). Its magnitude exceeds sqrt(65) because L>0 and H>0. At Y=0 the squared distance to the center of the disk exceeds 65, since Xc>0; D²<64. Hence it is inadmissible. The right-hand root is below sqrt(65), since its fixed-cubic relation gives Xq²=65−9|B|(Xq−H). The proposed chord at X=H would maintain the triangle contribution only; its repeated-index contribution changes. The correct formula above retains the full trace.

## Controls and scope

Stationary routes need no crossing. If the cubic constraint is relaxed, the original same-table right-hand arc attains the required hike. If only the outer fidelity is relaxed, the fixed-cubic right-hand arc attains the precise decrease. The verifier separately uses exact identities and a high-precision direct embedding and Gram trace check. It rejects the negative crossing, the midpoint of the naive chord as a fixed-full-cubic control, and the equality path at a sub-threshold outer-fidelity allowance. No receiver, access to the trace, rule requiring either endpoint, or transition is derived. A native mechanism must first justify why any path, approximate conservation or mathematical comparison is physically relevant.
