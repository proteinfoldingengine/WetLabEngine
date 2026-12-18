# R27 follow-up — An exact spectral boundary for a consequential receiver record

**18 December 2026 · Q02-P1-SPECTRAL-1 · Conditional mathematical result; independent scientific assessment pending.** This paper supplement is authorized for publication in the research manuscript. It does not amend the adopted R27 thesis or certify the missing physical interaction.

## Question

Can preservation of a globally distinguishable informational relationship require a distinguishable consequence at a specified receiver without selecting the microscopic transformation? The [accepted P1 reset benchmark](https://github.com/proteinfoldingengine/WetLabEngine/blob/2a5724766ba7315241ad4d0176206ec315f64426/ResearchHistory/UQCF-GEM/research/physical-bridge/p1_receiver_location_resolution/RESULT.md) already shows that the same complete source channel can deliver a retained flag to a receiver R, to an unread complement E, or to joint correlations. Its [independent acceptance record](https://github.com/proteinfoldingengine/WetLabEngine/blob/2a5724766ba7315241ad4d0176206ec315f64426/ResearchHistory/UQCF-GEM/research/physical-bridge/p1_receiver_location_resolution/ACCEPTANCE.md) applies to that prior result, not this supplement.

## The threshold

Let e₀ and e₁ be normalized orthogonal pure records on a finite joint carrier E⊗R. Suppose the unread subsystem E has exactly the same complete marginal density σ for both records. Denote its largest eigenvalue by λ, and let τᵢ = Tr_E |eᵢ⟩⟨eᵢ|. Assume a nonempty compatible flag class and receiver dimension at least the rank of σ.

**Theorem.** Within this class, the distinction is necessarily present in R (τ₀ ≠ τ₁ for every compatible orthogonal pair) if and only if λ > 1/2. If λ ≤ 1/2, a pair can be globally perfectly distinguishable while both local marginals are identical. That does not assert that every pair below the threshold is locally blind.

Choose a common eigenbasis of σ, with nonzero eigenvalues λⱼ and Schmidt vectors rⱼ⁽ⁱ⁾ in R. Orthogonality yields Σⱼ λⱼ⟨rⱼ⁽⁰⁾,rⱼ⁽¹⁾⟩ = 0. If λ > 1/2, the leading eigenvalue is simple and the modulus of its receiver-vector overlap is at most (1−λ)/λ < 1. Equal receiver densities would have the same leading eigenray, contradicting this inequality. Conversely, if λ ≤ 1/2, choose phases θⱼ with Σⱼ λⱼ exp(iθⱼ)=0 (a closed polygon exists exactly when its longest side is not more than half its perimeter). The second orthogonal purification differs by those Schmidt phases alone; both marginals remain equal. The difference resides in their correlations.

For a qubit receiver, the equal unread marginal has rank at most two and the exact contrast is

    D(τ₀, τ₁) = 2λ − 1,      D(ρ,σ) = ||ρ−σ||₁/2.

For rank two, orthogonality gives λ U₀₀+(1−λ)U₁₁=0 for the unitary relating the two R Schmidt bases, and |U₀₀|=|U₁₁|. If λ>1/2, both diagonal entries vanish; the two R eigenrays are exchanged. If λ=1/2 both R marginals equal I/2. Rank one gives orthogonal R records. The exact relation therefore does not choose a particular coupling or receiver eigenbasis.

For the accepted P1 preparations z+=(1,1,2,1)/5 and z−=(1,1,1,2)/5, the initially identical designated qubit receiver has trace distance (2λ−1)/5 after the stipulated event when this extra common-E premise holds.

| Common unread state | λ | P1 pair receiver contrast (trace distance) |
| --- | ---: | ---: |
| Pure | 1 | 1/5 |
| Mixed, eigenvalues 3/4 and 1/4 | 3/4 | 1/10 |
| Maximally mixed, two dimensions | 1/2 | 0 |

The Bell-state control gives two orthogonal pure flags with both local marginals I/2: no local contrast is forced despite perfect joint distinguishability and unchanged E. In higher rank, a nonuniform spectrum alone does not suffice; for example eigenvalues (.4,.3,.2,.1) with phases (+,−,−,+) also permit identical receiver marginals.

## Significance and exact scope

This narrows the missing physical premise. Within the stated model and with the receiver's complete local algebra supplied, an invariant of the unread environment can determine whether a specified receiver must carry a distinction, without prescribing a microscopic isometry, clock, basis, or particular measurement. Trace-distance contrast establishes availability in principle for the supplied algebra; it is not evidence that an actual downstream interaction reads it.

Neither the equality of E marginals nor the dominant spectrum follows from global information preservation or from P1's source contraction alone. The pure orthogonal dilation flags, factorization and source event correspondence are model inputs. The older W_E counterexample still satisfies the exact source channel but fails the new equality condition; the Bell control satisfies equality and defeats necessity at the boundary. No empirical test or independent whole-argument review of this extension has yet occurred. This is supporting mathematics, not a derivation of new physics or a universal law of activation, geometry, entropy, or time.

The next objective is to derive the common-E condition and its spectral dominance from an independently identified native relationship or operation, then demonstrate a retained record used by an existing physical consumer. Do not merely assume those conditions or replace the consumer with a chosen effect.

**Full frozen proof, scope, general-dimensional positive lower bound and controls:** [Q02-P1-SPECTRAL-1](https://github.com/proteinfoldingengine/WetLabEngine/blob/47f3ab089a680f59dfc1489595e9935c60f0abe5/ResearchHistory/UQCF-GEM/research/physical-bridge/p1_complement_spectral_threshold/RESULT.md) (immutable commit 47f3ab089a680f59dfc1489595e9935c60f0abe5, exact readback verified). No mathematical novelty claim is made.
