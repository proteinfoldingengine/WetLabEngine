"""Independent check using the pinned original probabilities and a rotated Kraus basis."""
from hashlib import sha1, sha256
from pathlib import Path
from types import ModuleType
from itertools import permutations, product
from fractions import Fraction
from decimal import Decimal, localcontext
import sys
import numpy as np
import sympy as s

raw=Path(sys.argv[1]).read_bytes()
assert sha1(b'blob %d\0'%len(raw)+raw).hexdigest()=='44dfe458bfb620ca219c2351f4d4c5fc1d133613'
src=ModuleType('original')
exec(compile(raw,'history_algebra.py','exec'),src.__dict__)
P=src.tetrahedral_projectors()
k=src.tetrahedral_weight()
I=np.eye(3)
E=np.sqrt(k)*np.stack(P)
W=np.eye(4)+(np.exp(2j*np.pi/3)-1)*np.ones((4,4))/4
D=np.einsum('ij,jab->iab',W,E)
tol=1e-12
assert np.allclose(W@W.conj().T,np.eye(4),atol=tol,rtol=0)
assert np.min(np.linalg.svd(D,compute_uv=False))>.3
assert all(np.linalg.matrix_rank(e,tol)==2 for e in E)


def apply(ops,x):
    return np.sum(ops@x@ops.conj().transpose(0,2,1),axis=0)


for x in np.eye(9).reshape(9,3,3):
    assert np.max(abs(apply(E,x)-apply(D,x)))<tol
for law in E,D:
    assert np.max(abs(apply(law,I/3)-I/3))<tol
w_bad=np.eye(4)+(1j-1)*np.ones((4,4))/4
b=np.einsum('ij,jab->iab',w_bad,E)
assert np.max(abs(apply(b,I/3)-I/3))<tol
# Compare a choice that retains the uniform marginal while losing the pair calibration.
assert abs(np.trace((b[0].conj().T@b[0])@(b[0]@b[0].conj().T)).real/3-3/32)>.01
print('Git blob validated, nine matrix units and stationary inputs checked, wrong phase rejected')

p,q={},{}
for n in range(5):
    for w in product(range(4),repeat=n):
        p[w]=src.branch_probability(I/3,P,w,k)
        state=I/3
        for i in w:
            state=D[i]@state@D[i].conj().T
        q[w]=float(np.trace(state).real)
        assert np.linalg.eigvalsh(state)[0]>0
def as_fraction(value,n):
    scale=3*24**n
    a=Fraction(round(value*scale),scale)
    assert abs(float(a)-value)<tol
    return a
rows=''.join(f"{''.join(map(str,w))}|{as_fraction(p[w],len(w))}|{as_fraction(q[w],len(w))}\n" for w in p)
h=sha256(rows.encode()).hexdigest()
assert h=='be998e823d19c2f8c96a438ee5845ba1324519683fb9c79421ead5e7e58e2066'
print('independent paired weight digest',h)
arrays=[np.array([law[w] for w in product(range(4),repeat=4)]).reshape((4,)*4) for law in (p,q)]
for a in range(4):
    for b in range(a+1,4):
        m,n=[law.sum(axis=tuple(set(range(4))-{a,b})) for law in arrays]
        assert np.max(abs(m-n))<tol
        assert abs(np.trace(m)-(.25+.125*(5/6)**(b-a-1)))<tol
t=arrays[0]
ds=sorted(np.sum(abs(t-t.transpose(perm)))/2 for perm in permutations(range(4)))
assert sum(d<tol for d in ds)==2 and abs(ds[2]-1/32)<tol and abs(ds[-1]-41/576)<tol
print('six pair controls and 24 permutations passed')
# Independent binomial recurrence, with no data sampling.
for a in (131,113):
    with localcontext() as ctx:
        ctx.prec=70
        r=Decimal(a)/192
        mass=(1-r)**512
        low=mass
        for j in range(325):
            mass*=Decimal(512-j)/(j+1)*r/(1-r)
            low+=mass
        err=low if a==131 else 1-low
        assert err<Decimal('0.02')
        print('binomial check',a,'%.8f'%err)

# Check the new real-output lemma symbolically.
x=s.Symbol('x',positive=True)
r=s.sqrt(4*x-3*x*x)
f=(2-x+r)/2
g=(2-x-r)/2
assert s.simplify(f+g+x-2)==s.simplify(f*f+g*g+x*x-2)==0
assert s.simplify(f**3+g**3+x**3-2-3*x*(1-x)**2)==0
deficit=3*x*(1-x)**2-x*(f-x)**2-(s.Rational(1,3)-x)*(f-g)**2
assert s.simplify(deficit-x*(s.Rational(2,3)-(1-3*x/2)*(r-x)))==0
assert s.simplify((s.Rational(2,5)+3*x/2)*(1-3*x/2)-
                  (s.Rational(49,100)-s.Rational(9,4)*(x-s.Rational(1,5))**2))==0
assert s.simplify(deficit.subs(x,0))==0
for j in (1,10,100,200,500,1000):
    v=s.Rational(j,3000)
    assert (deficit.subs(x,v)-s.Rational(53,300)*v).is_positive
print('real-output lemma: exact moment, gap and tangent identities, boundary and six positive controls passed')

# Exploratory static construction. Use intersections of supplied planes, no branch updates.
normals=[s.Matrix(v) for v in ((1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1))]
planes=[s.eye(3)-n*n.T/3 for n in normals]
C={}
for a,b in product(range(4),repeat=2):
    if a==b:
        C[a,b]=planes[b]
    else:
        line=normals[a].cross(normals[b])
        C[a,b]=(planes[b]+8*line*line.T/line.dot(line))/9
    assert C[a,b]==planes[b]*planes[a]*planes[b]
assert sum(C.values(),s.zeros(3))==s.Rational(64,9)*s.eye(3)
G=s.Matrix(16,16,lambda i,j: s.Rational(3,8)**4*
           s.trace(C[divmod(i,4)]*C[divmod(j,4)])/3)
assert G==G.T and G.rank()==6 and sum(G)==1 and min(G)>0
for (a,b,c,d) in product(range(4),repeat=4):
    v=G[4*a+b,4*d+c]
    assert v==as_fraction(p[a,b,c,d],4)
print('static plane intersections recover all 256 native weights, symmetric Gram rank 6')

# Under exact pair calibration and one normal Kraus operator per label.
k0=s.Rational(3,8)
assert s.factor(s.diff(x*(1-x)**2,x)-(1-x)*(1-3*x))==0
assert 3*k0**3*4*s.Rational(1,3)*s.Rational(4,9)==s.Rational(3,32)
assert 3/(8*k0**3)==s.Rational(64,9)
assert s.Rational(150,53)*3/k0**3==s.Rational(25600,159)
for ops,law,upper in ((E,p,131),(D,q,113)):
    middle=sum(value for w,value in law.items() if len(w)==3 and len(set(w))==2)
    assert abs(middle-upper/192)<tol
    deficit=0.
    for a,op in enumerate(ops):
        effect=op.conj().T@op
        assert np.max(abs(effect-op@op.conj().T))<tol
        assert np.max(abs(effect.imag))<tol
        y=np.linalg.eigvalsh(effect)[0]/k
        assert abs(law[a,a,a]-9/256-k**3*y*(1-y)**2)<tol
        deficit+=3*k**3*y*(1-y)**2
        assert y/2<=(64/9)*(131/192-middle)+tol
    assert abs(deficit-(131/192-middle))<tol
print('repeat bounds and both endpoints checked for the normal single-operator case')
