"""R27 exact algebra and interval checks. Run with assertions enabled."""
import io,contextlib
import sympy as s
if not __debug__:
    raise RuntimeError("Assertions required")
with contextlib.redirect_stdout(io.StringIO()):
    import writer_strength as w
    import finite as f
R=s.Rational
a=s.sqrt(R(3,2))
x,y,z=s.Matrix([8,a,0]),s.Matrix([0,s.I*a,0]),s.Matrix([0,0,s.sqrt(5)])
H=s.diag(s.Matrix([[61,16*a],[16*a,-61]])/s.sqrt(4105),1)
w.check_zero(H.H*H-s.eye(3))
blocks=w.S,w.A,w.B
def flatten(v):
    return s.Matrix.hstack(*(v[j]*s.sqrt(R(3,len(ls)))*op.reshape(9,1)
                             for j,ls in enumerate(blocks) for op in ls))
J=[flatten(s.eye(3)[:,i]) for i in range(3)]
for i in range(3):
    for j in range(3):
        w.check_zero(J[i].H*J[j]-int(i==j)*J[i].H*J[i])
assert s.Matrix.hstack(*J).rank()==9
def ptr(M,E):
    return sum((M[:,h].reshape(3,3)*E*M[:,h].reshape(3,3).H
                for h in range(9)),s.zeros(3,3))
for U,ranks in [(s.eye(3),(5,3,4)),(H,(5,4,4))]:
    C=U*w.columns(x,y,z)
    w.check_zero(C.H*C-w.G)
    assert tuple(flatten(U*v).rank() for v in [z,y,x])==ranks
    for h in range(4):
        M=flatten(C[:,h])
        N=flatten(w.Q[:,h])
        w.check_zero(M.H*M-N.H*N)
        for l in range(9):
            E=s.eye(9)[:,l].reshape(3,3)
            w.check_zero(ptr(M,E)-ptr(N,E))
    print("Reference Gram and all single-arm channels verified. Ranks",ranks)
def cross(a,b):
    return [f.plus(f.cm(a[j],b[k]),f.scale(f.point(-1),f.cm(a[k],b[j]))) for j,k in [(1,2),(2,0),(0,1)]]
one=f.point(1),f.point(0)
def nz(x):
    return any(l>0 or r<0 for l,r in x)
from collections import Counter
counts=Counter()
for row in f.seen:
    x,y,u,v=[tuple(row[i:i+2]) for i in range(0,8,2)]
    A,B,C,D=(one,one,one),(one,f.cm(x,u),f.cm(y,v)),(one,x,y),(one,u,v)
    def rank(a,b,c,d):
        w=cross(cross(a,b),cross(c,d))
        return sum(n for n,t in zip((1,3,5),w) if nz(t))
    assert all(nz(v) for v in cross(cross(A,B),cross(C,D)))
    counts[rank(A,B,C,D),rank(A,C,B,D),rank(A,D,B,C)]+=1
print(counts)
assert counts=={(9,9,9):16}
# Exhaust equal-dependence case at the six supplied magnitudes.
# Exact signs in a real quadratic field, radical r=sqrt(h).
def sign(val,h):
    val=s.expand(s.radsimp(val))
    # Use the squarefree radical even when sqrt(h) includes an integer factor.
    rad=s.sqrt(h).as_coeff_Mul()[1]
    if rad==1:
        assert val.is_Rational
        return s.sign(val)
    b=val.coeff(rad)
    a=s.expand(val-b*rad)
    assert a.is_Rational and b.is_Rational
    if a*b>=0:return s.sign(a+b)
    return s.sign(a)*s.sign(a*a-b*b*rad**2)
cases=set()
# A separate numerical check of existence at every accepted assignment.
import numpy as np
def witness(tag,j,k,X,Y,Z,D,h,m,n):
    X,Y,Z,D,k=map(float,(X,Y,Z,D,k))
    x,y,z=np.zeros((3,3),dtype=complex)
    left,right=[a for a in range(3) if a!=j]
    if tag=='z':
        z[j]=np.sqrt(Z)
        x[left]=np.sqrt(X)
        y[left]=1j*np.sqrt(D/X)
        y[right]=1j*np.sqrt(Y-D/X)
    elif tag=='x':
        x[j]=np.sqrt(X)
        y[j]=1j*np.sqrt(D/X)
        y[left]=1j*np.sqrt(Y-D/X)
        z[right]=np.sqrt(Z)
    else:
        y[j]=1j*np.sqrt(Y)
        x[j]=np.sqrt(D/Y)
        x[left]=np.sqrt(X-D/Y)
        z[right]=1j*np.sqrt(Z)
    T=np.column_stack([x,y,z])
    sub=T[[left,right]]
    ev,U=np.linalg.eigh((sub@sub.conj().T).real)
    weights=np.array([72-8*k,3*k,5*k])
    t=(weights[left]-ev[0])/(ev[1]-ev[0])
    assert -1e-12<=t<=1+1e-12
    c,d=np.sqrt(np.clip([1-t,t],0,1))
    T[[left,right]]=np.array([[c,d],[-d,c]])@U.T@sub
    M=T@np.array([[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]])
    assert np.max(abs(abs(M)**2-weights[:,None]))<1e-10
    assert np.linalg.matrix_rank(M)==3 and np.max(abs(M.sum(axis=1)))<1e-12
    assert np.max(abs(abs(M.conj().T@M)**2-np.array(
        [[5184,m,n,h],[m,5184,h,n],[n,h,5184,m],[h,n,m,5184]])))<1e-8
for h,m,n in ((3844,4770,3490),(4770,3844,3490),(3490,4770,3844)):
    for branch in (-1,1):
        Z=36+branch*s.sqrt(h)/2
        X=s.radsimp((72-Z+(n-m)/(4*Z))/2)
        Y=s.expand(72-Z-X)
        D=s.expand((m-(72-2*X)**2)/4)
        assert s.expand((72-2*Y)**2+4*D-n)==0
        if branch==1:
            assert sign(D,h)<0
            continue
        assert all(sign(v,h)>0 for v in [X,Y,Z,D,X*Y-D])
        for tag,b,l,r in [('z',Z,X,Y),('x',X+D/X,Y-D/X,Z),('y',Y+D/Y,X-D/Y,Z)]:
            for j,k in enumerate(((72-b)/8,b/3,b/5)):
                k=s.expand(s.radsimp(k))
                if sign(k,h)<=0 or sign(6-k,h)<0:continue
                weights=[72-8*k,3*k,5*k]
                weights.pop(j)
                if sign((weights[0]-l)*(weights[0]-r)-(D if tag=='z' else 0),h)>0:continue
                assert sign(sum(weights)-l-r,h)==0
                cases.add(k)
                witness(tag,j,k,X,Y,Z,D,h,m,n)
                print(h,tag,"SAB"[j],k)
assert len(cases)==10
# Confirm all are distinct using disjoint rational rounding intervals.
rounded=set()
for k in cases:
    h=next(h for h in (3844,4770,3490) if k.is_Rational or k.has(s.sqrt(h).as_coeff_Mul()[1]))
    center=round(float(k)*10**8)
    assert all(sign(R(1,2)+e*(10**8*k-center),h)>0 for e in (-1,1))
    rounded.add(center)
assert len(rounded)==10
print("Distinct strengths times 10^8, rounded",sorted(rounded))
