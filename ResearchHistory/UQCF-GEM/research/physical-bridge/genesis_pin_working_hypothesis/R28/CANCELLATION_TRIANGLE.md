# Three distinct rays cannot cancel at two vertices

F16 / Q02-R28-CANCELLATION-TRIANGLE · [Scope](https://github.com/proteinfoldingengine/WetLabEngine/blob/2a1cde600948c5fdff698edd7d7d4ce5677d8592/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/CANCELLATION_TRIANGLE_SCOPE.md) · [Baseline §5.6.18](https://github.com/proteinfoldingengine/WetLabEngine/blob/c6256944afe7d29efb5f50cfe19e4735788ee96d/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md) · [Exact controls](cancellation_triangle.py) · [Replay](CANCELLATION_TRIANGLE_REPLAY.txt)

## Which response is being tested?

In a complex Hilbert space let b,a,z be distinct unit rays. Write [a]=|a⟩⟨a| and Q_a=I−[a]. For the inherited branch K_b=[b]Q_a Q_z on the selected input [b], put

    f_b=⟨b|Q_a Q_z|b⟩,    p_b=‖K_b b‖²=|f_b|².

A selected block m[b] multiplies this probability weight by m. The other vertices mean reassigning which ray plays the selected role, including changing the input and response projector. These are algebraic alternatives. We assume neither physical access to all three nor execution of any of them. Swapping the other two projectors conjugates f_b and preserves p_b.

This is a narrower domain than the universal over all B guarantee in §5.6.18. The example below is a check against overextending it. We require no linear independence, dimension cutoff, orthogonality, chosen overlaps or phases. The pure rays, complement projectors, and selected-ray form of the branch remain supplied. For a subnormalized selected block, strict positivity also needs m>0.

## Pairwise and collective calculation

Put X=|⟨b|a⟩|², Y=|⟨b|z⟩|², Z=|⟨a|z⟩|². Write d_ba=1−X, etc., for **squared** pure-state trace distances. Let G be the three-ray Gram matrix, Δ=det G≥0 and τ=⟨b|a⟩⟨a|z⟩⟨z|b⟩. This third-order Bargmann invariant is standard, see [Oszmaniec, Brod and Galvão](https://doi.org/10.1088/1367-2630/ad1a27). We use standard identities without a priority claim.

    f_b = 1−X−Y+τ,      Δ = 1−X−Y−Z+2 Re τ,      |τ|²=XYZ.
    2 Re f_b = Δ + d_ba + d_bz − d_az.
    p_b = (1−X−Y)Δ + Z(1−X)(1−Y).

The last formula follows by expanding the modulus squared. It gives a test using only pair overlaps and one real collective quantity. The determinant contains collective phase information. No phase value is prescribed.

## What must survive?

Adding the real-part identities at b and a gives

    Re f_b + Re f_a = Δ + d_ba > 0.

Thus **at most one selected vertex can cancel**. At least two responses have positive weight. Even for dependent triples the shared squared distance alone is positive. For each pair, max(p_b,p_a)≥(Δ+d_ba)²/4. There is no universal positive numerical floor as the three distinct rays approach one another. The statement about two surviving vertices is sharp. If two rays coincide, both of their vertices can vanish.

For a specified b, cancellation requires d_az=Δ+d_ba+d_bz and Im τ=0. In particular, if the opposite side is no longer than at least one adjacent side, then p_b>0. This uses one ordinal comparison and distinctness. The archived b=(z+x+u)/√3, a=(z+x)/√2 satisfies d_az=1/2<d_bz=2/3. It therefore avoids selected cancellation without invoking the earlier orthogonality test. Its selected weight is 1/9, giving 1/110 after multiplication by the original label mass 9/110. The §5.6.18 response 1/6 per P0 success uses a different normalization.

A second collective implication holds when Δ=0. Then p_b=Z d_ba d_bz. If the rays are distinct, dependent and no pair is orthogonal, all three responses are positive. This is a conditional corollary. No dependence is imposed for the two-survivor result.

## Sharp controls

Use orthonormal coordinates z,x,u to exhibit examples. Fix a=(z+x)/√2 and compare

    b₀=(3z+x+u)/√11,
    b₁=(3z+((11+i√95)/12)x+u/√2)/√11.

Both give (X,Y,Z)=(8/11,9/11,1/2). All rays in each triple are independent, distinct and pairwise nonorthogonal. Their ordering on the selected input is the same, with ⟨b|([b]−[a])|b⟩=3/11.

| Input | Δ | p_b | p_a | p_z |
|---|---:|---:|---:|---:|
| b₀ | 1/22 | 0 | 49/484 | 25/484 |
| b₁ | 1/44 | 3/242 | 103/968 | 57/968 |

Thus even full pairwise distinguishability fails to determine cancellation of a designated vertex in general. The measured quantity in this table is a calculated branch weight. These examples are not claims of different outputs from one fixed preparation.

Finally, with b=(2z+x+2u)/3 the selected weight is 49/324. The verifier also constructs another block B=[v] for the same triple with Tr(([b]−[a])B)>0 but zero K_b response. This preserves the distinction between selected-ray and universal claims.

## Limit

Consistency rules out cancellation at multiple vertices under this inherited construction. It does not assign a vertex, assert that the alternatives are jointly available, or force an event. The next question is whether any existing source relationship selects a surviving vertex without adding a comparison or a new operation.
