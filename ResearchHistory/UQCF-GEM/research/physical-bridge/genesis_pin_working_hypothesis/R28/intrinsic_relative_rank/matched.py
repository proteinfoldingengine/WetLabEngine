"""Same fixed diagnostic, same five other rows, identical full A0 Gram, relative ranks differ."""
from inherited import *
for E in effects:
    eq(E[0,2],0);eq(E[0,3],0);eq(E[0,4],0);eq(2*eta*E[0,1],3*E[0,5])
eq(gram[0,0],q(1,24))
for j in range(1,6):eq(gram[0,j],0)
alpha=1+k*k
ep,em=(x-k*u)/rt(alpha),(x+k*u)/rt(alpha)
m=(k*x+u)/rt(alpha)
rot=sp.Matrix.vstack(m.H,z.H,ep.H)
eq(rot.H*rot,eye);eq(rot*m,z)
delta=sp.simplify((ep.H*em)[0]);eq(delta,-q(223,263))
c0=-q(1,9);B=rt(1-c0*c0);L=delta*B
s1=2*c0*L/(c0*c0+L*L);C1=(L*L-c0*c0)/(L*L+c0*c0)
eq(s1*s1+C1*C1,1);assert C1>abs(c0) and s1>0
hb=sp.Matrix([[1,1],[1,-1]])/rt(2)
def build(cs,ss,lam,rank):
    Plus=cs*z+ss*ep
    Minus=lam*z+B*em
    F=sp.Matrix.hstack(Plus,Minus)
    eq(F.H*F,sp.Matrix([[1,c0],[c0,1]]))
    A=rt(a/2)*F*hb
    eq(A.H*A,sp.diag(a-b,b))
    rr=tuple((rot*row).applyfunc(sp.simplify) for row in (A,*identity[1:3],rt(b)*z*ex,*identity[4:]))
    N=check(rr,True,False,False,True)
    stack=sp.Matrix.vstack(*(sp.Matrix(1,6,list(ar)) for ar in rr))
    assert (A.rank(),N.rank(),stack.rank())==(2,rank,6)
    print('Gram fixed; A0,N,stack ranks',2,rank,6,'J0,J1=',[J(rr,B0,z) for B0 in priors])
    return rr
loss=build(1,0,c0,1)
equal=build(C1,s1,-c0,2)
assert loss[1:]==equal[1:]
eq(z.H*loss[0],z.H*equal[0])
for prior in priors:eq(J(loss,prior,z),J(equal,prior,z))
print('All five other rows, full individual A0 Gram, entire z coefficient row and both diagnostics coincide.')
