# Can the same relationships permit silence and both response orderings?

The following three exact six-row configurations differ only in the first row. They have the same **seven whole stock matrices**, all 30 original actual-prior probabilities, full signed K, full weighted Gram and second null. The six-by-six coefficient matrix is invertible in every case. One configuration is silent for both priors and has rank equality. The other two have strict rank loss and positive responses, with opposite orderings. Neither first full null nor rank loss is assumed.

## An overlap test without a designated diagnostic

Let H=3R/2+ηS, N=H†A₀ and let Y be the orthogonal projector onto ker H†. This projector is fixed by the supplied rows, even if H is singular. Set M=A₀†Y A₀. With the inherited stock tests and Tr N=Tr(XN)=0,

    Tr M + |Tr(XM)| ≤ a,

with equality exactly when rank N < rank A₀. Indeed the two trace tests force N=[[v,w],[−w,−v]]. A singular N therefore annihilates at least one of the vectors e±=(1,±1)ᵀ/√2 along the axis of the two whitened priors. Each satisfies ‖A₀e±‖²=a/2 by the anchor stock tests. Hence N e±=0 implies a nonzero A₀e± in ker H†, so rank drops. Conversely a rank drop implies singular N. The larger of the two values 2‖Y A₀e±‖² is the displayed left side, and it reaches a exactly in the stated case. This identifies an equivalent geometric relation. Saturation is an extra condition unless established independently.

## Shared rows

Use pointer basis z,x,u and row vectors eₓ=(1,0), eᵤ=(0,1). Let a=9/14, b=5/14, D=diag(a,b), η=1/√3, k=3√a/(2η√b), k²=243/20. All square roots below denote positive roots. Set

    R=√a x eₓ,   S=√b u eᵤ,
    U=(9/10)√a u eₓ,   V=((11/10)√b x+f z)eᵤ,
    f²=1−(81/100)a−(121/100)b=33/700.

The two cross stocks vanish as matrices. The coefficient sum 9/10+11/10=2 gives exactly K=2η√(ab) eᵤ†eₓ. Set δ=19a/100, A=a+δ, B=b−δ. Then U†U+V†V=diag(a−δ,b+δ). The anchor pair must contribute diag(A,B) to recover the exact weighted Gram 24D.

## Silent first row and shared second anchor

Set

    w=a/(1+k²),  h=[A(a−B)−k²w²]/(A−B),
    p²=(k²w−h)/(k²−1),  q²=(h−w)/(k²−1),
    A₀=x(p,iq)+u(−ikq,−kp),  P=A₀†A₀,  Q=diag(A,B)−P.

The two squared amplitudes are 4315350771/801158242780 and 34850451429/801158242780. P has trace a, first diagonal h, purely imaginary nonzero off-diagonal P₁₂ and determinant k²w². Thus Q has trace b and determinant zero by h's definition. Its first diagonal is 16604279829/71852757200>0. Fix the common second anchor

    A₃=z(m,Q₁₂/m),   m=√Q₁₁.

A₃†A₃=Q and the second full null holds. N=(3√a/2)[[p,iq],[−iq,−p]] is invertible with both required traces zero. The three rows A₀,R,U have no z component, giving zero response on both priors. R,U,S supply the directions x eₓ,u eₓ,u eᵤ. Modulo these, A₀ contributes x eᵤ, V contributes z eᵤ and A₃ contributes z eₓ, so the six rows are independent.

## Two alternative first rows

For ε=±1 set

    d=det(P)/a=21870/484183,   l=√(d/(1+k²)),
    r=√(P₁₁−d),   t=(P₁₂−εd)/r,
    A₀′=z(r,t)+(x−εku)l(1,ε).

Because Re P₁₂=0, subtracting d[[1,ε],[ε,1]] from P gives determinant det P−ad=0 with first diagonal r²>0. Thus A₀′†A₀′=P, preserving every full stock matrix. N′=(3√a l/2)[[1,ε],[−ε,−1]] has rank one and both required traces zero. The rank of A₀′ remains two. After eliminating the R,U,S,V,A₃ rows the last z eᵤ coefficient has imaginary part Im(P₁₂)(1/r+r/m²)≠0. Hence both full coefficient matrices are invertible. Direct substitution yields

    J₀ = 1010633/278889408 + ε·153√15/1936732,
    J₁ = 1010633/278889408 + ε·459√5/1936732.

Both responses are positive and the sign of J₁−J₀ is ε. The overlap test returns 0,a,a across the three cases. The accompanying exact replay checks all 30 probability comparisons on the inherited 27-dimensional effects for each configuration, as well as the stated matrices, ranks and diagnostic values.

The rows U,V differ from the fixed identity rows of §5.6.80.7. This construction compares three candidates within a larger domain, keeping those altered rows identical across all three. It leaves the sharp bound for fixed identity spectators unchanged. No physical event, readout selection or empirical observation is implied.
