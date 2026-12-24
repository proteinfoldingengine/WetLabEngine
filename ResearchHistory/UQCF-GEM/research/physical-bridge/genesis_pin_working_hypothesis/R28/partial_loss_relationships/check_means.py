"""Check the same-state ambiguity on the full-rank inherited matched pair."""
from pathlib import Path
import sys
if not __debug__:raise RuntimeError("Enable assertions")
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'intrinsic_relative_rank'))
from matched import loss,equal,hb,s1,B
from inherited import sp,rt,I,q,eq,tr,a,b,Wi,priors,effects,pull,base,J,z,eta,gram,D,target

def gram(M):return (M.H*M).applyfunc(sp.simplify)
def conj(v):return sp.conjugate(v)
def norm2(v):return sp.simplify(v*conj(v))
A,R,U,A3,V,S=loss
H=3*R/2+eta*S
P=gram(A*hb)
G=gram(H*hb)
p=a/2
g=G[0,0]
eq(P[0,0],p);eq(P[1,1],p);eq(G[1,1],g)
c=P[0,1]/p
gamma=G[0,1]/g
mu2=sp.factor(p*G.det()/g)
R2=sp.factor(P.det()*G.det()/(p*g))
eq(c,-q(1,9));eq(gamma,q(223,263))
def entries(Y):
    N=(hb*H.H*Y*hb).applyfunc(sp.simplify)
    eq(N[0,0]);eq(N[1,1])
    return N[0,1],N[1,0]
n,m=entries(A)
ne,me=entries(equal[0])
eq(ne,n);eq(m);eq(norm2(n),R2)
ratio=sp.simplify(me/ne)
eq(ratio,s1/B)
assert 0<ratio<2
b0=rt((1-ratio/2)/2)+I*rt((1+ratio/2)/2)
eq(norm2(b0),1)
r=sp.simplify(b0**2)
eq(r+conj(r),-ratio)
M=sp.Matrix([[1,b0],[conj(b0),1]])/2
eq(gram(M),M);eq(tr(M),1)
# Undo whitening, normalize to a trace-one logical pure state.
W=Wi.inv()
rho=W*hb*M*hb*W
rho=(rho/tr(rho)).applyfunc(sp.simplify)
eq(gram(rho),rho);eq(tr(rho),1)
phase=sp.expand(1+conj(r)*ratio)
eq(norm2(phase),1)
newA=phase*equal[0]
nf,mf=phase*ne,phase*me
eq(conj(b0)*nf+b0*mf,conj(b0)*n+b0*m)
eq(gram(newA),gram(A))
assert norm2(mf)>0 and norm2(nf)>0
for nn,mm in [(n,m),(nf,mf)]:
    gap=R2-norm2(nn+c*gamma*mm)
    eq(gap,norm2(mm)*((1-gamma**2)*(1-norm2(nn)/mu2)+gamma**2*(1-c**2)))
    assert (gap==0)==(mm==0)
    if mm!=0:
        assert gap>0
# Global phase of A preserves the 30 means, rank and readings by homogeneity.
# Verify the means by testing that mixed A entries separately have zero
# expectation, including their imaginary parts, before the phase change.
for rr in [loss,equal]:
    aa=rr[0]
    for prior in priors:
        for E in effects:
            mixed=sum((E[0,i]*aa.H*rr[i] for i in range(1,6)),sp.zeros(2))
            eq(tr(Wi*prior*Wi*mixed))
    assert sp.Matrix.vstack(*(sp.Matrix(1,6,list(x)) for x in rr)).rank()==6
    for prior in priors:eq(J(rr,prior,z),J(loss,prior,z))
print("Exact phase-adjusted pair: rank-six stacks, A rank two, N ranks one and two.")
print("Same full anchor Gram, five other rows, both responses and one nonzero pure-state complex mean.")
print("R^2 =",R2,"c gamma =",sp.factor(c*gamma),"gap positive for the rank-equal completion.")
