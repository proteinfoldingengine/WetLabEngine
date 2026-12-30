"""Exact checks of prior spectra, pooling and label erasure."""
from pathlib import Path
import sys
import sympy as sp
if not __debug__:
    raise RuntimeError("Enable assertions")
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"intrinsic_relative_rank"))
from inherited import X,eta,rt,q,a,b,priors,Wi,tr,eq,fro2,rows,identity,eye
import triplet
import matched
p=a/2
g=9*p/4+b/6
ts=(-2/rt(15),-2/rt(5))
B=[(Wi*m*Wi).applyfunc(sp.simplify) for m in priors]
basis=sp.Matrix([[1,1],[1,-1]])/rt(2)
def simp(M): return M.applyfunc(sp.simplify)
def purity(M): return tr(M*M)
def record(rr,label):
    A,R,_,_,_,S=rr
    H=3*R/2+eta*S
    N=simp(H.H*A)
    N0=simp(basis*N*basis)
    eq(N0[0,0]);eq(N0[1,1])
    high=max(fro2(N0[:,0]),fro2(N0[:,1]))
    gaps,normalized,planes=[],[],[]
    for M,d in [(A,p),(H,g)]:
        P=simp(M.H*M)
        det=sp.simplify(P.det())
        eq(tr(P),2*d);eq(tr(X*P))
        assert sp.simplify(g*p*det/d**2-high)>=0
        states=[simp(M*m*M.H/(2*d)) for m in B]
        normalized.append(states)
        planes.append(simp(M*P.inv()*M.H) if det!=0 else None)
        gap=sp.factor(purity(states[1])-purity(states[0]))
        eq(gap,q(4,15)*det/d**2)
        eq(11*(1-purity(states[1])),3*(1-purity(states[0])))
        gaps.append(gap)
        plus,minus=[simp(M*(sp.eye(2)+t*X)*M.H/(2*d)) for t in (ts[0],-ts[0])]
        eq(purity(plus),purity(minus))
        if det>0: assert fro2(plus-minus)>0
    if label.startswith('silent'):
        assert gaps==[q(5184,69169)]*2
        assert min(gaps)>q(7,184921875)
    same=planes[0]==planes[1]
    a0,a1=normalized[0]
    h0,h1=normalized[1]
    if same:
        eq(a0+h0,planes[0]);eq(a1+h1,planes[0])
    for w in [0,q(1,3),q(1,2),p/(p+g),1]:
        shift=simp(w*(a1-a0)+(1-w)*(h1-h0))
        assert (shift==sp.zeros(3))==((same and w==q(1,2)) or (w==1 and A.rank()==1))
        heavy=(h1-h0) if w<=q(1,2) else (a1-a0)
        slack=sp.simplify(fro2(shift)-(1-2*w)**2*fro2(heavy))
        assert slack>=0
        if 0<w<1: assert (slack==0)==same
    # Recover the two endpoint mixtures from the two original pooled priors.
    w=p/(p+g)
    T0=simp(w*a0+(1-w)*h0)
    T1=simp(w*a1+(1-w)*h1)
    slope=simp((T1-T0)/(ts[1]-ts[0]))
    recovered_A=[sp.zeros(3) for j in range(2)]
    recovered_H=[sp.zeros(3) for j in range(2)]
    for sign in (1,-1):
        Q=simp(T0+(sign-ts[0])*slope)
        AH=simp(Q*(Q-w*eye)/((1-w)*(1-2*w)))
        AA=simp(Q*(Q-(1-w)*eye)/(w*(2*w-1)))
        for j,t in enumerate(ts):
            recovered_A[j]+=(1+sign*t)*AA/2
            recovered_H[j]+=(1+sign*t)*AH/2
    for j in range(2):
        eq(recovered_A[j],normalized[0][j])
        eq(recovered_H[j],normalized[1][j])
    unscaled=simp(2*p*(a1-a0)+2*g*(h1-h0))
    assert fro2(unscaled)>0
    # Compare the pooled column matrices by direct diagonalization identities.
    for j in (0,1):
        y=A*basis[:,j]; h=H*basis[:,j]
        Q=simp(y*y.H+h*h.H)
        eq(Q*y,p*y);eq(Q*h,g*h)
        eq(Q*(Q-p*eye)/(g*(g-p)),h*h.H/g)
    print(label,'purity gains',gaps,'equal pooling cancels',same,'raw sum changes',True)
eq(q(4,15)/(g*3000**2),q(7,184921875))
eq(p/(p+g),q(108,371))
record(identity,'identity')
record(rows,'silent compensated')
record(triplet.silent,'silent six')
record(matched.equal,'matched equal rank')
record(matched.loss,'matched loss')
print('Purities, equal-purity controls, five pooling weights and raw mixture inversion pass.')
