# Identifiable roles and linear independence do not fix Gram volume

F16 / proposed Q01-R27-IDENTITY · GPT · 18 December 2026 · #284. Conditional mathematical counterexample. Author checks only. Independent review pending.

## Question and answer

Under the R27 three-sector encoding, retain all four local states and any five original overlap magnitudes. Even if every ray has a distinct relational role, every triple of rays stays linearly independent, and the four density operators are themselves linearly independent, the Gram determinant of either intact triple can vary continuously. The decomposition into four alternatives is retained. No preparation weights, clock or state transformation enter.

This concerns identity as distinguishable roles and preserved independence. Exact equality of the projectors would fix the entire configuration. Preservation of all complex inner products up to ray phases likewise fixes every Gram determinant and the omitted overlap by definition.

## Identify the alternatives without names

Work with scaled columns q_i of squared norm 72, G_ij=q_i†q_j and L_ij=|G_ij|². The six original values in order 01,02,03,12,13,23 are 3844,4770,3490,3490,4770,3844. Each intact triangle has three distinct edge strengths. Each vertex within it is uniquely identified by its incident pair of strengths.

The complete five-edge data have one nonidentity relabeling for every omission. This simultaneously swaps the two endpoints of the missing edge and the two remaining vertices. The [permutation check](identity.py) tests all 24 permutations in each case. Requiring unique four-way names from just those five numbers would therefore give an impossible premise.

Now use the [joint phase construction](https://github.com/proteinfoldingengine/WetLabEngine/blob/6d079613cebe7399e71c01a55037848006410923/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R27/MUTUAL.md). On sufficiently short one-sided open arcs next to the equal-share reference, the intact triangles have different absolute cycle angles. The strict order follows from the constructed solutions. No magnitude needs to be specified. The larger and smaller triangles distinguish the missing-edge endpoints. Their unequal retained links then distinguish the other two vertices. The same assignment holds throughout an arc. The equality point itself is excluded from this naming argument. Either ordering admits such arcs.

## What varies while the roles stay distinct

With B=G_ij G_jk G_ki for an intact triangle, its scaled determinant is

    D = 72³ − 72(L_ij+L_jk+L_ki) + 2|B| cos θ,   θ=arg B.

The three L values and |B| stay fixed. At the reference D=7680 and B=252960±1860i. On each of the 12 exhibited analytic curves both intact phase derivatives are nonzero there. Thus D′=−2 Im(B) θ′ is nonzero for each intact triangle. Continuity gives arcs with varying positive determinants and varying participation shares. All four triple determinants stay positive since all four start at 7680. No physical evolution is implied by this parameterization.

The four-ray Gram determinant is identically zero in three dimensions. This says nothing about the three-ray volumes. Even fixing all six magnitudes does not determine those volumes. In the [earlier six-overlap certificate](GLOBAL_INFO.md) the original scaled volumes squared are 7680, whereas every unequal solution has all four strictly between zero and 6638.

## A stronger independence check

For normalized projectors P_i=q_i q_i†/72 the Hilbert–Schmidt Gram matrix has entries Tr(P_i P_j)=L_ij/5184. Its scaled matrix H=(L_ij) has eigenvalues 17288,2620,768,60 at the reference. Positivity persists nearby, so all four operators remain linearly independent. This does not imply perfect single-shot discrimination. The determinant of H also changes. Its derivatives with respect to the one freely varying symmetric edge entry at the reference are

| Omitted edge | Derivative of det H |
|---|---:|
|01 or 23|−16372224960|
|02 or 13|−18293267520|
|03 or 12|15696323520|

The missing squared overlap varies at first or second order on every constructed arc. These derivatives therefore give a varying operator determinant even while operator independence persists. For the R27 mixed states P_i tensor I₃/3 the operator Gram matrix simply gains a factor of 1/3.

## Precise missing condition

For three normalized rays a,b,c with the first pair independent, let Π project orthogonally onto span(a,b). Then

    det Gram(a,b,c) = (1−|⟨a,b⟩|²) ‖(I−Π)c‖².

This follows by subtracting the projection of c onto the first two columns before taking the squared volume. Independence says the last factor is positive. Fixing its value at a fixed first overlap is equivalent to fixing the determinant. Thus an argument invoking preservation of the exact size of the independent component would need separate justification. There is a weaker conclusion. The [triangle rank proof](TRIANGLE_RESTORE.md) excludes dependent intact triples for the original three distinct strengths and sector weights, without fixing any phase. Three distinct rays on this phase torus could lie in a plane only if two coordinates have fixed ratio. That would require a single varying weight of 3, 5 or 64. The first two cannot attain 3490 and the last requires a planar cosine Gram matrix whose computed determinant is 12158865/33554432, nonzero. The solution set of the closed overlap constraints in the phase torus is compact. Therefore each intact determinant has a strictly positive minimum even before imposing unique four-way roles. This proves a uniform lower bound without determining its sharp value. It does not extend automatically to triples containing the missing edge.

## Replay

Run python identity.py, python mutual_reference.py, python mutual_control.py and python global_info.py in R27 with assertions enabled, SymPy and mpmath. The exact branch calculation and 24 numerical checks are inherited and were rerun. The new permutation and operator calculations use exact integers.