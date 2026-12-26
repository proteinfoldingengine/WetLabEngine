# What forces occupancy before label selection?

F16 / Q02-R28-UNSELECTED-OCCUPANCY · [Scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/a98f01135bad21792dcd01c16f401c841c883bdc/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/UNSELECTED_OCCUPANCY_SCOPE.md) · [Verifier](unselected_occupancy.py) · [Replay](UNSELECTED_OCCUPANCY_REPLAY.txt)

## Question and source boundary

[§5.6.20](https://github.com/proteinfoldingengine/WetLabEngine/blob/5bd661a299b19459a9cba4b29186eccc6c91c187/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/FIXED_LOSS.md) left open whether an input must meet the span V of Q_z a and Q_z b, with [r]=|r⟩⟨r| and Q_r=I−[r]. Its three raw losses vanish together exactly when J=Tr(Π_V M)=0 for carrier density M. If ⟨z|a⟩ and ⟨z|b⟩ are nonzero, J>0 ensures at least two positive weights.

[upstream.py lines 38–53](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/single_occurrence_reference/upstream.py#L38-L53) defines two isometries before its [pointer projection](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/single_occurrence_reference/upstream.py#L67-L74). The raw one pairs each label with one of a,b,z. The settled one pairs all three with z. We compare their carrier marginals with the same [three existing effects](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/native_closure_entry/receiver.py#L33-L77). This evaluates a static relation on the states defined by the code. The archived caller need not run these tests at this point. No history, output preservation or new label selection is assumed.

## A dimension-independent comparison

Let α=|⟨z|a⟩|² and A=Tr([a]M). If J=0, positivity confines M to V⊥. Projecting a into V⊥ leaves exactly z⟨z|a⟩, so A=α Tr([z]M)≤α. Therefore **A>α forces occupancy**. Equivalently the inherited Q_a expectation on M is smaller than on z. No numerical margin, choice of support or dimension is required. The comparison is sufficient. Its failure does not imply silence.

More quantitatively, decompose a into its z and Q_z parts. By the triangle inequality on √M a,

    √A ≤ √(α(1−J)) + √((1−α)J).

For A>α this gives J≥(√((1−α)A)−√(α(1−A)))² by writing A,α,J as squared cosines or sines. Equality is attained in span(z,a) by aligning the two components of a and taking the corresponding superposition. This uses standard overlap geometry related to [Landau–Pollak uncertainty relations](https://doi.org/10.1103/PhysRevA.90.052114). There is no priority claim for the general inequality.

## The raw encoding supplies its own strict comparison

Use the archived orthonormal coordinates z,x,u, a=(z+x)/√2, b=(z+x+u)/√3. Here V=span(x,u), α=1/2. For any normalized logical density σ let p be the diagonal of UσU†, where U is the inherited normalized three-row encoding. Its range is perpendicular to n=(√3,√2,√6)/√11. Tracing the orthogonal labels out of the raw isometry gives

    M = p₁[a]+p₂[b]+p₃[z],
    J = p₁/2 + 2p₂/3,
    A−α = p₁/2 + p₂/6.

The only way for the comparison to tie is p₃=1. This is impossible because the third coordinate vector is outside the encoding plane. Thus the sign is derived for every logical input, without fixing σ or imposing a lower bound. It is the association between the existing labels and their carrier states that matters.

There is also a qualitative argument for general raw tags. If a,b are each distinct from z, both have nonzero projections into V. Any positive p₁+p₂ then forces J>0 since the marginal is a positive mixture. This does not require specific overlap magnitudes. The two-positive-loss conclusion still uses the two nonzero return overlaps.

## Sharp ranges before projection

For any fixed old effect O with tag expectations dᵢ, its pullback is U† diag(d) U. For n above, compression to n⊥ has characteristic polynomial Σᵢ |nᵢ|² ∏_{j≠i}(λ−dⱼ), by the cofactor in the n direction. Its two roots are attained on logical eigenstates and bound every mixture. In particular the polynomial for J is λ²−10λ/11+2/11.

| Quantity | Tag expectations on a,b,z | Sharp range over all σ |
|---|---|---|
| Active weight J | 1/2, 2/3, 0 | (5±√3)/11 |
| Overlap A | 1, 2/3, 1/2 | 3/4±√33/44 |
| First raw loss | 1/4, 1/6, 0 | (7±√5)/44 |
| Second raw loss | 0, 1/9, 0 | [0,1/11] |
| Third raw loss | 1/8, 25/108, 0 | (37±√269)/264 |

The signs denote lower and upper endpoints separately. Different effects can require different extremizers. Thus even the identities of two positive weights are fixed. The second can be zero, for example at encoded amplitudes proportional to (√6,0,−√3). The original logical I/2 gives J=5/11. These are unselected carrier weights, not the probabilities of the three labels or the earlier conditioned J values.

## Counterexamples and limits

For the settled isometry U is unchanged and every pointer label has the same probability for every σ. The old marginal is [z], so J and all three raw losses vanish. Both isometries preserve all logical inner products and the nonzero spectrum of each encoded density. Their carrier correlations differ. Matching label probabilities does not mean matching every pointer coherence.

Even nontrivial correlations can hide if extra capacity is allowed. Embed the complete raw carrier isometrically into an orthogonal copy while leaving z,a,b and the three loss definitions in the original summand. This preserves all internal tag overlaps, the full pointer marginal and joint nonzero spectra. Every new carrier vector is orthogonal to V. This changes the relation to the fixed effects and is a counterexample to deriving occupancy from internal correlations alone. It is separate from the settled control, which uses no added space.

The archive therefore contains a configuration forcing occupancy for all logical inputs, alongside one that evades it. Choosing the raw association is still a premise. No selection law, compulsory operation, physical occurrence or experimental validation follows.