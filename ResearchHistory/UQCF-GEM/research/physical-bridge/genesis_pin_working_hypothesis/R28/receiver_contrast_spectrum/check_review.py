"""Independent coordinator corroboration of Grok #8038339067; no new review claim.
Run with frozen sibling intrinsic_relative_rank files and assertions enabled."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'intrinsic_relative_rank'))
from triplet import *
if not __debug__: raise RuntimeError("Assertions required")
def sm(M): return M.applyfunc(sp.simplify)
def rowset(ep):
    if ep == 0: return silent
    p=rt(P0[0,0]-d); t=(P0[0,1]-ep*d)/p; l=rt(d/(1+k2))
    return (z*sp.Matrix([[p,t]])+(x-ep*k*u)*sp.Matrix([[l,ep*l]]),*silent[1:])
for ep in (0,1,-1):
    rr=rowset(ep); A,R,U=rr[:3]
    C=sm(A*X*A.H)
    # Balanced outside the kernel: dual vector maps to a single logical basis.
    v=A*(A.H*A).inv()*ex.T; v=sm(v/rt((v.H*v)[0]))
    eq((v.H*C*v)[0]); assert sm(C*v)!=sp.zeros(3,1)
    j0,j1=[J(rr,B,v) for B in priors]; eq(j0,j1); assert j0>0
    print("case",ep,"nonkernel balanced positive",j0)
    if ep:
        n=(ep*k*x+u)/rt(1+k2)
        j0,j1=[J(rr,B,n) for B in priors];eq(j0,j1);eq(j0,q(50643,589120))
        eq(J(rr,priors[0],I*n),j0)
        opposite=(-ep*k*x+u)/rt(1+k2)
        assert sm(C*opposite)!=sp.zeros(3,1)
        assert sp.simplify(J(rr,priors[0],opposite)-J(rr,priors[1],opposite))!=0
        for normal in (n,(n+z/10)/rt(q(101,100))):
            eq((normal.H*normal)[0],1)
        assert sp.simplify(J(rr,priors[0],(n+z/10)/rt(q(101,100)))-J(rr,priors[1],(n+z/10)/rt(q(101,100))))!=0
        moved=list(rr); moved[1]=R*X; moved[2]=U*X
        eq(J(moved,priors[0],n),j0); eq(J(moved,priors[1],n),j1)
        print("case",ep,"kernel",j0,"phase/tilt/opposite/spectator-column controls PASS")
eq(q(17,2592)*a*(22*k2+q(81,100))/(1+k2),q(50643,589120))
eq(q(50643,589120)-q(17,2592)*(22*k2+q(81,100))/(1+k2),q(-5627,117824))
print("factor a and preserved initial residual PASS; balanced does not require kernel membership")
