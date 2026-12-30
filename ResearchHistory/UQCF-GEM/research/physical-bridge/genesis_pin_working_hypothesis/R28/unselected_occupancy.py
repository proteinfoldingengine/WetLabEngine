"""Python 3, SymPy, assertions enabled. Fixed input, no pointer projection."""
import sympy as s
r=s.sqrt
R=s.Rational
def eq(a,b):
    if isinstance(a,s.MatrixBase):
        assert (a-b).applyfunc(s.simplify)==s.zeros(*a.shape)
    else: assert s.simplify(a-b)==0,(a,b)
def P(x):return x*x.H
def unit(x):return x/r((x.H*x)[0])
def tr(X,Y):return s.simplify(s.trace(X*Y))
I=s.eye(3)
z,x,u=I.columnspace()
a=unit(z+x); b=unit(z+x+u)
Q=I-P(z)
L=s.Matrix.vstack(a.H*Q,b.H*(I-P(a))*Q,z.H*(I-P(b))*(I-P(a))*Q)
W=L*s.Matrix.hstack(x,u)
n=s.Matrix([r(3),r(2),r(6)])/r(11)
H=W.H*W
assert H.det()>0
Pi=I-P(n)
eq(W*H.inv()*W.H,Pi)
# Any orthonormal basis for ran(W) gives the same all-input ranges.
v=unit(s.Matrix([r(2),-r(3),0]))
F=s.Matrix.hstack(v,n.cross(v))
eq(F.H*F,s.eye(2)); eq(F*F.H,Pi)
k=s.kronecker_product
tags=[a,b,z]
def tag(t):return s.Matrix.hstack(*[k(i,j) for i,j in zip([z,x,u],t)])
raw=tag(tags)*F
settled=tag([z,z,z])*F
for V in [raw,settled]:
    eq(V.H*V,s.eye(2))
    for e in [z,x,u]:
        eq(V.H*k(P(e),I)*V,F.H*P(e)*F)
def interval(name,O,diag):
    eq(raw.H*k(I,O)*raw,F.H*s.diag(*diag)*F)
    B=F.H*s.diag(*diag)*F
    vals=list(B.eigenvals())
    assert len(vals)==2
    lo,hi=sorted(vals,key=float)
    for lam in [lo,hi]:
        eq((B-lam*s.eye(2)).det(),0)
    print(name,lo,hi)
    return lo,hi
lo,hi=interval('active',Q,[R(1,2),R(2,3),0])
eq(lo,(5-r(3))/11);eq(hi,(5+r(3))/11)
amin,_=interval('a overlap',P(a),[1,R(2,3),R(1,2)])
assert amin>R(1,2)
for j,diag in enumerate([[R(1,4),R(1,6),0],[0,R(1,9),0],[R(1,8),R(25,108),0]]):
    O=P(L[j,:].H)
    mn,mx=interval('loss '+str(j+1),O,diag)
    eq(settled.H*k(I,O)*settled,s.zeros(2))
    if j==1: eq(mn,0)
    else: assert mn>0
eq(settled.H*k(I,Q)*settled,s.zeros(2))
silent2=unit(s.Matrix([r(6),0,-r(3)]))
eq(Pi*silent2,silent2)
eq(tr(Q,P(a))*silent2[0]**2,R(1,3))
eq(tr(Q,(8*P(a)+9*P(b)+5*P(z))/22),R(5,11))
# Arbitrary-state overlap bound equality, with alpha=1/2.
test=unit(3*z+x)
eq(tr(P(a),P(test)),R(4,5)); eq(tr(Q,P(test)),R(1,10))
eq((r(R(4,5)/2)-r(R(1,5)/2))**2,R(1,10))
# Extra dark space: isometric copy of old tags in an orthogonal summand.
embed=s.eye(6)[:,3:]; original=s.eye(6)[:,:3]
eq(L*original.H*embed,s.zeros(3))
eq(embed.H*embed,I)
# Lower-bound unit test for a state with active weight but no strict advantage.
eq(tr(Q,P(u)),1);eq(tr(P(a),P(u)),0)
print('equal label effects, silent settled, dark embedding, and comparison controls PASS')
