# How much collective exclusion can the geometry support?

F16 / Q02–Q03 · Conditional geometry and exact controls · Independent review pending

For any finite family of n ≥ 2 density operators in finite dimension define

C = 1 − max Tr H over Hermitian H ≤ ρᵢ for every i.

H may be indefinite. Requiring H positive would change the problem. This is the dual of the unweighted [state exclusion SDP](https://doi.org/10.1103/PhysRevA.89.022336) with the optimum subtracted from one. Strict feasibility follows from H = −I and effects I/n. Thus C = 1 − min Σ Tr Eᵢρᵢ over positive effects summing to I. No apparatus or execution is required for the operator definition. The choice of functional is explicit. It is permutation invariant and unchanged by duplicating a state. Zero effects are allowed, so a subset can certify the whole family.

## Two bounds from operator order

Write D for half trace norm distance, L for minimum spanning tree length in D and Δ for diameter. Then

Δ ≤ C ≤ min(1,L) ≤ (n−1)Δ.

For a pair A,B the greatest feasible trace is 1−D(A,B). Indeed A−H is positive and dominates A−B, so its trace is at least the trace of the positive part of A−B by projection onto the positive eigenspace. H=A−(A−B)₊ attains the bound. Adding constraints cannot increase the maximum trace.

Root any spanning tree anywhere and set H equal to the root state minus the sum of (ρ_parent−ρ_child)₊ over its edges. Along each root-to-vertex path the unsubstituted differences telescope. Replacing them by positive parts and subtracting all remaining positive terms gives H ≤ every vertex state. Its trace is one minus tree length. H=0 is also feasible. No tree, root, or correspondence across families needs to be supplied. In particular C=1 forces every spanning tree to have length at least one. In the six-projector example of [#418](../overlap-rigidity/overlap_rigidity.md) a certified triple already gives C=1, yet each pair has D<1.

## Sharp range for equidistant families

For each n and common pair distance d in [0,1], every C between d and min(1,(n−1)d) occurs if dimension is free. Diagonal density operators suffice. Their maximum feasible trace is the sum of column minima of the rows of probabilities, by taking diagonals.

Let U=I/n and Pᵢ be the coordinate projectors. U+d(Pᵢ−U) gives the lower endpoint. U−d(Pᵢ−U) gives the upper endpoint up to d₀=1/(n−1) by direct substitution. For d>d₀ take the latter family at d₀ in a weighted direct sum with the orthogonal family Pᵢ, with weight (d−d₀)/(1−d₀) on the orthogonal block. Both have C=1. Weighted direct sums interpolate both distances and C linearly by the diagonal formula. Interpolating the endpoints at fixed d proves the entire interval. Equal distances are a sharpness test only.

## Vary every pair

Take diagonal rows (0,a,1−a), (b,0,1−b), (c,1−c,0) for a=1/2+t, b=1/2−3t, c=1/2+2t and 0<t<1/6. C=1 throughout. Sorted distances are 1/2+t, 1/2+2t, 1/2+3t. More generally a,c,1−b can vary independently in the open region 1/2<a<c<1−b<1. Every tree still costs at least one. These are commuting examples, so the restriction does not diagnose specifically quantum incompatibility.

For any family, blending each state with a common density τ as sρᵢ+(1−s)τ scales D and C by s for 0<s≤1, by affine substitution for H in both directions. All distinct states stay distinct. Even C>Δ can therefore persist at arbitrarily small scale. At fixed n the inequality relates two varying quantities. No unconditional positive distance floor, conservation, correspondence or activation follows. With unrestricted n even C=1 allows Δ=1/(n−1) tending to zero.

Run python exclusion_tree.py with assertions enabled. The exact rational controls cover the diagonal examples and a finite grid. The operator proof supplies the general result. No literature priority claimed.
