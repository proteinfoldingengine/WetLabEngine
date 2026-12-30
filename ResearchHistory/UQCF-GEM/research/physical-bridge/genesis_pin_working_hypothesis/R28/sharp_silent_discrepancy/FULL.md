# A silent family with one more independent row

Use the weighted conventions of [the signed discrepancy problem](../silence_discrepancy/README.md) and the variables of [root.py](root.py). In particular a=9/14, b=5/14 and τ=√15/7. Pointer basis columns are b₁,b₂,b₃ with b₃ the normal. Use positive square roots. The parameters are z,h,v.

    x=√(a−z),   y=√z,   j=3z/(2x),   w=√(b/3−9z/4−j²)
    O=√(1+v²),   W=√3 w,   E=(x+3j+7yv/2)/(√3 O)
    T=τ+(y/2−v(x+j))h,   D₀=W²+E²,   p=√(D₀(1−O²h²)−T²)
    Q=(WT−Ep)/D₀,   L=(ET+Wp)/D₀
    q=Q/√3,   l=L/(√3 O),   c=vh,   d=−vl

Take the four weighted rows

    R       = [[x,0],[0,y],[0,0]]     S/√3 = [[j,0],[0,−3y/2],[0,w]]
    U       = [[0,c],[h,0],[0,0]]     V/√3 = [[0,l],[d,0],[q,0]].

The new freedom v allows nonzero c,d while keeping cl+hd=0. The norm identities x²+y²=a, 3(j²+9y²/4+w²)=b and h²+c²+3(d²+q²+l²)=1 follow from L²+Q²=1−O²h². All four norm stocks for R,S,U,V are diagonal and both cross traces vanish by xj=3y²/2 and cl+hd=0. The diagonal of K vanishes and

    K₁₂=(x+j)c−7yd/2+3wq,   K₂₁=−yh/2+(x+3j)l.

Their sum is τ since WQ+EL=T. Thus the error is antisymmetric, invisible to the two real priors. The relative Frobenius discrepancy is √2 K₁₂/τ when K₁₂>0.

## Completing the anchor rows

The residual weighted Gram is diag(f,1−f) with

    f=2a−41z−66j²−h²−3d²−3q².

For 0≤f<b use the earlier [anchor lift](../silence_discrepancy/UPPER.md) in the present coordinates.

    C=√((a−f)/(1−2f)),   M=√((b−f)/(1−2f))
    v₀=(i√f M,√(1−f) C)ᵀ,   v₃=(i√f C,−√(1−f) M)ᵀ
    J=−23y/12,   n=3w/2
    A₀=b₂ v₀†,   A₃=(n b₂−J b₃)v₃†/√(n²+J²).

The two anchor stocks sum to the residual Gram, have traces a,b and pure imaginary off-diagonals. The first harmonic has zero second row. The second harmonic has columns proportional to b₁ and J b₂+n b₃. This proves both full nulls. A₀,R,U all lie in the designated plane, giving exact silence. These identities impose the 30 original probabilities, all stock tests and exact global Gram.

**Stack rank.** At f=0 the anchors span b₂ and b₃ on the second logical column, while R,S add just b₁ on the first. The independent U,V occupy the complementary three entries, giving rank five. For 0<f<b write (Xᵢ,Yᵢ) for the two components at each pointer i of a column in the kernel of the flattened six-row stack. A₀,R,S give

    Y₂=iρ X₂,   ρ=√f M/(√(1−f) C)>0,
    X₁=−yY₂/x,  Y₃=(3/2+j/x)yY₂/w=iδρ X₂,    δ>0.

U,V give Y₁=−X₂/v and X₃=l(1/v+v)X₂/q=λX₂, λ>0. Hence A₃ requires

    [√f C(n−Jλ)+√(1−f) Mρ(n−Jδ)]X₂=0.

The bracket is positive, so all components vanish. The stack has rank six.

## Approaching the isolated value

At the root of [root.py](root.py), take z=y² and v=c/h. Its equations imply d=−vl and f=0. The sign WL−EQ>0 identifies the radical branch above at the root, since the squared value is p². These signs follow directly from the isolating box. Hold h,v fixed and decrease z slightly. [upper.py](upper.py) checks the signs, radicands and ∂f/∂z<−40 on the entire rectangular box

    .02677≤z≤.02678,   −.12322≤h≤−.12320,   .00574≤v≤.00576.

In detail, denoting z derivatives by primes, L²+Q² is constant. Hence Q′=(T′−E′L−W′Q)/(W−EQ/L) and f′=−41−132jj′−2QQ′/O². The denominator is positive. Continuity therefore gives rank-six silent configurations approaching the rank-five discrepancy as closely as desired, with both full nulls maintained. Whenever a lower bound is sharp at this root, it also gives the infimum on that domain restricted to rank six. This approximation alone does not decide attainment there.

**Explicit invertible witness.** Take the exact decimals z=.026771585230204, h=−.123212149625631, v=.005748243824637. Rational intervals certify 1.44×10⁻¹⁴<f<1.45×10⁻¹⁴ and

    .0142807938820961 < √2 K₁₂/τ < .0142807938820962.

The retained antisymmetric contrast exceeds 97.98039%. Run python3 -B upper.py for the interval proof and python3 -B crosscheck.py for a separate numerical reconstruction of the 27-dimensional effects. The latter is a consistency check only.
