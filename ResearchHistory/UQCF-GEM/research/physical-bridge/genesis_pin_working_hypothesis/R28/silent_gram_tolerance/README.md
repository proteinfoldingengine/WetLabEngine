# How much global logical stock must change for exact-calibrated silence?

**F16/Q02-R28-SILENT-GRAM-TOLERANCE · proposed working R28 §5.6.80.2, companion to [276–278] · 24 December 2026 UTC.**  
Conditional exact separation and counterconstruction, two matching exact author replays; independent review pending. [Frozen scope](SCOPE.md). This is the complementary premise-removal question to [§5.6.80.1](https://github.com/proteinfoldingengine/WetLabEngine/blob/f43f967d0294d217e47008d24498a9dcfa773e90/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/silence_discrepancy/README.md), not a new physical law.

## Result and domain

In that same supplied six-slot model retain the entire signed logical target K=K★, 30 real-prior probability comparisons, both null harmonics and zero designated response; remove only exact weighted logical Gram equality. Write

    a=9/14, b=5/14, D=diag(a,b), η=1/√3, τ=√15/7,
    G=U†U+V†V,
    W=22(R†R+S†S)+21η(R†S+S†R),
    T=W+G+A₀†A₀+A₃†A₃, Γ=T−24D.

Rows are the complex three-by-two D-weighted coefficient rows in the earlier proof. In particular, trace conditions ‖A₀‖²=‖R‖²=a, ‖A₃‖²=‖S‖²=b, Re Tr R†S=0, Tr G=1, Re Tr U†V=0 and zero σₓ expectation against all seven Hermitian stock matrices remain exact; the target is K=(R+ηS)†U+V†(S+ηR)=τ|u⟩⟨x|; the null harmonics are unchanged. Silence means A₀,R,U all lie in a common specified plane L. No rank or invertibility assumption. Let γ=‖Γ‖op, the operator norm in weighted coordinates. Trace T=24 and Tr σₓ T=0 follow from the actual retained real tests, so Γ is traceless Hermitian, of form [[g, ih], [−ih,−g]] for real g,h. Thus γ=√(g²+h²) is also λmax(Γ), not a maximum entry.

Over the full silent, exact-K domain, the minimum γ_min exists and satisfies

    37/400 < γ_min < 99055/1000000 < 1/10.

If reporting relative to total weighted trace 24, the open interval is approximately 0.3854%–0.4128%; this is a norm of a logical Gram discrepancy, not a fraction of global information lost, a physical probability or prescribed tolerance. Keeping T≤24D+(37/400)I is already sufficient to exclude silence; it is a weaker mathematical condition than exact T=24D. Exact preservation remains the program's physical requirement. The nonpreserving constructed alternative is a rejecting control, not an admitted globally preserving evolution. More selective directional conditions and the exact minimum remain open.

## 1. Lower bound (all complex rows)

The same anchor reduction and dual PSD inequalities as [the earlier reviewed proof](https://github.com/proteinfoldingengine/WetLabEngine/blob/f43f967d0294d217e47008d24498a9dcfa773e90/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/silence_discrepancy/README.md) apply. For completeness, assume γ≤37/400. Since A₀≠0 lies in L and (3R/2+ηS)†A₀=0, the projected harmonic has rank at most one and a unit kernel p. Choose orthogonal h. Up to column phases the basis is Q=diag(1,e^{iφ})O with O=[[1,−t],[t,1]]/√(1+t²), t=tan θ≥0. In rotated coordinates F=ηS, P_L F_p=−3R_p/2. The zero cross trace implies Re⟨R_h,F_h⟩=3‖R_p‖²/2. Hence W_hh=22a+41‖R_p‖²+66‖F_h‖²≥22a. From W≤T≤24D+γI, the h diagonal is bounded above by 24(a cos²θ+b sin²θ)+γ. Therefore

    sin²θ ≤ (2a+γ)/(24(a−b)) < (51/100)²/(1+(51/100)²).

This is why the old t≤1/2 interval cannot simply be assumed in the relaxed problem. The new verifier explicitly extends the final interval to .51. The same phase handling covers every complex anchor, including singular projected harmonic.

For each fixed rational certificate (H,Λ,α,l,m,n) of the reviewed [lower.py](https://github.com/proteinfoldingengine/WetLabEngine/blob/f43f967d0294d217e47008d24498a9dcfa773e90/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/silence_discrepancy/lower.py), write H'=e^{−iφ}H; Z=(αI+Λ)⁻¹, C=P_L(R+F), E=(R+3F)/√3, with all rows rotated. Completing two squares bounds

    2 Re Tr(H'†K') ≤ Tr((αI+Λ)G)
                         + Tr(C H Z Hᵀ C†) + Tr(E Hᵀ Z H E†).

The rowwise positive matrices give an upper bound on the two last terms of l‖R‖²+m‖F‖²+2n Re Tr(R†F)+Tr(ΛW). See the linked earlier proof for the square completions and extraction matrices; [verify_lower.py](verify_lower.py) rechecks every leading minor. Thus Q†TQ≥W+G, Λ positive, and the assumed norm cap imply

    2⟨H',K'⟩ ≤ α+la+mb/3+24 Tr(ΛQ†DQ)+γ Tr Λ.

Importantly, no exact T equality was used. Put x₀=(1,−t), u₀=(t,1), N=1+t²; the exact target transforms to τ e^{−iφ}u₀x₀ᵀ/N. Since τ₀=55328333517/10¹¹<τ, a contradiction follows if u₀ᵀHx₀>0 and

    2τ₀ u₀ᵀHx₀ − (α+la+mb/3+(37/400)Tr Λ)N
       −24(a x₀ᵀΛx₀+b u₀ᵀΛu₀) > 0.

These polynomials are degree at most two (unlike the quartic discrepancy test). The new verifier evaluates the exact rational minimum on each closed interval by endpoints and, for a convex quadratic, the vertex if interior. All five intervals, 0,.016,.032,.065,.160,.510, are covered. Matrix positivity checks are exact and complex rows are covered by applying real quadratic forms to real and imaginary parts separately. Thus γ≤37/400 is impossible, even if only the one-sided matrix cap is imposed. No sampling, no optimizer, no inference from failed certificates.

## 2. Exact upper-bound configuration

A new control modifies the earlier explicit upper construction: it makes the signed K target exact, and releases T instead. All variables below are real and positive roots are used except h<0. Let z be the unique positive root of

    31556 z² + 16191 z − 486 = 0,
    z = (−2313+9√81505)/9016,
    r=√(a−z), v=√z, t=kz/r, k=3/(2η),
    w=√(b−k²z−t²), e=t+ηr,
    h=−v/(2τ), ℓ=e/τ.

The equation is exactly e²+z/4=τ²; consequently h²+ℓ²=1. In pointer coordinates e1,e2,e3 with L=span(e1,e2), take

    R=[[r,0],[0,v],[0,0]], S=[[t,0],[0,−kv],[0,w]],
    U=[[0,0],[h,0],[0,0]], V=[[0,ℓ],[0,0],[0,0]].

The anchor norms, cross trace rt−kv²=0, U†V=0 and combined norm are exact. Every listed Hermitian mean has zero σₓ trace. Direct multiplication gives the exact target K=(−vh/2+eℓ)|u⟩⟨x|=τ|u⟩⟨x|, including all zero entries.

Choose A₀=√a e2⟨u| and A₃=√b (n e2−j e3)⟨u|/√(n²+j²), where n=3w/2 and j=(η−3k/2)v. The second row of 3R/2+ηS vanishes, and the columns of 3S/2+ηR lie along e1 and j e2+n e3. Both null matrices therefore vanish. These anchors have weights a,b, their means meet the two actual priors, and A₀,R,U lie in L. The original thirty probabilities match by the prior stock/phase decomposition in [276] and are checked directly by the 27D contraction. This lift need not be invertible (singular coefficient matrices were explicitly admitted). It does not describe actual global dynamics.

The Gram defect is diagonal, Γ=diag(g,−g), where g=41z+22t²+h²−2a, positive. To bound it without numerical reliance, bracket the root by 0.02844024<z<0.02844025 using the increasing polynomial on positive z. The rational t²=(27/4)z²/(a−z) and g are strictly increasing there. Substitution gives

    0.099054 < g < 0.099055.

The upper verifier checks these inequalities in exact arithmetic, real radicands, direct signed target, trace, harmonics, silence, all stocks and direct original 27D contraction on both actual priors. Identity gives the original non-silent 17/4032 on both; no necessity of distinguishing the actual priors follows. The earlier [Grok Gram-removal control](https://github.com/proteinfoldingengine/WetLabEngine/blob/a90b96b91392249adaa3c2a279caab2ea163bed0/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/silence_discrepancy/gram_control.py) also passes real tests and K with silence, but has substantially larger Gram defect. Common pointer relabeling with the designated plane transformed preserves K,T and silence. A deliberately weakened dual gap fails, as expected, and the original unrelaxed angular interval is insufficient for this proof.

The domain is bounded by the retained individual and combined row Frobenius norms and is closed with the fixed plane; the construction makes it nonempty. The continuous operator norm therefore attains its minimum; strict lower and explicit upper give the claimed interval.

## Scope and implications

The earlier theorem quantified signed-matrix discrepancy at exact global Gram. This complementary result quantifies the unavoidable logical Gram disturbance at exact signed calibration, relative to the same finite model. The two numbers use different norms and are not interchangeable. The necessity is conditional on the supplied comparison, designated pointer and other stock tests; it does not establish intrinsic selection, actual access, a physical interaction, empirical finding, a new security weakness or a universal quantum law. Exact global preservation still forbids this silent construction. Strongest next test: characterize whether a single *specific direction* of logical stock can be retained instead of a spectral-defect cap, or derive a positive quantitative receiver value in the fully calibrated model from the same certificate without supplying accessibility. An exact calibrated silent candidate with smaller defect or a failed certificate inequality would refute this result.

[Scope](SCOPE.md) · [lower verifier](verify_lower.py) · [upper verifier](verify_upper.py) · [fixed replay](REPLAY.txt). Run Python 3 with SymPy 1.14 and assertions enabled. The original certificate values were reviewed, but their extension to the relaxed Gram premise and the new construction require separate exact-version review.
