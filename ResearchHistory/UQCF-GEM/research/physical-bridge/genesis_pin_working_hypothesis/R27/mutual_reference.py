"""Exact tangent witnesses through the original R27 equal-share configuration."""
import sympy as S
from itertools import combinations,product
I=S.I
Q=S.Matrix([[1]*4,[1,1,I,I],[1,-1,1,-1]])
W=S.diag(64,3,5)
G=Q.H*W*Q
edges=list(combinations(range(4),2))
x,s,w,t,a,b=S.symbols('x s w t a b',real=True)
V=S.Matrix([[0]*4,[0,x,a,a+w],[0,s,b,b+t]])
D=I*Q.multiply_elementwise(V)
H=D.H*W*Q+Q.H*W*D
def dotL(i,j):return S.expand(2*S.re(G[j,i]*H[i,j]))
def minor(j):
    r=S.Symbol('r',real=True)
    A=Q+r*D
    A.col_del(j)
    M=A.det()
    return S.expand(M*S.conjugate(M)).coeff(r,1)
d=[minor(j) for j in range(4)]
dp=[S.expand((4*v-sum(d))/128) for v in d]
def phase(i,j,k):
    cycle=S.expand(G[i,j]*G[j,k]*G[k,i])
    return S.sign(S.im(cycle)),S.simplify(S.im(H[i,j]/G[i,j]+H[j,k]/G[j,k]+H[k,i]/G[k,i]))
m=S.Symbol('m')
roots=S.solve(-354*m**2-60*m+670,m)
count=0
assert [S.expand(G[i,j]*G[j,i]) for i,j in edges]==[3844,4770,3490,3490,4770,3844]
assert len(roots)==2 and len(set(roots))==2
for omit in edges:
    for l,r in product(roots if omit!=(0,1) else [None], roots if omit!=(2,3) else [None]):
        if l is not None and r is not None and l==r:continue
        eq=[dotL(i,j) for i,j in edges if (i,j)!=omit and (i,j) not in [(0,1),(2,3)]]
        if l!=None:eq.append(x-l*s)
        if r!=None:eq.append(w-r*t)
        eq.append(s-1 if l!=None else t-1)
        A,B=S.linear_eq_to_matrix(eq,[x,s,w,t,a,b])
        assert S.simplify(A.det())!=0
        sub=dict(zip([x,s,w,t,a,b],A.inv()*B))
        def slope(z):return S.simplify(z.subs(sub))
        i,j=sorted(set(range(4))-set(omit))
        phases=[phase(i,j,k) for k in omit]
        p,q=[slope(sign*z) for sign,z in phases]
        shares=[slope(z) for z in dp]
        assert all(z.is_zero is False for z in [p,q,*shares])
        # Coefficient of order two, using the fact that each saddle branch is odd.
        V1=V.subs(sub).applyfunc(S.simplify)
        D1=I*Q.multiply_elementwise(V1)
        D2=-Q.multiply_elementwise(V1.multiply_elementwise(V1))/2
        G1=(D1.H*W*Q+Q.H*W*D1).applyfunc(S.expand)
        G2=(D2.H*W*Q+Q.H*W*D2+D1.H*W*D1).applyfunc(S.expand)
        def second(i,j):
            return S.expand(2*S.re(G[j,i]*G2[i,j])+G1[i,j]*G1[j,i])
        rhs=[-second(i,j) for i,j in edges if (i,j)!=omit and (i,j) not in [(0,1),(2,3)]]
        sub2=dict(zip([x,s,w,t,a,b],A.inv()*S.Matrix(rhs+[0]*(6-len(rhs)))))
        H2=(G2+H.subs(sub2)).applyfunc(S.expand)
        def phase2(i,j,k):
            return S.simplify(sum(S.im(H2[u,v]/G[u,v]-(G1[u,v]/G[u,v])**2/2) for u,v in [(i,j),(j,k),(k,i)]))
        diff=S.simplify(p-q)
        diff2=S.simplify(sum((-1)**n*phases[n][0]*phase2(i,j,k) for n,k in enumerate(omit)))
        L1=slope(dotL(*omit))
        L2=S.simplify(second(*omit)+dotL(*omit).subs(sub2))
        assert any(z.is_zero is False for z in [L1,L2])
        assert any(z.is_zero is False for z in [diff,diff2])
        assert (diff==0)==(omit in [(0,2),(1,3)])
        assert (L1==0)==(omit in [(0,1),(2,3)])
        assert phases[0][0]*phases[1][0]==(-1 if omit in [(0,1),(2,3)] else 1)
        count+=1
        print(omit,'split',diff,diff2,'missing',L1,L2)
assert count==12
