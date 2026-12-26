# One input and three existing losses

F16 / Q02-R28-FIXED-LOSS-TRIPLE · [Scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/5231b031f0790c11aad0794afe4cb4c40291d026/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/FIXED_LOSS_SCOPE.md) · [Verifier](fixed_loss.py) · [Replay](FIXED_LOSS_REPLAY.txt)

## What is already present?

[upstream.py lines 38–53](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/single_occurrence_reference/upstream.py#L38-L53) builds three loss rows and normalizes their columns jointly. [receiver.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/native_closure_entry/receiver.py#L33-L77) uses those same three losses as legs 1,2,3 (zero based) of a five-outcome calculation. Its leg 0 rejects the initial z component. Leg 4 is the remaining closure. We leave those two outside the count. The new claim concerns the three actual loss rows, beyond the fact that a complete instrument has total weight one. No label is postselected in the calculation below.

These weights refer to alternative outcomes of one fixed calculation. Positivity of multiple weights does not mean multiple outcomes occur. The existing sequence of projectors is supplied. The algebra neither selects a physical process nor requires it to run.

## Exact joint zero set on one input

Write [r]=|r⟩⟨r| for unit rays z,a,b, and Q_r=I−[r]. Keep the order and input density ρ fixed. Write the three existing operators as |a⟩r, |b⟩s, |z⟩t with row amplitudes

    r=⟨a|Q_z,   s=⟨b|Q_a Q_z,   t=⟨z|Q_b Q_a Q_z.

The weights w₁,w₂,w₃ are the squared Hilbert–Schmidt norms of R=r√ρ, S=s√ρ, T=t√ρ. Since ⟨z|Q_z=0,

    T = −⟨z|a⟩ R − ⟨z|b⟩ S.

This relation follows before squaring. No coherent summation of distinct physical outcomes is assumed. R=S=0 precisely when Q_z√ρ is orthogonal in its range to both a and b. Equivalently, ρ gives zero weight to V=span(Q_z a,Q_z b). This proves the exact joint zero criterion in any dimension, including dependent rays. All three vanish exactly when Tr(Π_V ρ)=0. No overlap condition is needed for this equivalence.

If both return overlaps ⟨z|a⟩ and ⟨z|b⟩ are nonzero, any two zero rows force the third to vanish. Thus positive weight on V suffices for **at least two positive losses on the very same input**. The vectors need not be independent for this implication. For independent rays both return overlaps are necessary for such a guarantee over all inputs meeting V. If either coefficient vanishes, independence allows one to set only its corresponding R or S nonzero. For an input supported entirely outside V, including [z], all three losses can be zero. This is no universal activation law.

## Archived rays and a sharp bound

Take the archived a=(z+x)/√2, b=(z+x+u)/√3 with z,x,u orthonormal. On the active plane x,u the rows are

    (1/√2,0),   (0,1/√3),   (−1/2,−1/3).

Let J=Tr(Q_z ρ) on this three-dimensional carrier. Then J=2w₁+3w₂. If the target leg w₂ vanishes, w₁=J/2 and w₃=J/4 exactly. No transfer in time is implied. The rays u, x, (2x−3u)/√13 individually set w₁, w₂, w₃ to zero, respectively. In the earlier cancellation example b=(3z+x+u)/√11 with input [b], the second leg vanishes while the other two remain positive.

Let m be the second largest of the three raw weights. In each of the three cases the two smaller norms are at most √m. Solving the row relation for the largest norm and using the triangle inequality yields the following upper bounds on J.

| Largest weight | Upper bound |
|---|---|
| w₁ | (3+4(1+1/√3)²)m |
| w₂ | (2+9(1+1/√2)²)m |
| w₃ | 5m |

Consequently **m ≥ 2J/(31+18√2)**. The normalized vector proportional to √2 x−3(1+1/√2)u attains equality with w₁=w₃=m. Mixing with [z] supplies every J. This proof includes mixed inputs. The sharp constant is specific to the archived geometry. The qualitative two-weight claim needs no specified lower bound.

## The actual encoding before label selection

The normalized encoding is a separate calculation. Let W be the displayed three-by-two row matrix and U=W(W†W)^(−1/2) as in upstream.py. The range projector UU† equals I−[n], with n=(√3,√2,√6)/√11. For every normalized logical density σ the three label weights pᵢ are the diagonal of UσU†. Tagging each label with its old unit vector preserves these diagonals, including before the later pointer projection. This formula also applies to the settled encoding. No prepared label or successful label outcome is needed.

For Aᵢ the rows of U√σ, one has Σ nᵢ Aᵢ=0 and Σ‖Aᵢ‖²=1. If pᵢ is largest, then with m′ second largest,

    1 ≤ (2 + ((Σ_{j≠i} nⱼ)/nᵢ)²) m′.

The worst coefficient occurs at i=2 (weight p₂ in one-based numbering), giving **m′ ≥ 2/(13+6√2)**. The normalized amplitude vector proportional to (1,−(√3+√6)/√2,1) lies in the range of U and saturates it. The archived logical input I/2 yields (4/11,9/22,5/22) before selection. These label probabilities are not raw loss rates or the §5.6.19 reassigned responses. The normalization is part of the original model.

For comparison, the old marginal (9/14)[b]+(5/14)[z] after the archived initial pointer projection gives raw loss weights (3/28,1/14,25/168). This last example already uses that projection and plays no role in the preselection proof.

## Scientific scope

The archived rows form a full spark frame on their plane, meaning every two span it. See [Alexeev, Cahill and Mixon](https://arxiv.org/abs/1110.3548) for that standard property. The contribution here is its application to the exact inherited rows, the mixed-state zero criterion and explicit sharp constants. No novelty priority or experimental discovery is asserted. Unlike §5.6.19 the three operators are present together with one common input. If the question concerns the designated second leg alone, it may still be silent. If no existing response rule is granted, static relationships alone have no specified event to compel.