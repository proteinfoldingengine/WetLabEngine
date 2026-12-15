# Can the withdrawal restriction hold on the whole reversible space?

The [two-leaf model](https://github.com/proteinfoldingengine/WetLabEngine/blob/da0956a03a5e76658d44105d7cbea3794289f39a/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_correction_reference_reuse/stock/reversible.py#L18-L73) uses symbols 1, 2, 3 to denote A, B, or both holders of a leaf. It constrains only the nine inputs with blank auxiliary tag. Now impose a stronger condition on every input, including all nonblank auxiliary vectors. A transition from chart s to chart t can only remove holders or stay at the same chart. Every leaf must remain held. Several elementary withdrawals may be combined. Assume U is a unitary, including UU† = I.

## Static obstruction

The space B of terminal charts with arbitrary tags satisfies UB ⊆ B. If an orthogonal space A of damaged inputs is mapped into B, the new output subspace S = UA is perpendicular to UB. In finite dimension UB = B. This rules out such a transfer. More generally apply the same argument to every subspace with at most k holdings. No chart can lose a holder under a finite unitary with this support.

In infinite dimension, P_B − U P_B U† is the positive projector onto B perpendicular to UB. It dominates P_S. For any stationary density operator ρ this projector has expectation zero by trace cyclicity. Thus S and A have zero stationary weight. A fresh inward transfer cannot have positive occupancy in such an ensemble. This statement does not assume any repeated application. It is compatible with the [stationary examples](README.md) because their reflection permits outward transitions.

## The role of holder symmetry

Let H exchange holders A and B. Suppose U commutes with H ⊗ R, with R a unitary involution on the tags. Put W = U₃₃,₃₃ and K_t = U_{t,33}. Here each block acts on auxiliary vectors. For any t other than 33 the two output rows t and Ht are distinct. Their only possible common predecessor is 33, since each leaf must originally contain the union of both holder choices. The row orthogonality and covariance equations yield

    0 = K_t K_{Ht}† = K_t R K_t† R,
    K_t P₊ K_t† = K_t P₋ K_t†,       P± = (I ± R)/2.

Under the archived holder action R = I, no transition from 33 to any other chart is possible, even with infinitely many tag dimensions. The conclusion requires the stronger support assumption.

In fact 33 has only itself as predecessor. Thus WW† = I, W commutes with R, and

    Σ_{t ≠ 33} K_t† K_t = I − W†W.

On either finite-dimensional sign sector W would be unitary. Every K_t must then vanish on that sector and the equal sign contributions force it to vanish on the other. A strict departure from 33 requires infinitely many modes of **both** signs. This is a constraint on how an auxiliary record must transform under a holder exchange. It is not a physical derivation of that auxiliary system.

## Matching construction with a larger symmetry action

Introduce countably many orthonormal vectors pₙ, qₙ, rₙ for integers n ≥ 0. Their signs under (holder exchange, leaf exchange) are respectively (++), (+−), (−−). Identify the original blank with p₀ and the tags x,y with (p₁ ± q₀)/√2. These three vectors have precisely the archived symmetry actions.

| Chart | Action of the unitary on its auxiliary vectors |
|---|---|
| 33 | Send p₀ and r₀ to (12 ± 21) ⊗ p₁ / √2 respectively. Shift remaining p and r indices down by one. |
| 31, 13, 32, 23 | Send p₀ to the same-holder terminal determined by the singleton, with x or y marking the duplicated leaf. Shift positive p indices down by one. |
| 11, 22 | Shift p indices from 1 onward and all q indices up by one. |
| 12, 21 | Shift p indices from 1 onward up by one. |

Unlisted directions are fixed. The six outgoing vectors from nonterminal inputs form an orthonormal basis of exactly the six terminal directions omitted by the upward shifts. All remaining basis assignments are bijections between the indicated orthogonal complements. This proves unitarity. The symmetric and antisymmetric split outputs transform as p₀ and r₀, and exchanging the leaf positions interchanges x and y. Thus both swaps commute with U. The chart transitions preserve or reduce each holder set.

This realizes every archived blank-input amplitude at u = 0, v = 1. The added modes transform nontrivially outside the original space. They are supplied mathematical resources. The mode index is a basis label in a static construction. No clock or reset was used to obtain the obstruction.

[Sparse verification](infinite.py) · [Output](infinite.txt). The script checks both inverse identities, both swaps and support on 945 basis probes through indices as large as 10¹². The analytical shift argument establishes the infinite result.
