"""Prospectively specified moving phase cut. Interval certificate, not a physical path."""
from pathlib import Path
import sys
root=Path(__file__).resolve().parent.parent
sys.path[:0]=[str(root/"late_phase_cut_extension"),str(root/"early_phase_routing")]
from fractions import Fraction as Q
from mpmath import iv
from late_separator import interval, lower_bound
from certify import block, g_original, square
from calibration import conj, determinant, inverse, adjoint, trace
from early_separator import coefficients, POOL
import extend_cut as fixed
iv.dps=55
M=iv.mpf
A,B,C=Q(7,16),Q(17,32),Q(23,32)
EPS=M(1)/100000
def phase(v):
    q=-M(16)/3*(v-M(7)/16)
    return (1-q*q+2*iv.j*q)/(1+q*q)
def tests(a,b):
    v,mid=interval(a,b),interval((a+b)/2)
    mat,_,pivot,rate,shift=block(v)
    if not (pivot>0 and 1-square(mat[1,2])>0 and rate>0): return False,False
    x,y=g_original[2],g_original[3]; u=mat[2,3]
    antipode=1-square(u)-square(x)-square(y)-2*(u*y*conj(iv,x)).real
    ant=antipode < -EPS
    z=phase(v)
    lb=lower_bound(mat,z,v,shift,mid)
    if lb is not None and lb>EPS: return True,ant
    # Ref326's reviewed angular coefficients c+Re(conj(z)*w), a valid
    # lower bound over the whole v cell using fixed midpoint matrices.
    rows=coefficients(v,mid)
    return any(c+(conj(iv,z)*w).real>EPS for c,w in rows),ant

def valid(rows,a,b):
    t=a
    for x,y in rows:
        if x!=t or y<=x:return False
        t=y
    return bool(rows) and t==b

def cover(a,b,predicate):
    todo=[(a,b,0)]; good=[]
    while todo:
        x,y,depth=todo.pop()
        if predicate(x,y):good.append((x,y));continue
        if depth>=14:return None,(x,y)
        mid=(x+y)/2;todo.extend([(mid,y,depth+1),(x,mid,depth+1)])
    assert valid(good,a,b)
    assert not valid(good[1:],a,b) and not valid(good+[good[-1]],a,b)
    if len(good)>1:assert not valid(good[::-1],a,b)
    return good,None

def direct(v0):
    v=interval(v0);mat,*_,shift=block(v); B0,*_=block(M(0));g=g_original;z=phase(v)
    # Direct inverse and exact trace target rather than centered shift.
    def gram(B,g):return iv.matrix([[B[i,j] if i<4 and j<4 else g[i] if i<4 else conj(iv,g[j]) if j<4 else 1 for j in range(5)] for i in range(5)])
    def dot(x,y):return (adjoint(iv,x)*y)[0].real
    N=dot(g[:2,0],g[:2,0]);tau=(trace(gram(B0,g)**3)-trace(mat**3)-1)/3-dot(g,g)
    a=iv.matrix([g[2]*z,g[3]]);inv=inverse(iv,mat);bds=[]
    for l,m,up in [(-260,0,False),(-260,0,False)]+POOL:
        if l==-260:m=M(400)/3
        l,m=M(l)/100,M(m)/100; sg=-1 if up else 1
        J=sg*mat+m*inv; H=J[:2,:2]+l*iv.eye(2)
        if not(H[0,0].real>0 and determinant(iv,H).real>0):continue
        K=J[2:,2:]-J[2:,:2]*inverse(iv,H)*J[:2,2:]
        bds.append(dot(a,K*a)-l*N-m-sg*tau)
    # Anchor determinant is independently valid.
    anchor=-(1-square(mat[2,3])-square(a[0])-square(a[1])+2*(mat[2,3]*a[1]*conj(iv,a[0])).real)
    return any(x>EPS for x in bds+[anchor]), max(float(x.a) for x in bds+[anchor])
if __name__=='__main__':
    assert abs(phase(interval(A))-1)<M(1)/10**40
    assert abs(phase(interval(B))-iv.mpc(3,-4)/5)<M(1)/10**40
    print('PASS continuous phase endpoint match, Cayley denominator positive')
    for x in [A,(A+B)/2,B]:
        print('POINT',x,'envelope moving/antipode',tests(x,x),'direct',direct(x)[0],flush=True)
    fx=cover(B,C,fixed.excluded)
    print('FIXED [17/32,23/32]',len(fx[0]) if fx[0] else ('NOT CERTIFIED',fx[1]),flush=True)
    if any(not all(tests(x,x)) for x in [A,(A+B)/2,B]):
        print('MOVING LINE NOT CERTIFIED: at least one prescribed rational point has no positive bound in frozen pool; not feasibility')
    else:
        mx=cover(A,B,lambda a,b:all(tests(a,b)))
        print('MOVING [7/16,17/32]',len(mx[0]) if mx[0] else ('NOT CERTIFIED',mx[1]),flush=True)
