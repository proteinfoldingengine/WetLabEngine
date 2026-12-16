# How much transfer must change which holder has a leaf?

**Conditional result for the archived two-leaf correction.** Every symmetric unitary completion carries some amplitude between charts that cannot be obtained from each other by withdrawals alone. The least total squared weight of these transitions is **1/2**. At this minimum a particular reverse chart block is unavoidable. Suppressing the entire block requires weight **at least 2**, and this is achievable. Even at the minimum, exact return of the original tagged occurrence can fail.

## Fixed inputs and diagnostic

Use the [archived isometry and swaps](https://github.com/proteinfoldingengine/WetLabEngine/blob/602512a545ab366e9b233c836dd3d98e1165cbc0/ResearchHistory/UQCF-GEM/research/physical-bridge/native_admissibility_dependency/reversible.py#L15-L52) at u = 0, v = 1, as in the [pinned replay](https://github.com/proteinfoldingengine/WetLabEngine/blob/da0956a03a5e76658d44105d7cbea3794289f39a/ResearchHistory/UQCF-GEM/research/physical-bridge/kl_correction_reference_reuse/response.py#L31-L41). There are exactly 27 dimensions. Each of two leaves belongs to holder A (1), B (2), or both (3). A chart such as 31 records the two holder sets in leaf order. Write AA = 11 and BB = 22. Tags are 0, x, y. The holder exchange H interchanges 1 and 2, fixing every tag. The leaf exchange F reverses the digits and interchanges x and y.

Allow any complex unitary U commuting with H and F and agreeing on all nine blank inputs. Four terminal blanks stay fixed. The other columns are

    |31,0⟩ → |AA,x⟩       |13,0⟩ → |AA,y⟩
    |32,0⟩ → |BB,x⟩       |23,0⟩ → |BB,y⟩
    |33,0⟩ → y₀ = (|12,x⟩ + |12,y⟩ + |21,x⟩ + |21,y⟩)/2.

The chart order is componentwise inclusion of holder sets. Two charts are comparable when either is below the other. For example 31 can lose a holding to reach AA. Going between 12 and 21 requires both losing and gaining holdings. This endpoint comparison allows any number of pure withdrawals in either direction. It puts no conditions on intermediate states or physical implementation.

For chart projector Pₛ including all three tags define

    W(s → t) = ‖Pₜ U Pₛ‖²_F,       C = Σ_{s,t incomparable} W(s → t).

The Frobenius norm squared sums squared amplitudes over all input and output tags. C sums ordered pairs, so the total over all chart pairs would be 27. A uniform basis preparation gives incomparable-transition probability C/27. The calculation requires no such preparation. C measures neither energy nor the number of atomic edits. Choosing a completion that minimizes C is an **extra principle**. The chart rules have supplied no such selection law.

## Why C ≥ 1/2

Put tₛ = (|s,x⟩ + |s,y⟩)/√2 for s = 12,21. Then y₀ = (t₁₂ + t₂₁)/√2, and r = (t₁₂ − t₂₁)/√2 changes sign under H. All three 33 inputs are fixed by H, so their images have zero overlap with r.

For any basis input c outside chart 33, unitarity makes Uc orthogonal to y₀. Consequently

    ⟨t₁₂|Uc⟩ = −⟨t₂₁|Uc⟩ = ⟨r|Uc⟩/√2.

Only 33 is comparable with both 12 and 21. At least one of these two equal squared projections contributes to C. Summing the column bounds gives C ≥ ‖U†r‖²/2 = 1/2. This bound uses just the indicated 33 column, holder symmetry with holder-trivial tags and unitarity.

The [archived reflection](https://github.com/proteinfoldingengine/WetLabEngine/blob/602512a545ab366e9b233c836dd3d98e1165cbc0/ResearchHistory/UQCF-GEM/research/physical-bridge/native_admissibility_dependency/reversible.py#L65-L73) attains it. Its only incomparable blocks are −|t₂₁⟩⟨t₁₂|/2 and its adjoint, each with squared weight 1/4.

## What equality forces for AA

At C = 1/2 every column bound above must be tight. An AA input is incomparable with both split charts 12 and 21. Any nonzero r component would count twice its assigned lower bound. Hence no AA input has such a component, and none of its output may go to any incomparable chart. The same holds for BB.

The three AA output directions are already filled by the specified blank columns. A nonblank AA input therefore goes only to 31, 13 or 33. Its holder-swapped partner goes only to 32, 23 or 33. Their output inner product equals the squared norm of the common 33 component, since H fixes that entire sector pointwise. Orthogonality forces this component to vanish. Leaf exchange now divides the two units of nonblank AA weight equally between 31 and 13. Thus

    W(AA → 31) = W(AA → 13) = 1.

Each matches the corresponding forward weight because the AA output rows are filled. This is a block statement. Postcompose the reflection with the permutation swapping only 31 ↔ 13 and 32 ↔ 23 on blank tags. This commutes with both symmetries, fixes the prescribed outputs and leaves C = 1/2. It realizes the cycle

    |31,0⟩ → |AA,x⟩ → |13,0⟩ → |AA,y⟩ → |31,0⟩.

The resulting matrix has zero amplitude from |AA,x⟩ to the entire 31 sector. The archived reflection returned this same input to |31,0⟩ with certainty.

## Suppressing the reverse chart block costs at least 2

Suppose W(AA → 31) = 0. Leaf exchange also excludes 13, and the filled AA and BB rows exclude both of those outputs for nonblank inputs. For each e = x,y decompose z = U|AA,e⟩ into orthogonal projections a, b, d on {32,23}, {12,21}, and {33} respectively. The holder-swapped output Hz is orthogonal to z. Since Ha lies in {31,13} and Hd = d,

    0 = ⟨z|Hz⟩ = ⟨b|Hb⟩ + ‖d‖²,       ‖d‖² ≤ ‖b‖².

Thus ‖d‖² ≤ 1/2. The other weight, at least 1/2 per input, all goes to incomparable charts. The two AA tags and their two BB partners imply C ≥ 2.

**Attainment.** Keep all blank columns as given and fix every nonblank input with one duplicated leaf. For each nonblank split input, replace the digit corresponding to its tag by 3 and set the tag to 0. For instance |12,x⟩ goes to |32,0⟩. Put σₓ = +1, σᵧ = −1 and τ_AA = +1, τ_BB = −1. Set

    U|s,e⟩ = |33,e⟩/√2 + τₛ σₑ (|12,e⟩ − |21,e⟩)/2       for s = AA,BB and e = x,y.

Finally send (|33,x⟩ ± |33,y⟩)/√2 respectively to |33,0⟩ and (|12,x⟩ − |12,y⟩ + |21,x⟩ − |21,y⟩)/2. These columns form an orthonormal basis. In particular the AA and BB pairs span the two nonblank 33 directions and the two holder-odd split directions. The remaining two nonblank split directions are filled by the 33 blank and the antisymmetric 33 tag. The signs ensure commutation with F and H. The only incomparable blocks are from AA or BB to 12 or 21, each of weight 1/2.

## Reproduction and limits

[Exact check](incomparable.py) · [Output](incomparable.txt). Run `python3 incomparable.py | diff - incomparable.txt` with NumPy and assertions enabled. The three witnesses use integer coefficient matrices for (A + √2 B)/4. The bounds for arbitrary complex completions follow from the proofs above.

These examples vary the completion beyond the blank inputs while keeping one fixed operator within each example. No repeated invocation is assumed by the bounds. They do not establish that a particular nonblank input is occupied, that any transition is executed, or that the chart rules generate this quantum model.
