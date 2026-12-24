# Extending the calibrated bound to a nonzero residual

Use [the notation and hypotheses of the main note](README.md). Allow γ=‖T−24D‖op with

    F=ηS,   G=U†U+V†V,   W=22R†R+66F†F+21(R†F+F†R),
    T=W+G+A†A+C†C,   K=(R+F)†U+V†(R+3F)/√3=2η√(ab)|2⟩⟨1|.

All row norms are Frobenius unless indicated. The [reviewed five-chart argument](../calibrated_response_floor/README.md) uses a projected harmonic of rank at most one. We make that projection exactly deficient by changing an auxiliary array and accounting for its cost. No modified array is asserted to solve the original constraints.

## Project and remove the residual

Suppose γ+260(s+e)+200s²≤37/400 where e=σ/√p. In particular e<1/100 and s<1/100. Take an X eigenvector v minimizing ‖Nv‖. The stock gives ‖Av‖²=p. Then w=Av/√p is unit, ‖H†w‖=e and ‖(I−P)w‖≤s/√p≤2s. Choose P′ onto the plane spanned by w and a unit vector in P perpendicular to Pw. The common line and the angle of w to P give ‖P′−P‖op≤2s.

    R′=P′R,   U′=P′U,   F′=F−ww†H,
    δ=‖R−R′‖≤3s,   ε=‖U−U′‖≤3s,   ‖F′−F‖=e.

Since w†(3R′/2+F′)=0, the projected harmonic P′(3R′/2+F′) has a unit logical kernel vector l. Choose h orthogonal to l. Use primes for W,G,K evaluated on R′,F′,U′,V. The unaltered values satisfy ‖F‖<1/2, ‖R‖,‖U‖,‖V‖≤1 and Re Tr R†F=0. Therefore

    |c|=|Re Tr R′†F′| ≤ δ/2+e,
    |‖F′‖²−b/3| ≤ 1.01 e,
    W′ ≤ W + (21δ+110e) I,       G′ ≤ G.

For the W inequality, projecting R alone removes a positive term 22(R−R′)†(R−R′) and changes the cross term by at most 21δ. Then changing F costs at most [66(1+e)+42]e ≤ 110e in operator norm.

## Angular restriction

From P′F′l=−3R′l/2, expansion gives

    h†W′h = 22(a−δ²)+41‖R′l‖²+66‖F′h‖²+42c.
    24 h†Dh ≥ 22a−γ−22δ²−42δ−152e.

Here W≤T≤24D+γI. The total error is at most γ+198s²+126s+152e ≤37/400. Thus |h₂|²≤(2a+37/400)/(24(a−b)), and |h₂/h₁|≤0.51. This is the exact interval covered by the [inherited rational verifier](../calibrated_response_floor/verify_floor.py).

## Certificate cost

In the logical basis h,l with phases as in the linked proof, denote the signed test matrix by Z including its phase, and the other certificate coefficients by Λ,α,ℓ,m,n. The two completed squares and positive matrices there apply to R′,F′,U′,V because the projected kernel equation is exact, R′ and U′ lie in P′, and V and F′ are unrestricted on its complement. They give

    2 Re Tr Z†K′ ≤ α Tr G′+ℓ‖R′‖²+m‖F′‖²+2nc+Tr Λ(W′+G′).

On every chart ‖Z‖<6, 13/20<Tr Λ<1, Λ positive, α>0, |ℓ|<13, |m|<1 and |n|<5. The m bound follows directly from the five rational numerators. Projecting R,U costs at most 1.5ε+δ in K since (R−R′)†U′=0. The additional F cost is at most (1+√3)e≤3e. Hence

    2 Re Tr Z†K ≤ α+ℓa+mb/3+24 Tr(ΛD_rot)+γ Tr Λ
                    +168s+117s²+158e.

Indeed the signed comparison costs 90s+36e, the R stock 117s², F at most 2e, the cross term at most 15s+10e, and the Gram term at most 63s+110e. D_rot is D in the chosen logical basis. The last three error terms on display are bounded by [260(s+e)+200s²]Tr Λ. This contradicts the strict rational gap of (37/400)Tr Λ above the same baseline on the chart containing h. Thus (2) follows. At γ=0 substitute s+e≤1/3000 and use s≤s+e to obtain the stated contradiction.

Only the original five positive matrix checks are reused. The projected proof extends them to the new domain. It assumes no rank for A, H or N and uses neither full harmonic null. The constants are sufficient bounds.
