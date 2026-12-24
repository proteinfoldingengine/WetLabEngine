# When does one scalar recover the four stocks?

Supporting argument for the [main result](README.md). We work in the calibrated model of [WetLabEngine #568](https://github.com/proteinfoldingengine/WetLabEngine/pull/568). Use the conventions of [OVERLAPS.md](https://github.com/proteinfoldingengine/WetLabEngine/blob/4b6e25e2d0716f830ff6521c6c781411be78f519/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R28/partial_loss_relationships/OVERLAPS.md). Throughout, subscripts 1 and 2 on a row indicate logical columns. A,R,U,C,V,S are complex 3-by-2 matrices. Put

    a=9/14, b=5/14, g=a−b, D=diag(a,b), η=1/√3, X=logical swap,
    P=A†A, T=U†U+V†V,
    H=3R/2+ηS, H₃=ηR+3S/2, N=H†A,
    K=(R+ηS)†U+V†(S+ηR)=2η√(ab) |2⟩⟨1|,
    k=3√a/(2η√b), k²=243/20, v=gb/[a(1+k²)]=200/16569.

The 30 comparisons, seven scalar stocks, exact signed K and exact Gram remain in force. Either retain or omit the second full null. The first full null is free. Use the two #568 projection values O(R)=O(V)=v, O(B)=|Tr(B†A)|²/‖B‖²_F, only where specified.

## Sharp floor without any fixed full stock

For F=P+12H₃†H₃ the scalar data give Tr F=5a+27b=90/7. Let Π=K†K/Tr(K†K) be the high-population projector of D, L=Tr(ΠF)=P₁₁+12‖(H₃)₁‖², δ=L−20/7. The following identity holds.

    δ = (25/2)‖R₂‖² + (7/2)‖S₁‖² + ‖C₂‖²
        + (7/2)[ ‖√a(√3R₂+S₂)−√b U₁‖²
                 + ‖√b(R₁+√3S₁)−√a V₂‖²
                 + b‖V₁‖² + a‖U₂‖² ].

To check, put r=‖R₂‖², s=‖S₁‖², u=Re⟨R₁,S₁⟩=−Re⟨R₂,S₂⟩, t=T₁₁. Denote the bracket by W. The cross terms sum to −2√(ab) Re K₂₁/η=−4ab. Thus

    W = a(b+3r−s−2√3u)+b(a−r+3s+2√3u)+b t+a(1−t)−4ab,
    14W = 22r+6s−8√3u−4(t−a).
    t−a = 22(r−s)−14√3u+g−P₁₁+‖C₂‖²

from the 11 entry of 22(R†R+S†S)+21η(R†S+S†R)+T+P+C†C=24D. Also

    L = P₁₁+4a−4r+27s+12√3u.

Substitution proves the identity. Only the norms of R,S,C, Tr T, the real R,S cross trace, the 11 Gram entry and the real 21 K entry are needed for the identity with L=F₁₁. Using Π from K to identify the same column additionally requires the stated support of K. In the full problem,

    Tr(ΠF)/Tr F ≥ 2/9.

At equality R₂=S₁=C₂=0. The bracket gives V₁=U₂=0, √a S₂=√b U₁, √b R₁=√a V₂. Thus the four full stocks of #568 follow. Conversely those four stocks imply t=a, r=s=u=0 and C₂=0, so P₁₁=g and L=20/7. The scalar thus characterizes the sector exactly. It reduces how much has to be reported. The endpoint is logically equivalent to the four stocks under calibration. No minimization law compels it. Identity has L=5a, strictly above the floor.

Within this sector write R=√a x e₁, S=√b u e₂, U=√a u e₁, V=√b x e₂. K₁₁=0 implies x⊥u. The two second-harmonic trace equations force C=√b z e₁ for a common unit normal z. The Gram gives P=diag(g,b). The two first-harmonic trace equations imply

    B=stack(x†A, u†A)=[[p,q],[−kq,−kp]],    N=(3√a/2)[[p,q],[−q,−p]].

The positive semidefinite residual P−B†B=(z†A)†z†A has zero determinant. Hence

    0=gb−(b+gk²)|p|²−(g+bk²)|q|²+k²|p²−q²|².

If O(R)=O(V)=v then |p|²=|q|²=v and q=±p. Consequently rank A=2 and rank N=1. Both signs and their distinct response orderings survive by #568. No projection values were needed to prove the floor. Neither the baseline scalar observations nor the floor alone impose rank loss.
