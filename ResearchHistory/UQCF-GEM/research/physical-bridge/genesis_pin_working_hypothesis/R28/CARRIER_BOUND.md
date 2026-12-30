# Quantitative supplement to §5.6.27 [225]

F16 / Q02-R28-CARRIER-ASSOCIATIONS · [Base proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/8e2d3c506f07c51b31087ceaaf23f440f6fb85dc/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/CARRIER_ASSOCIATIONS.md). Same archived pointer, one silent direction z, one common joint channel preserving all orthogonal pure pairs. The bound below is sufficient, with no claim of optimality.

For every input, the weight J outside z obeys

    J ≥ (1 − √109 / 11) / 2 > 0.025.

Use an isometric dilation of the joint channel. This is a proof representation, with no physical environment assumed. The rank-one label argument in the base proof gives the dilated vector Σᵢ (Uψ)ᵢ |i⟩ |wᵢ⟩, where wᵢ is a fixed unit vector on carrier and dilation space. Orthogonal inputs have orthogonal joint output supports. Tracing the joint output out of their dilated cross term therefore gives zero, by expanding the two vectors in a basis adapted to those supports. Applying this fact also to the plus and minus superpositions of a logical basis shows that the two basis dilation marginals coincide. By linearity the dilation marginal is a fixed R on all normalized inputs.

Write Rᵢ for the dilation marginal of wᵢ. Then Σᵢ pᵢ Rᵢ = R for pᵢ = |(Uψ)ᵢ|². The three effects U†[i]U are linearly independent. Indeed, if a diagonal form vanishes on n⊥, test vectors supported on each pair i,j with entries nⱼ and −nᵢ. Each pair of coefficients divided by the respective nᵢ² must sum to zero, forcing all three to vanish. Applying independence entrywise gives Rᵢ = R. Hence every conditional carrier state has largest eigenvalue r = λmax(R) by the Schmidt decomposition, so 1−J ≤ r.

For pure ψ, project the carrier onto z and the dilation space onto a leading eigenvector of R. These commuting projections succeed jointly with probability at least r−J ≥ 1−2J. Their joint projector on those two factors has rank one, so this probability is at most λmax(D), where D is the pointer state, again by Schmidt decomposition.

Each pᵢ ≤ 1−nᵢ² ≤ 9/11. The maximum sum of squares under that cap on the probability simplex is (9²+2²)/121, attained at a permutation of (9,2,0)/11 in the relaxed simplex. All off-diagonal squared Gram entries are at most 2/3. Thus

    Tr D² ≤ 2/3 + (1/3) Σᵢ pᵢ² ≤ 109/121.

Combining λmax(D) ≤ √(Tr D²) with 1−2J ≤ λmax(D) gives the bound. Affinity of J extends it to mixtures. This does not prescribe a minimum by hand. It derives a floor from specific pointer data, distinguishability and silent capacity. Occupancy does not imply an event.
