# Five reached histories force the full next-gate threshold

The original partial-record analysis (row 2709) gave 2/3 as the threshold for *all* pointer states. Five positive-weight histories already require this value. Even their largest conditional return rate, 24/41, understates what one common device needs.

## Contract

Fix one binary effect on pointer, carrier and an additional flag. Its required output is the conditional probability of passing the next P₀ gate. Assume a fixed flag state σ_A on returns 0 and 3 and a fixed σ_R on skips 4 and 1, in product with the pair on each history. No separate history or preparation identifier is available. Write Π for the projector onto ker σ_R and d = Tr(Πσ_A). This is the maximum probability of recognizing return with zero false recognitions on skips.

## Actual inputs

In pointer order (x,u), write a density as the triple (ρₓₓ, ρₓᵤ/√3, ρᵤᵤ). These densities are real. Letters name pointer states.

| Preparation and label | Weight | Pointer | Carrier | Target |
|---|---:|---|---|---:|
| quiet_x · 0 | 1 | A = (36,−4,5)/41 | z | 24/41 |
| quiet_in_plane · 0 | 80/87 | B = (106,−7,54)/160 | z | 53/120 |
| quiet_in_plane · 3 | 7/348 | C = (5,2,9)/14 | z | 5/21 |
| quiet_in_plane · 4 | 7/348 | C | x | 1 |
| quiet_in_plane · 1 | 7/174 | C | (z+x)/√2 | 1/2 |

For direct reconstruction, the raw pair in the ordered basis (x⊗n₂,u⊗z) has density [[9,−2√3],[−2√3,5]]/14. Drop the common weak amplitude 1/√2 before normalization. After the pointer factor I+qq† and the archived coupling, the carrier z block for q=x has amplitude diag(2,1). For q=(x+u)/√2 the z and x blocks have amplitudes [[3,1/√3],[1/√3,3]]/2 and [[0,−1],[1,0]]/√6. Applying these three maps to the raw pair and normalizing gives A,B,C respectively. On the x block, the three label weights split in proportions 1/4, 1/4, 1/2. On returns the calibrated pass operator on the pointer in order (z,x,u) is H = diag(1/2,2/3,0).

## Proof

C has determinant 33/196, so it occupies the entire pointer plane L = span(x,u). Unit passage on label 4 forces the effect to act as identity on L⊗x⊗supp σ_R. Hence the x,z cross terms vanish there. Half passage on label 1 then forces the effect to annihilate L⊗z⊗supp σ_R. Let M denote the pointer response obtained by inserting carrier z and flag σ_A into the effect. On L its compression satisfies 0 ≤ M ≤ dI.

The three return states obey the exact linear identity

    7011 A − 7360 B + 2534 C = 2185 |x⟩⟨x|.

The same signed combination of their target rates gives 2185 × 2/3. Consequently Mₓₓ = 2/3 and d ≥ 2/3. This is linear inference from observed states. It does not require preparing a signed mixture. Conversely the effect

    I⊗P₀⊗I + (H/d)⊗|z⟩⟨z|⊗Π

works whenever d ≥ 2/3. The carrier supports are orthogonal.

At d = 3/5 the flag exceeds every listed return rate. Even so, keeping both skips exact requires an absolute error of at least 19/2205 on some return. This lower bound follows by the triangle inequality, dividing (2/3 − 3/5) × 2185 by 7011 + 7360 + 2534.

## What is fixed

The three pointer triples have determinant −437/18368. They determine the real symmetric part of the response on L. In particular Mᵤᵤ = 0, so positivity eliminates the remaining imaginary off-diagonal there too. Adding the quiet_perp triple (3,4,1), with common pointer z, gives Mzz = 1/2 and extends the skip bound M ≤ dI to the whole pointer. At d = 2/3, positivity of M and dI−M eliminates all remaining off-diagonals. Thus M = H at threshold for these eight histories.

This determines one probability response under the specified resources. It leaves the physical instrument, flag delivery and initiation open. The [exact check](check_threshold45.py) runs without dependencies. With the pinned physical-bridge directory as argument it also compares all eight conditional states and both pure and mixed return flags against the archived code. See the [results](threshold45.json).
