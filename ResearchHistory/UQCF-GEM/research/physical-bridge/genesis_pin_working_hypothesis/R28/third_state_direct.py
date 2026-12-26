"""Third-state example cross-check. Requires Python 3, SymPy, assertions.
Rebuild the channel as in [261]. Use characteristic polynomials directly.
Only the final displayed chart numbers are rounded. No search over effects.
"""
if not __debug__:
    raise RuntimeError('Enable assertions')
import sympy as s

r=s.sqrt
R=s.Rational
I=s.eye(3)
n=s.Matrix([r(3),r(2),r(6)])/r(11)
v=s.Matrix([r(2),-r(3),0])/r(5)
U=s.Matrix.hstack(v,n.cross(v))
G=s.Matrix([[1,r(6)/3,1/r(2)],[r(6)/3,1,1/r(3)],[1/r(2),1/r(3),1]])
def simp(A):return A.applyfunc(lambda x:s.simplify(x.expand()))
def L(A):return simp((U*A*U.H).multiply_elementwise(G))
assert U.H*U==s.eye(2) and all(G[:j,:j].det()>0 for j in (1,2,3))
F=[U[i,:].H*U[i,:] for i in range(3)]
X,Y,Z=s.Matrix([[0,1],[1,0]]),s.Matrix([[0,-s.I],[s.I,0]]),s.diag(1,-1)
states=[s.eye(2)-a/s.trace(a) for a in F]+[(s.eye(2)+t*Y)/2 for t in [1,-1]]
assert all(a.is_hermitian and a.rank()==1 and s.simplify(a.trace())==1 for a in states)
rho=list(map(L,states))
M=L(s.eye(2)/2)
assert simp(I/2-M-(n*n.T).multiply_elementwise(G)/2)==s.zeros(3)

eye = s.eye


def tr(a):
    return s.simplify(a.trace().expand())


# Recover the four explicit matrices of the paper (one Y sign at a time).
assert 4*rho[0]==s.Matrix([[0,0,0],[0,3,-1],[0,-1,1]])
assert 3*rho[1]==s.Matrix([[2,0,-1],[0,0,0],[-1,0,1]])
assert 5*rho[2]==s.Matrix([[2,-2,0],[-2,3,0],[0,0,0]])
assert 22*M==s.Matrix([[8,-2,-3],[-2,9,-2],[-3,-2,5]])
assert simp((rho[3]-rho[4])*r(11))==s.I*s.Matrix([[0,-2,1],[2,0,-1],[-1,1,0]])
def characteristic(x):
    return [s.simplify(a.expand()) for a in x.charpoly().all_coeffs()]
def metrics(B,i,k):
    # Cyclic products have the same characteristic polynomial, even at rank two.
    v,w = B*rho[i],B*rho[k]
    a,b,c,d = characteristic(v*w)
    assert a==1 and d==0 and c>=0 and b<=0
    overlap = -b
    f = -b+2*r(c)
    a,b,c,d = characteristic(v-w)
    assert a==1 and b==0 and c<0
    # The largest absolute eigenvalue solves x^3 + cx - |d| = 0.
    lo,hi = R(0),R(1)
    for turn in range(32):
        x = (lo+hi)/2
        if x**3+c*x-abs(d)<0:
            lo = x
        else:
            hi = x
    assert lo**3+c*lo-abs(d)<0<=hi**3+c*hi-abs(d)
    return overlap,lo,hi,f
h = s.Matrix([1,-1,0])+(1+s.I*r(7))*s.Matrix([1,1,2])/2
H = simp(h*h.H)
cases = [I,I-H/28,I-H/14,I-H/28-H.conjugate()/22]
for n,B in enumerate(cases):
    p=[tr((B*x)**2) for x in rho]
    for fixed in (False,True):
        i=max([0,2] if fixed else [0,1,2],key=lambda u:p[u])
        k=0 if i==1 else 1
        assert not fixed or k==1
        a,l,u,f=metrics(B,i,k)
        for y in (3,4):
            b,v,w,g=metrics(B,y,k)
            assert p[i]-p[y]>R(39 if fixed else 206,10000)
            assert b-a>R(679,10000)
            assert l-w>R(48 if fixed else 54,1000)
            assert g-f>R(26,1000)
            if n==0 and not fixed:
                assert a==f==R(4,15) and b==R(9,22) and g==b+2*r(5)/33
                assert R(77078988,10**8)<l<u<R(77078989,10**8)
                assert R(58018751,10**8)<v<w<R(58018752,10**8)
                print('identity values',y,a,b,round(float(l),6),round(float(v),6),f,g)
        print('setting',n,'fixed',fixed,'i',i,'k',k,'both signs passed')
