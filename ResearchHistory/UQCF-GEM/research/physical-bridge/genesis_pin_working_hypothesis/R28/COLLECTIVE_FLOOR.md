# The exact six-copy participation floor

F16 · proposed Q01-R28-COLLECTIVE-FLOOR · 20 December 2026 MST · Conditional mathematics

In the normalized family of [§4.33](../REVISION_28.md), every smaller derived ray score is at least Q*, where

    0.123739232717623733 ≤ Q* ≤ 0.123739232717623734.

This is a certified enclosure. The root and formula below define Q* exactly. It is the largest common lower bound on individual scores, equivalently the minimum over feasible states of the smallest of six scores. It is neither an average nor a minimax value. Attaining it in one copy fixes the entire triple of its orientation at the floor and excludes the other triple from equality.

## Which relationships are retained?

Use the [six embeddings](https://github.com/proteinfoldingengine/WetLabEngine/blob/b0834f533abee278daff12b4ddaff19816232660/ResearchHistory/UQCF-GEM/research/physical-bridge/genesis_pin_working_hypothesis/R27/intrinsic_gain.py) with orthonormal f,g,n,m, residuals q=(n+√3 ω m)/2 for all three cube roots of unity ω and orientations j=0,1. In the shared plane U has rows (−u,iv), (−iv,u), where u=√(242/265), v=√(23/265). Put fⱼ=Uʲf, gⱼ=Uʲg, σ=(−1)ʲ. Use a=59/69, b=16√5/69, K=√46/24, r=√(101−20a), A=(10−a)/r, B=b/r, c=1/(20r).

Fix the two intersection scores F=1/4, the signed shared gaps σ K/200 and all six zero private gaps. The reference ratio 10 fixes the comparison. These are the supplied constraints. Other ray scores, ranks and local traces are free. The score being bounded is the expectation of the projector on (fⱼ−σ e)/√2, e=A gⱼ−B q. All copies use a common positive trace-one Y. Larger ambient spaces are allowed.

## Reduction to a real Gram inequality

Temporarily use f,g for the selected orientation's fⱼ,gⱼ. Write ⟨p,q⟩ for ⟨p|Y|q⟩, linear in q, and use its real part as a real Gram form. Underlying vectors are the images under √Y. Set G=⟨g,g⟩, N=⟨n,n⟩, z=Re⟨g,n⟩. Both orientations have the same G by the plane trace. The constraints give

    ⟨f,g⟩=x+i y,   x=σ/400,   y=k(G−F),   k=v/(2u),
    Re⟨f,n⟩=l=−σ a/(200b),   Im⟨g,n⟩=h=(1−u)l/v.

Indeed the other f is −u f−iv g. Its squared norm gives y. The zero private gaps read a x+b Re⟨f,q⟩=0. Summing over ω gives l. Subtracting the mean forces both components of ⟨f,m⟩ to vanish. The other orientation gives −l, hence h, and forces ⟨g,m⟩=0 since the two f directions span the plane.

The real Gram block of f, i g, g and the column for n are

    H = [[ F, −y, x ], [ −y, G, 0 ], [ x, 0, G ]],   w=(l,h,z)ᵀ.

For every real column t, the squared norm of the difference between n and the corresponding combination gives

    N ≥ 2tᵀw − tᵀHt,     N+G ≤ 1−F.

In the score formula one must account for possible n,m interference. Let N₀ be the squared length of the real orthogonal projection of √Y n onto the real span of √Y f, i√Y g, √Y g. The inequalities hold with N₀ replacing N. Since √Y m is orthogonal to that span, the squared norm of √Y e is at least

    J = A²G − AB z + B² N₀/4.

The smaller score is therefore at least (F−c+J)/2. This projection step permits complex coherences and arbitrary exterior weight.

## Exact boundary and supporting inequality

In the following formulas use G in [0.0059334,0.0059335]. Define

    D=FG−y²,   V=G(1−x²/D),   T=1−F−G,
    M=(G l²+2y l h+F h²)/D,   Z=x(G l+y h)/D,
    z=Z+√(V(T−M)),   t=H⁻¹w.

Here D,V,T−M are strictly positive. Block elimination gives wᵀH⁻¹w=M+(z−Z)²/V=T. Take G* at a zero of

    A² − B²/4 − AB (t₂²+t₃²−2k t₁t₂−1)/(2t₃) = 0.

The [rational interval certificate](collective_floor.py) checks continuity denominators and opposite endpoint signs, then bisects a sign-changing interval. Freeze t at that root. Put μ=AB/(2t₃)−B²/4 > 0. For ANY feasible assignment, including singular plane blocks, use its own G,z,H,w in

    J ≥ J+μ(N₀+G−1+F)
      ≥ (A²+μ)G−AB z + (B²/4+μ)(2tᵀw−tᵀHt)−μ(1−F).

The coefficient of z vanishes by the choice of μ. The coefficient of G vanishes by the root equation. The right side is constant. Equality holds at the starred values with N₀=T. Thus

    Q* = (F−c+A²G*−AB z*+B²T*/4)/2.

This proves global sharpness without assuming that a state optimizes anything. The root only constructs a certificate.

## A common witness and the equality pattern

Take two complex vectors representing f,g with Hermitian Gram entries F,x+i y,G at G*. Such vectors exist since D−x²>0. Use their linear combination t₁ f+t₂ i g+t₃ g for the image of n and zero for m. The Hermitian Gram matrix of these four images in the selected basis is a positive trace-one Y. It has the required H,w and satisfies both intersection scores, both shared gaps and all private ties. All three residuals in this orientation reach Q*. Changing σ leaves the formula for Q* unchanged.

Conversely equality forces N₀=T since μ>0, so m and any exterior directions have zero weight. Equality in the Gram inequality forces the displayed linear combination for n. Then h=−y t₁+G t₂ fixes G because t₂−k t₁ is nonzero. Thus z=z*>0.063. In the other orientation the corresponding value is v(t₂ x+t₃ y)+u z < −0.057. The interval check verifies these strict signs for either σ. Equality in both orientations is impossible. In particular the six-copy floor is attained in triples, never in all six at once.

## Scope and replay

The archived state with smaller score about 0.247271 is a feasible nonattaining control. No dynamical selection, universal floor or spontaneous occurrence follows. If the supplied scores and scale are released, the number need not persist. This result is for the stated gaps and intersection scores, not all seven scores per copy held fixed.

Run python collective_floor.py with assertions enabled. The standard-library code encloses square roots using integer square roots and all other operations with rational intervals. The [frozen output](COLLECTIVE_FLOOR_REPLAY.txt) records both signs. The proof handles the embeddings analytically. The interval code checks the scalar certificate.
