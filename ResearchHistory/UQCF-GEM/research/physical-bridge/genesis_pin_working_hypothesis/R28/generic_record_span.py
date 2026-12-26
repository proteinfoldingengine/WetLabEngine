"""Deterministic reconstruction of inherited seed rule, exact projective tests.
No imported archived program, new sampling campaign, or physical data.
The original artifact lacks per-ray coordinates and a pinned NumPy version.
"""
from fractions import Fraction as F
from itertools import permutations
import hashlib
import struct
import numpy as np
import sympy as s

C=0
def check(p):
    global C
    assert bool(p)
    C+=1
def eq(a,b):
    check(a==b)
def det2(a,b):
    return a[0]*b[1]-a[1]*b[0]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def proj(a):return (a[0]**2,2*a[0]*a[1],a[1]**2)
def det3(A):
    return sum(((-1)**sum(i>j for k,i in enumerate(p) for j in p[k+1:])) * A[0][p[0]]*A[1][p[1]]*A[2][p[2]] for p in permutations(range(3)))
def cross(z,k,l):
    a,b=z[k];c,d=z[l]
    return (a*c+b*d,b*c-a*d) # z_k conjugate(z_l)
def projective_rank(v):
    return det3([proj(a) for a in v])
def sign(x):return (x>0)-(x<0)
def qform(H,v):
    return sum(H[i][j]*v[i]*v[j] for i in range(2) for j in range(2))
def tr(H):return H[0][0]+H[1][1]
def psd(H):
    return H[0][0]>=0 and H[1][1]>=0 and H[0][0]*H[1][1]-H[0][1]**2>=0

a,h=F(9,14),F(17,108)
w=a*h/48
eq(w,F(17,8064));eq(2*w,F(17,4032))
rng=np.random.default_rng(355358)
print("numpy",np.__version__,"sympy",s.__version__,"seed 355358; deterministic source-rule replay")
for name in ("original_raw","altered_raw","transported"):
    raw=[]; dirs={"xu":[],"uz":[],"xz":[]}
    for _ in range(16):
        re=rng.normal(size=3);im=rng.normal(size=3)
        raw.extend((float(re[i]),float(im[i])) for i in range(3))
        z=[(F(float(re[i])),F(float(im[i]))) for i in range(3)]
        for key,i,j in (("xu",1,2),("uz",2,0),("xz",1,0)):
            v=cross(z,i,j)
            check(dot(v,v)>0)
            eq(dot(v,v),(z[i][0]**2+z[i][1]**2)*(z[j][0]**2+z[j][1]**2))
            # Common phase multiplication by i; same product.
            eq(v,cross([(-y,x) for x,y in z],i,j))
            # Coordinate reversal conjugates the residual.
            eq(cross(z,j,i),(v[0],-v[1]))
            dirs[key].append(v)
    p,q=dirs["xu"][:2]; b,d=dirs["uz"][:2]
    e,f,g=dirs["xz"][:3]
    D=projective_rank((e,f,g))
    check(det2(p,q)!=0);check(det2(b,d)!=0);check(D!=0)
    eq(D,2*det2(e,f)*det2(e,g)*det2(f,g))
    eq(D,projective_rank((f,g,e)))
    eq(-D,projective_rank((f,e,g)))
    eq(D,projective_rank(tuple((v[0],-v[1]) for v in (e,f,g)))*-1)
    # A row is unchanged geometrically by scalar ray re-expression.
    eq(4*D,projective_rank(((-2*e[0],-2*e[1]),f,g)))
    # Reject substituted duplicate or zero-direction controls.
    eq(projective_rank((e,e,g)),0);eq(projective_rank((e,f,(0,0))),0)
    # Independent exact SymPy determinant of the same rational entries.
    def rational(x):return s.Rational(x.numerator,x.denominator)
    eq(s.Matrix([[rational(x) for x in proj(v)] for v in (e,f,g)]).det(),rational(D))
    eq(s.Matrix([[rational(x) for x in v] for v in (p,q)]).det(),rational(det2(p,q)))
    eq(s.Matrix([[rational(x) for x in v] for v in (b,d)]).det(),rational(det2(b,d)))
    eq(det2(p,p),0);eq(det2(b,b),0)
    # A wrong full ray mask is not quiet: its xz residual is nonzero.
    check(dot(e,e)>0)
    digest=hashlib.sha256(b"".join(struct.pack(">dd",x,y) for x,y in raw)).hexdigest()
    print(name,"draws=16","xu/uz/xz determinant signs",sign(det2(p,q)),sign(det2(b,d)),sign(D),"coefficients SHA256",digest)
    if name!="transported": print("  exact idealized trace",2*w)
    else: print("  transported source has zero old closure factor; positive trace not inferred")
