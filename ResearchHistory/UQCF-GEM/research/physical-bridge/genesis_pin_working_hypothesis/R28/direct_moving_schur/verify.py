"""Outward direct Schur evaluation of one frozen moving-phase cell."""
from pathlib import Path
import sys
root=Path(__file__).resolve().parent.parent
sys.path[:0]=[str(root/"moving_phase_separator"),str(root/"late_phase_cut_extension"),str(root/"early_phase_routing")]
from fractions import Fraction as Q
from mpmath import iv
from moving import phase, tests, valid
from late_separator import interval
from certify import block, g_original, square
from calibration import adjoint, conj, determinant, inverse, submatrix, trace
from early_separator import POOL
M=iv.mpf
EPS=M(1)/100000
L,R=Q(139015,262144),Q(278033,524288)
MID=(L+R)/2
assert MID==Q(556063,1048576)

def dot(x,y):return (adjoint(iv,x)*y)[0,0].real

def positive(B):
    return all(determinant(iv,submatrix(iv,B,range(n),range(n))).real>0 for n in range(1,B.rows+1))

def gram(B,y):
    return iv.matrix([[B[i,j] if i<4 and j<4 else y[i] if i<4 else conj(iv,y[j]) if j<4 else 1 for j in range(5)] for i in range(5)])

def target(B):
    B0,*_=block(M(0))
    return (trace(gram(B0,g_original)**3)-trace(B**3)-1)/3-dot(g_original,g_original)

def dual(B, invB, a, N, tau, ell, mu, s):
    if not mu>=0 or s not in (1,-1):return None
    J=s*B+mu*invB
    H=J[:2,:2]+ell*iv.eye(2)
    if not (H[0,0].real>0 and determinant(iv,H).real>0):return None
    K=J[2:,2:]-J[2:,:2]*inverse(iv,H)*J[:2,2:]
    return dot(a,K*a)-ell*N-mu-s*tau

def multipliers():
    yield "fixed", -M(13)/5,M(4)/3,1
    for i,(l,m,up) in enumerate(POOL):
        yield str(i),M(l)/100,M(m)/100,-1 if up else 1

def bounded(a,b):
    v=interval(a,b)
    B,*_=block(v)
    if not positive(B):return None,False
    invB=inverse(iv,B)
    N=dot(g_original[:2,0],g_original[:2,0]); tau=target(B)
    z=phase(v)
    anchors=iv.matrix([g_original[2]*z,g_original[3]])
    u=B[2,3];g,h=g_original[2],g_original[3]
    anti=1-square(u)-square(g)-square(h)-2*(u*h*conj(iv,g)).real < -EPS
    # Independent necessary anchor determinant (strict negativity excludes).
    ac=1-square(u)-square(anchors[0])-square(anchors[1])+2*(u*anchors[1]*conj(iv,anchors[0])).real
    if ac < -EPS:return "anchor",anti
    for name,l,m,s in multipliers():
        lo=dual(B,invB,anchors,N,tau,l,m,s)
        if lo is not None and lo>EPS:return name,anti
    return None,anti

def cover():
    todo=[(L,R,0)]; out=[]
    while todo:
        a,b,d=todo.pop()
        key,anti=bounded(a,b)
        if key is not None and anti:out.append((a,b,key));continue
        if d>=8:return None,(a,b)
        mid=(a+b)/2
        todo.extend([(mid,b,d+1),(a,mid,d+1)])
    rows=[(a,b) for a,b,k in out]
    assert valid(rows,L,R)
    assert not valid(rows[1:],L,R) and not valid(rows+[rows[-1]],L,R)
    if len(rows)>1:assert not valid(rows[::-1],L,R)
    else:assert not valid([(R,L)],L,R)
    return out,None

def feasible_control():
    B=iv.eye(4);y=iv.matrix([M(1)/3,0,M(1)/4,0]);invB=B
    N=dot(y[:2,0],y[:2,0]);tau=dot(y,y);a=y[2:,0]
    assert positive(B) and 1-dot(y,y)>0
    assert dual(B,invB,a,N,tau,M(0),-M(1),1) is None
    assert dual(B,invB,a,N,tau,-M(3),M(0),1) is None
    count=0
    for name,l,m,s in multipliers():
        b=dual(B,invB,a,N,tau,l,m,s)
        if b is not None:
            assert not b>EPS
            count+=1
    assert count>0
    return count

if __name__=='__main__':
    print("PROSPECTIVE CELL",L,R,"midpoint",MID,flush=True)
    iv.dps=55
    orig=tests(L,R)
    print("ORIGINAL cell moving/antipode",orig,flush=True)
    assert orig[0] is False and orig[1]
    for prec in (55,75):
        iv.dps=prec
        point=bounded(MID,MID); whole=bounded(L,R)
        print("PRECISION",prec,"direct midpoint",point,"whole cell",whole,flush=True)
        assert point[0] is not None and point[1]
        print("FEASIBLE OWN-TARGET CONTROL valid duals",feasible_control(),"invalid mu and H rejected",flush=True)
    iv.dps=55
    rows,failed=cover()
    if rows is None:
        print("INCONCLUSIVE first terminal cell",failed,flush=True)
    else:
        print("CERTIFIED complete cell",len(rows),"exact leaves; damaged coverage rejected",flush=True)
        for a,b,key in rows: print(a,b,key)
