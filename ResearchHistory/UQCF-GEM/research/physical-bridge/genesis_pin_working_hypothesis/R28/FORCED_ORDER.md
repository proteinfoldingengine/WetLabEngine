# When do the existing records force the order?

F16 / Q02-R28-FORCED-ORDER · [Scope]( https://github.com/proteinfoldingengine/WetLabEngine/blob/e65815b977cd8acc08757a61ac83b0b8e477e30f/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/FORCED_ORDER_SCOPE.md ) · [Baseline §5.6.16](https://github.com/proteinfoldingengine/WetLabEngine/blob/2040dc271766270fafe54240631e8aeaadc1e59d/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/REVISION_28.md) · [Exact verifier](forced_order.py) · [Replay](FORCED_ORDER_REPLAY.txt)

Three separate issues are whether the recorded focus data force a sign, whether the source selects a sign without fixing strengths, and whether that sign excludes silence for arbitrary geometry. Silence means zero probability under the specified branch. No calculation demands that a test occur.

## 1. Exact archived data force an unrecorded comparison

Use [214](https://github.com/proteinfoldingengine/WetLabEngine/blob/b3c3204a092ca3ed18194a81994fd1415fe78e1b/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/ORDER_AND_CONTRACTION.md) notation. Write [r] for the projector of a unit ray r. In basis z,x,u let Z=[z], d=(x+u)/√2, a=(z+x)/√2, b=(z+x+u)/√3. P0=I−Z, P1=I−[a], P2=I−[b], A=P1−P2. For the paired density ρ let M be its old marginal and B=⟨z|ρ|z⟩ its subnormalized pointer-z block. Thus 0≤B≤M. Define δ=Tr(AB), p_G=Tr(K†K B) with K=[b]P1 P0.

[upstream.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/single_occurrence_reference/upstream.py#L67-L125) computes the old readings and half trace norm shift. [joint.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/single_occurrence_reference/joint.py#L65-L81) computes the label and joint readings. The exact verifier reconstructs the **original raw** case as in [214](https://github.com/proteinfoldingengine/WetLabEngine/blob/b3c3204a092ca3ed18194a81994fd1415fe78e1b/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/order_contraction.py). We assume these diagnostics describe the same focus preparation. The exact numbers are model values, not precision estimates from hardware.

Take the known prior M₀=(9/14)[b]+(5/14)Z. Grant only the following focus data with that prior and fixed effects.

| Quantity | Exact value |
|---|---:|
| Tr(P0 M), Tr(P2 M) | 6/11, 4/33 |
| D(M,M₀) | 9√6/154 |
| Tr B, J=Tr(P0 B) | 9/110, 3/55 |

Let H=P0−P2=[b]−Z, g=√(2/3) and T=Z+[d]. Then H²=g²T and the nonzero eigenvalues are ±g. For Δ=M−M₀,

    Tr(HΔ) = (6/11−4/33)−(3/7−5/21) = 18/77 = 2g D(M,M₀).

The positive and negative parts of Δ each have trace D. Each contributes at most gD to this expression, hence both saturate. Positivity puts them on the respective one-dimensional extreme eigenspaces of H. Consequently Δ=(D/g)H=(27/154)H. This elementary equality argument uses standard [trace norm facts](https://johnwatrous.com/wp-content/uploads/TQI.pdf). It fixes M=(9/11)[b]+(2/11)Z and forces B into T by positivity. No E support assumption, global spectrum, closure reading or prior joint state is needed. The archived prior marginal is an input.

In the z,d basis B has diagonal J/2,J and off-diagonal c with |c|≤J/√2. The compressions of 12A and K†K are respectively

    [[−2,√2],[√2,5]],     diag(0,1/6).

Thus 12δ=4J+2√2 Re c and

    1/110 = J/6 ≤ δ ≤ J/2 = 3/110,      p_G=J/6=1/110.

Both endpoints occur for this listed data set. Let B± be J times the outer product of z/√2 ± d with itself. The matrices M−B± are positive on T (verified by principal minors). Use ρ±=Z⊗B± + [x]⊗(M−B±). Further records may restrict the interval. These witnesses also match the joint closure mass. The actual focus attains the upper end. The [three-number counterexample](https://github.com/proteinfoldingengine/WetLabEngine/blob/c66c4a60baaad2385ac63c706253eac721efc4ef/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/ORDER_CONTRACTION_REVIEW.md) is verified again and fails the old P0 test. The result complements the general nonidentification in §5.6.13, which concerned an entire family. This special dataset saturates a bound. Calibration identification still has the §5.6.12 domain restriction.

On T even a qualitative condition suffices. If B is nonzero with J≥Tr B−J, then 12δ≥(3−2√2)J>0 by the same determinant inequality. This alternative grants a different comparison. On T any J>0 already gives p_G>0 directly.

## 2. What supplies the order without numerical strengths?

The [raw encoding](https://github.com/proteinfoldingengine/WetLabEngine/blob/728d6aabd37a9768fd86a9e9d2c706f96b7740ac/ResearchHistory/UQCF-GEM/research/physical-bridge/single_occurrence_reference/upstream.py#L38-L53) after the initial pointer projection is supported on the span of x⊗b and u⊗z. A pointer filter whose z row annihilates u leaves only b in the selected block whenever that block is nonzero. This covers the archived focus filter. For any distinct unit rays a,b the resulting B=m[b], m>0, gives

    δ=m(1−|⟨a|b⟩|²)>0.

The sign follows without prescribing an overlap or either expectation. The identification of the surviving ray with the second excluded ray b supplies asymmetry. The raw pair alone does not choose a filter. The archived quiet selection along (z+u)/√2 instead leaves a nonzero multiple of Z, giving negative δ and zero response. Neither choice is compelled. Interchanging a and b also reverses A for a fixed block.

## 3. Exact boundary for changing geometry

Let a,b,z be any three linearly independent unit rays, with the same projector definitions. Put v=P1 b, h=P0 v. Then K=|b⟩⟨h|. For **all** positive B the implication δ>0 ⇒ Tr(K†K B)>0 holds if and only if ⟨z|v⟩=0.

If v is orthogonal to z, h=v. Within span(a,b), the normalized v and a form an orthonormal basis. Consequently

    |v⟩⟨v| / ‖v‖² − A = projector onto span(a,b) intersected with b⊥.

This gives the implication, with sharp coefficient ‖v‖² attained on [b]. Otherwise h has a nonzero component outside span(a,b), since z is independent. Take that component y and set r=b−y⟨h|b⟩/⟨h|y⟩. Then ⟨h|r⟩=0 yet ⟨r|A|r⟩=1−|⟨a|b⟩|²>0. Normalize r for a counterexample. This necessity is for universal implication over B, not for one chosen B.

Even B=[b] can be silent with positive order. Keep archived z,a and replace b by (3z+x+u)/√11. All three rays remain independent and pairwise nonorthogonal. Then δ=3/11, K is nonzero and Kb=0. This shows how the archived geometry enters the response conclusion. No physical activation, persistence law, empirical verification or priority claim follows.
