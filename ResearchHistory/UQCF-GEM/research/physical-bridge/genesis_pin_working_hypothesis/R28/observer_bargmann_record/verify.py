"""Exact synthetic Gram controls, not BDRH calibrated fixtures. Python + SymPy."""
import sympy as S
R=S.Rational
I=S.I
checks=0
def eq(a,b):
    global checks
    if isinstance(a,S.MatrixBase):
        assert (a-b).applyfunc(S.simplify)==S.zeros(*a.shape),(a,b)
    else: assert S.simplify(a-b)==0,(a,b)
    checks+=1
def dot(a,b): return S.simplify((a.conjugate().T*b)[0])
def projector(i): return S.diag(*[int(k in i) for k in range(5)])
G=[projector([0,4]),projector([1]),projector([2]),projector([3])]
E=G[2]+G[3]; F=G[1]+G[3]
eq(sum(G,S.zeros(5)),S.eye(5))
for g in G:
    eq(g*g,g);eq(g,g.conjugate().T)
h=S.eye(5)[:,4]
positive=0; rank4=0; rank3=0; negative=0
for x in [R(1,4),R(1,9),R(1,16)]:
    for r in [R(0),R(1,4),R(1,2),R(3,4),R(1)]:
        j=x*r
        e=S.Matrix([S.sqrt(j),S.sqrt(x-j),S.sqrt(x-j),S.sqrt(1-2*x+j),0])
        u=(G[0]+G[1])*e/S.sqrt(x)
        v=(G[0]+G[2])*e/S.sqrt(x)
        for z in [e,u,v,h]: eq(dot(z,z),1)
        eq(dot(e,u),S.sqrt(x));eq(dot(e,v),S.sqrt(x));eq(dot(u,v),r)
        eq(dot(e,u)*dot(u,v)*dot(v,e),j)
        eq(dot(e,G[0]*e),j)
        for A,w in [(E,u),(F,v)]:
            eq(A*w,S.zeros(5,1));eq(A*h,S.zeros(5,1));eq(dot(e,A*e),1-x)
            # Original site/anchor form: a=h/3+sqrt(8/9)u, y=3h/5+4e/5.
            a=h/3+S.sqrt(R(8,9))*w; y=R(3,5)*h+R(4,5)*e
            eq(dot(a,A*a),0);eq(dot(y,A*y),R(16,25)*(1-x))
        K=S.Matrix.hstack(h,e,u,v); M=K.conjugate().T*K
        # Exact Gram preservation under isometric embedding into joint outcome space.
        target=S.Matrix([[1,0,0,0],[0,1,S.sqrt(x),S.sqrt(x)],[0,S.sqrt(x),1,r],[0,S.sqrt(x),r,1]])
        eq(M,target)
        det=S.factor(target.det());eq(det,(1-x)**2-(r-x)**2)
        if r==1: eq(det,0);rank3+=1
        else: assert det>0;checks+=1;rank4+=1
        positive+=1
    for zeta in [-1,I,-I]:
        e=S.Matrix([1,0]);u=S.Matrix([S.sqrt(x),S.sqrt(1-x)]);v=S.Matrix([S.sqrt(x),S.sqrt(1-x)*zeta])
        g=dot(u,v);B=S.simplify(dot(e,u)*g*dot(v,e))
        eq(g,x+(1-x)*zeta);eq(B,x*x+x*(1-x)*zeta)
        assert S.im(B)!=0 or S.re(B)<0;checks+=1
        eq(dot(u,u),1);eq(dot(v,v),1)
        assert S.simplify(abs(g)**2)<1;checks+=1
        negative+=1
# Independent symbolic determinant identity and rank-three boundary.
x,r=S.symbols('x r',real=True)
eq(S.Matrix([[1,S.sqrt(x),S.sqrt(x)],[S.sqrt(x),1,r],[S.sqrt(x),r,1]]).det(),(1-x)**2-(r-x)**2)
eq(S.expand((1-x)**2-(r-x)**2),(1-r)*(1+r-2*x))
print(f'positive controls={positive}; rank-three aligned={rank3}; rank-four compatible={rank4}; rank-three incompatible={negative}; exact checks={checks}')
