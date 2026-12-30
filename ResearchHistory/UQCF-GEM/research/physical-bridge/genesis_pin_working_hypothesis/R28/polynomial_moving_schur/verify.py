"""Centered, denominator-cleared Schur certificate; outward interval arithmetic."""
from pathlib import Path
import sys
root=Path(__file__).resolve().parent.parent
sys.path[:0]=[str(root/"direct_moving_schur"),str(root/"moving_phase_separator"),str(root/"late_phase_cut_extension"),str(root/"early_phase_routing")]
from fractions import Fraction as Q
from itertools import permutations
from mpmath import iv
from calibration import calibration, adjoint, conj
from certify import block,g_original
from late_separator import interval
from moving import valid
from verify import bounded, multipliers, feasible_control

M=iv.mpf
def C(x): return iv.mpc(x.real,x.imag)
def cp(x):return (C(x),)
def add(a,b):
    return tuple((a[i] if i<len(a) else C(0))+(b[i] if i<len(b) else C(0)) for i in range(max(len(a),len(b))))
def neg(a):return tuple(-x for x in a)
def sub(a,b):return add(a,neg(b))
def sc(a,s):return tuple(x*s for x in a)
def mul(a,b):
    out=[C(0) for _ in range(len(a)+len(b)-1)]
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]+=x*y
    return tuple(out)
def cj(a):return tuple(conj(iv,x) for x in a)
def real(a):return tuple(C(x.real) for x in a)
def summ(xs):
    out=cp(0)
    for x in xs:out=add(out,x)
    return out
def prod(xs):
    out=cp(1)
    for x in xs:out=mul(out,x)
    return out
def val(a,t):
    out=C(0)
    for x in reversed(a):out=out*t+x
    return out
def det(A):
    n=len(A)
    return summ(sc(prod(A[i][p[i]] for i in range(n)),(-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))) for p in permutations(range(n)))
def minor(A,r,c):return [[A[i][j] for j in c] for i in r]
def leading(A):return [real(det(minor(A,range(i),range(i)))) for i in range(1,len(A)+1)]
def adj(A):
    n=len(A)
    return [[sc(det(minor(A,[k for k in range(n) if k!=j],[k for k in range(n) if k!=i])),(-1)**(i+j)) for j in range(n)] for i in range(n)]
