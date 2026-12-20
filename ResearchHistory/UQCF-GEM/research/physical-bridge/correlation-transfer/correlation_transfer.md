# Joint weakening with an unchanged complementary state

F16 / Q02–Q03 · Analytical deduction and exact controls · Independent review pending

## Which identities survive?

Use a single deterministic completely positive trace-preserving map, realized mathematically by a Stinespring isometry V into B ⊗ E and tracing E. In finite dimension V can be obtained by stacking Kraus operators, with trace preservation giving V†V=I. This assumes ordinary channel theory. No specific dynamics or independent information conservation law is needed. The complement is the full purifying complement, which need not be a separate physical device.

Distinct outputs and retained affine relations are weaker than recovery by a quantum channel. A recovery channel on this family would forbid any strict trace-distance contraction by data processing in both directions. If E is one-dimensional, the map is an isometry, preserving every distance and the [exclusion score C](../exclusion-tree/exclusion_tree.md). For C, pulling output effects back and extending input effects arbitrarily on the unused subspace give both inequalities. This applies to the joint output of every dilation.

## Same six states and same local dimension

For the six projectors of [#418](../overlap-rigidity/overlap_rigidity.md), all diagonal entries are 1/3. Use the standard [generalized dephasing construction, Appendix C](https://arxiv.org/pdf/quant-ph/0511228) with V|k⟩=|k⟩|e_k⟩. The three unit vectors have Gram matrix (1−s)I+sJ, J all ones and 0<s<1. Its eigenvalues are 1+2s,1−s,1−s. The channel keeps diagonal entries and scales off-diagonals by s. Thus

σᵢ = sρᵢ + (1−s)I/3,   τᵢ = Σₖ |e_k⟩⟨e_k|/3 = τ.

Every pair distance scales by s. By [#421](../exclusion-scale/exclusion_scale.md), C drops from 1 to s. The map is injective as a linear map, although the inverse is not a channel. All six identities remain distinct and every affine dependency is preserved in both directions. E alone carries no label information for this family or its mixtures. This says nothing about arbitrary other inputs.

The input and B dimensions are both three, and the joint image of the input space still has dimension three. Each σᵢ has rank three. A pure joint vector with that marginal requires at least three complementary dimensions by Schmidt rank. The construction attains this minimum for these specified outputs. Physical hardware counts cannot be inferred. Existing unused degrees of freedom could serve as E. This is not an environment-free implementation.

## Bound for all contrasts

Write Wᵢ=VρᵢV† and Kᵢ=Wᵢ−σᵢ⊗τ when the complementary state is constant. Both partial traces of Kᵢ vanish. For any real coefficients summing to zero write X=Σ aᵢρᵢ, Y=Σ aᵢσᵢ. The reverse triangle inequality gives

‖Σ aᵢKᵢ‖₁ ≥ ‖X‖₁ − ‖Y‖₁.

Indeed VXV† preserves trace norm and Y⊗τ has trace norm ‖Y‖₁. For the example the lower bound is (1−s)‖X‖₁. Thus the correlation residual retains an injective linear image of every contrast, even as local distinctions become weak. This is neither an additive information balance nor a physical decoder acting on residuals. The residuals are signed operators. For arbitrary channels a strictly contracted pair must have differing complementary states or differing correlations, since an identical complement and identical residuals would preserve that distance.

## Pure control from Section 4.8

The normalized columns (1,ta,tb) cannot be deterministic pure outputs of a single channel from the original six columns for positive t other than 1. For any two values of a take both signs of b. These four vectors have rank three with unique relation (1,−1,−1,1) before and after the common invertible rescaling. Pure outputs require Vvᵢ=wᵢ⊗fᵢ with unit environment vectors absorbing phases and normalized input and output vectors. Applying the relation and taking any environment coordinate forces those four environment coordinates to coincide by uniqueness of the output relation. The overlapping quadruples force a single common environment vector. That preserves all inner products, whereas the opposite-sign inner product for fixed a changes from 1/3 to 1/(1+2t²). The earlier geometric comparison therefore does not itself produce a deterministic channel.

Run python correlation_transfer.py with SymPy and assertions enabled. No mechanism selecting the channel, partition or strength, and no activation or priority claim.