# Two nonorthogonal readings, same normalized mass w; distinct traces.
v=(1,0);t=(1,1);u=(0,1)
Hplus=((w,-w/4),(-w/4,3*w/2));Hminus=((w,w/4),(w/4,w/2))
Hiso=((w,F(0)),(F(0),w))
for H,J in ((Hplus,5*w/2),(Hminus,3*w/2),(Hiso,2*w)):
    check(psd(H));eq(qform(H,v),w*dot(v,v));eq(qform(H,t),w*dot(t,t));eq(tr(H),J)
    if H!=Hiso:check(qform(H,u)!=w)
    else:eq(qform(H,u),w)
check(projective_rank((v,t,u))!=0)
eq(projective_rank((v,t,t)),0)
# Orthogonal pair fixes trace even without third direction, not full Gram.
Hoff=((w,w/2),(w/2,w));check(psd(Hoff));eq(qform(Hoff,v),w);eq(qform(Hoff,u),w);eq(tr(Hoff),2*w);check(qform(Hoff,t)!=2*w)
# Explicit global isometry realizing each H, and silent control.
I=s.eye(3);z,x,u=[I[:,i] for i in range(3)]
n=(z+x+u)/s.sqrt(3);kr=s.kronecker_product;P=lambda q:q*q.H
p0=I-P(z);L=p0*(I-P(n))*(I-P((z+x)/s.sqrt(2)))*p0;E=kr(P(z),L.H*L)
eq(s.simplify((n.H*L.H*L*n)[0]),s.Rational(17,108))
B=s.diag(s.Rational(9,14),s.Rational(5,14))
def matrixeq(A,B): check(A.shape==B.shape and all(s.simplify(x)==0 for x in A-B))
def weight(M):return s.simplify(s.trace(E*M*B*M.H))
for delta in (s.Rational(1,2),s.Rational(-1,2),s.Integer(0)):
    c1=1/s.sqrt(48); c2=(-delta/2+s.I*s.sqrt(1+delta-delta**2/4))/s.sqrt(48)
    alpha=s.simplify(s.conjugate(c1)*c1+s.conjugate(c2)*c2)
    Z=kr(z,n);X=kr(x,n);U=kr(u,z);zero=s.zeros(9,1)
    W1=s.Matrix.hstack(c1*Z,zero);W2=s.Matrix.hstack(c2*Z,zero);W0=s.Matrix.hstack(s.sqrt(1-alpha)*X,U)
    matrixeq(W1.H*W1+W2.H*W2+W0.H*W0,s.eye(2))
    eq(weight(W1),s.Rational(17,8064))
    eq(weight((W1+W2)/s.sqrt(2)),s.Rational(17,8064))
    eq(weight(W1)+weight(W2)+weight(W0),s.Rational(17,8064)*(2+delta))
    eq(weight(W0),0)
    eq(weight(W2),s.Rational(17,8064)*(1+delta))
# Identity or record-silent W leaves both columns exactly in original encoding.
W0=s.Matrix.hstack(kr(x,n),kr(u,z));matrixeq(W0.H*W0,s.eye(2));eq(weight(W0),0)
# Hidden imaginary quiet direction: the two focus contractions cannot see it.
# Orthogonal record flag j lies in a removed quiet direction. Three distinct
# output record flags each carry the same first-column amplitude; residual flag
# W0 ensures an isometry, while j is unseen by either focus.
Z=kr(z,n);X=kr(x,n);U=kr(u,z);zero=s.zeros(9,1)
Wflag=s.Matrix.hstack(Z/s.sqrt(48),zero)
Wrest=s.Matrix.hstack(s.sqrt(s.Rational(15,16))*X,U)
matrixeq(3*Wflag.H*Wflag+Wrest.H*Wrest,s.eye(2))
eq(3*weight(Wflag)+weight(Wrest),s.Rational(17,2688))
eq(2*w+w,F(17,2688))
print("two nonorthogonal traces",3*w/2,5*w/2,"three-direction trace",2*w)
print("orthogonal pair fixes trace, not Gram; hidden quiet surplus",3*w,"silent",0)
print("exact assertions",C)