def matmul(A,B):
    return [[summ(mul(A[i][k],B[k][j]) for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def dot(a,b):return summ(mul(cj(x),y) for x,y in zip(a,b))
def mpdot(a,b):return [[dot([cj(x) for x in row],[r[j] for r in b]) for j in range(len(b[0]))] for row in a]
def trace(A):return real(summ(A[i][i] for i in range(len(A))))
def pd(ps,t):return all(val(p,t).real>0 for p in ps)
def raw_calibration():
    # recalculate every constant at current precision, no rounded decimal conversion
    l,k,p,q,s,t,ya,yb,za,zb,alpha2,beta,Q0,z,L=calibration(iv)
    return l,p,q,ya,yb,za,zb,beta,z
def chart(left,right):
    l,p,q,ya,yb,za,zb,beta,z=raw_calibration()
    span=beta.real/(-beta.imag)-M(1)/8
    v=(C(interval((left+right)/2)),C(interval((right-left)/2)))
    kap=add(cp(M(1)/8),sc(v,span))
    d=add(cp(1),mul(kap,kap))
    delta=sc(v,16*span)
    u=add(sc(d,iv.mpc(1,8)/9),sc(mul(delta,sub(cp(1),sc(kap,iv.j))),M(1)/9))
    base=[[1,q,l,l],[q,1,za,zb],[l,conj(iv,za),1,0],[l,conj(iv,zb),0,1]]
    B=[[sc(d,base[i][j]) for j in range(4)] for i in range(4)]
    B[2][3]=u;B[3][2]=cj(u)
    g=[p,z,conj(iv,ya),conj(iv,yb)]
    phase=sc(sub(v,cp(M(7)/16)),-M(16)/3)
    e=add(cp(1),mul(phase,phase))
    A=[sc(add(sub(cp(1),mul(phase,phase)),sc(phase,2*iv.j)),g[2]),sc(e,g[3])]
    B0=iv.matrix(base);B0[2,3]=iv.mpc(1,8)/9;B0[3,2]=conj(iv,B0[2,3])
    G0=iv.matrix([[B0[i,j] if i<4 and j<4 else g[i] if i<4 else conj(iv,g[j]) if j<4 else 1 for j in range(5)] for i in range(5)])
    norm=sum((x.real**2+x.imag**2) for x in [C(g[0]),C(g[1])])
    total=sum((x.real**2+x.imag**2) for x in map(C,g))
    T=(sum((G0**3)[i,i].real for i in range(5))-1)/3-total
    anti=sub(sc(mul(d,d),1-(C(g[2]).real**2+C(g[2]).imag**2)-(C(g[3]).real**2+C(g[3]).imag**2)),real(mul(u,cj(u))))
    anti=sub(anti,sc(real(mul(d,sc(u,g[3]*conj(iv,g[2])))),2))
    return B,d,A,e,norm,T,anti

def border(B,d,A,e,N,T,ell,mu,s):
    if not mu>=0 or s not in (1,-1):return None
    detB=real(det(B));D=mul(d,detB);d2=mul(d,d)
    Adj=adj(B)
    J=[[add(sc(mul(detB,B[i][j]),s),sc(mul(d2,Adj[i][j]),mu)) for j in range(4)] for i in range(4)]
    H=[[mul(d2,add(J[i][j],sc(D,ell if i==j else 0))) for j in range(2)] for i in range(2)]
    V=[mul(d2,summ(mul(J[i][j+2],A[j]) for j in range(2))) for i in range(2)]
    K=dot(A,[summ(mul(J[i+2][j+2],A[j]) for j in range(2)) for i in range(2)])
    E2=mul(e,e)
    trace3=trace(matmul(matmul(B,B),B))
    L=add(mul(d2,sub(real(K),sc(mul(D,E2),ell*N+mu+s*T))),sc(mul(mul(detB,E2),trace3),M(s)/3))
    return [H[0]+[V[0]],H[1]+[V[1]],[cj(V[0]),cj(V[1]),real(L)]]

def test(a,b):
    B,d,A,e,N,T,anti=chart(a,b);t=M([-1,1])
    if not pd(leading(B),t) or not val(d,t).real>0 or not val(e,t).real>0:return None,False,None
    an=val(anti,t).real<0
    for name,l,m,s in multipliers():
        K=border(B,d,A,e,N,T,l,m,s)
        if K is not None:
            mins=leading(K)
            if pd(mins,t):return name,an,[str(val(p,t).real) for p in mins]
    return None,an,None

def controls():
    B=[[cp(int(i==j)) for j in range(4)] for i in range(4)]
    d=e=cp(1); A=[cp(M(1)/4),cp(0)];N=M(1)/9; tau=M(25)/144
    # For identity B, T=tau+tr(B^3)/3
    T=tau+M(4)/3
    assert border(B,d,A,e,N,T,M(0),-M(1),1) is None
    H=border(B,d,A,e,N,T,-M(3),M(0),1)
    assert not pd(leading(H)[:2],M(0))
    count=0
    for name,l,m,s in multipliers():
        K=border(B,d,A,e,N,T,l,m,s)
        if K is not None and pd(leading(K)[:2],M(0)):
            assert not pd(leading(K),M(0))
            count+=1
    assert count>0
    return count

def symmetry(a):
    B,d,A,e,N,T,anti=chart(a,a);t=M(0);l,m,s=-M(13)/5,M(4)/3,1
    K=border(B,d,A,e,N,T,l,m,s);D=val(real(det(K)),t).real
    order=[1,0,3,2];U=[iv.j,-1,-iv.j,1]
    BB=[[sc(B[i][j],U[i]*conj(iv,C(U[j]))) for j in range(4)] for i in range(4)]
    BB=[[BB[i][j] for j in order] for i in order];AA=[sc(A[i-2],U[i]) for i in order[2:]]
    KK=border(BB,d,AA,e,N,T,l,m,s);DD=val(real(det(KK)),t).real
    # Same determinant under block-preserving unitary/permutation; interval overlap
    assert not (D.a>DD.b or DD.a>D.b)
    assert pd(leading(K),t)==pd(leading(KK),t)
    return pd(leading(K),t)

L,R=Q(139015,262144),Q(278033,524288); MID=(L+R)/2; F=Q(71175683,134217728)
if __name__=='__main__':
    print("CELL",L,R,"LEFT TERMINAL",L,F,"MID",MID)
    for prec in (55,75):
        iv.dps=prec
        print("PRECISION",prec,"FEASIBLE control valid duals",controls(),"direct original",feasible_control(),flush=True)
        for a,b in [(L,L),(MID,MID),(R,R),(L,F),(L,R)]:
            key,anti,mins=test(a,b)
            print("POLY",a,b,key,anti,flush=True)
            if mins is not None:
                print("  MINORS",*[str(x) for x in mins],flush=True)
            if a==b:
                direct=bounded(a,a)
                print("  DIRECT",direct,flush=True)
                if key is not None:assert direct[0] is not None
                assert anti==direct[1]
        print("SYMMETRY",symmetry(MID),flush=True)
        k,anti,_=test(L,R)
        if k is not None and anti:
            rows=[(L,R)]
        else:
            rows=[]
            for i in range(16):
                a=L+(R-L)*i/16;b=L+(R-L)*(i+1)/16
                name,ant,_=test(a,b)
                if name is not None and ant:rows.append((a,b))
                else:print("UNCERTIFIED",a,b,name,ant,flush=True)
        if valid(rows,L,R):
            assert not valid(rows[1:],L,R) and not valid(rows+[rows[-1]],L,R)
            assert not valid([(b,a) for a,b in rows],L,R)
            print("CERTIFIED",len(rows),"cells; damaged coverage rejected",flush=True)
        else:
            print("NOT CERTIFIED",len(rows),"of 16 fallback cells; not feasibility",flush=True)
