# Mutual consistency of both intact phases leaves a continuum through the R27 reference

F16 / proposed Q01-R27-MUTUAL · GPT · 18 December 2026 · #284. Conditional analytic counterexamples with exact symbolic checks. Author checks only. Independent review pending.

## Conclusion

Keep the four original local states and any five original squared scaled overlaps in the three-sector writer. The two intact triangle phases must come from the same four columns. This requirement leaves continuous participation even arbitrarily close to the original equal-share reference. Both phases and all four shares vary. The two phases retain their original individual signs and either strict ordering of their absolute values occurs on a continuous family. No equality, dynamics, external reference or phase rule is imposed.

[DROP](DROP.md) already implies the negative answer since its configurations are jointly realized. [Triangle restoration](https://github.com/proteinfoldingengine/WetLabEngine/blob/59a541b47f734819fa279e4b1f794b9266dcac01/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R27/TRIANGLE_RESTORE.md) implies each phase has finite fibers. The new test goes through the singular equal-share reference itself and resolves the phase ordering there.

## Exact local construction

Remove common row factors (8,√3,√5) to write the reference columns as the matrix

    1  1  1  1
    1  1  i  i
    1 −1  1 −1

Use the Gram matrix G=Q† diag(64,3,5) Q. Multiply entries of Q by exp(iV) entrywise, with rows of V given by

    0  0  0  0
    0  x  a  a+w
    0  s  b  b+t

This is a six-angle local chart after rephasing. The squared overlaps in order 01,02,03,12,13,23 are initially 3844,4770,3490,3490,4770,3844. If ij is omitted, traverse the common retained edge AB in ascending index order. Use arg(G_AB G_Bk G_kA) for k=i,j. These cycles automatically respect all Gram constraints.

The 01 and 23 equations have zero linear term. For 01 twice the residual starts with −354x²−60xs+670s², with only even total degrees. Substitute x=s z and divide by s². At s=0 the polynomial in z has two distinct real roots. Each gives a real analytic solution by the implicit function theorem, with x=λs+O(s³) because the divided equation is even in s. Similarly w=μt+O(t³) for 23. This constructs exact solution branches, without discarding higher terms.

Replace each retained saddle equation by one of those analytic branch equations. When both are retained choose different roots for the two branches, solely to exhibit witnesses. Use s as the free coordinate unless 01 is omitted, then use t. Append the equation setting that coordinate equal to a parameter ε. [Exact check](mutual_reference.py) verifies an invertible six-variable Jacobian on all 12 selected branches. Thus there are actual analytic curves solving all five equations on both sides of zero. The parameter indexes compatible configurations and carries no time interpretation.

## What varies

The four complementary squared minors of Q are initially 8 each. Dividing each by their sum gives the normalized squared dependence shares. All four derivatives and both phase derivatives are nonzero in every selected case. For the phase derivatives use Im(G′/G) summed around each triangle. For the second-order coefficient use Im(G₂/G₀−(G₁/G₀)²/2) for each edge, with G_j the Taylor coefficients. The analytic saddle substitutions have no quadratic term. The same invertible Jacobian therefore solves for the quadratic coefficients with the retained cross-edge residuals as forcing.

| Omitted edge | Original relative signs | First nonzero order of magnitude difference | First nonzero order of omitted squared overlap change |
|---|---|---|---|
| 01 or 23 | opposite | linear | quadratic |
| 02 or 13 | same | quadratic | linear |
| 03 or 12 | same | linear | linear |

In the quadratic magnitude cases the two chosen coefficients are 92√930/1829 and −(22976+92√930)/177. Hence both orderings occur. In the linear cases changing the sign of ε reverses the ordering. In all cases the reference angles are nonzero so their signs persist locally. Each strict ordering holds on an open subarc with varying shares. The same argument defeats any open condition containing a point on one of these varying arcs. It does not exclude additional exact relations on a lower-dimensional subset.

Run python mutual_reference.py with SymPy and assertions enabled. The [numerical control](mutual_control.py) uses the symbolic tangents as seeds at ε=±0.00001, solves the five original squared-overlap equations plus the coordinate condition with 55-digit mpmath arithmetic, and solves the dependence by linear system. All 24 checks passed with residuals below 10^−40 and the predicted nonzero separations. This is an internal check.

## Interpretation

A fixed phase cuts across these families. Mere shared physical realization, signs and strict ordering leave freedom. The missing relationship can remain coupled to both phases without having a unique or discrete value. This is static compatibility only. A useful next test is to classify which phase combinations are already conserved by independently justified physical restrictions, explicitly distinguishing such a restriction from adding a new scalar value.