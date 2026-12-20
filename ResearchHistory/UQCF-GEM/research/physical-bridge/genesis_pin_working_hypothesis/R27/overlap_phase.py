"""Exact overlap tests. Requires SymPy and enabled assertions."""
from itertools import product, combinations
import sympy as s
if not __debug__:
    raise RuntimeError("Enable assertions")
I=s.I
root=s.sqrt
z=lambda a:252960+1860*I*a
V=s.Matrix([[8,root(3)*a,root(5)*b] for a,b in product((1,I),(1,-1))]).T
G=s.simplify(V.H*V)
def tri(M,i,j,k):
    return s.expand(M[i,j]*M[j,k]*M[k,i])
faces=list(combinations(range(4),3))
assert [tri(G,*f) for f in faces]==[z(a) for a in (1,-1,-1,1)]
assert G.rank()==3
def edge(i,j):
    return s.expand(G[i,j]*G[j,i])
def sign(x):
    return int(s.sign(x))
# Check all choices of shared edge, with common directed edge first.
tests={}
for i,j in combinations(range(4),2):
    k,l=sorted(set(range(4))-{i,j})
    d,e,f=edge(i,j),edge(i,k),edge(i,l)
    assert (edge(k,l),edge(j,k),edge(j,l))==(d,f,e)
    H=s.Matrix([[72,root(d)],[root(d),72]]).inv()
    u=s.Matrix([root(e),z(1)/root(d*e)])
    for b in (1,-1):
        v=s.Matrix([root(f),z(b)/root(d*f)])
        c=s.expand((u.H*H*v)[0])
        r=s.expand(72-(u.H*H*u)[0])
        assert r==s.expand(72-(v.H*H*v)[0]) and r>0
        m=s.expand(c*c.conjugate())
        discr=s.factor(4*d*m-(d+m-r**2)**2)
        assert d+m>r**2
        tests.setdefault((d,b),(m,r,discr))
        assert tests[d,b]==(m,r,discr)
        assert sign(discr)=={3844:(1,0),4770:(1,-1),3490:(1,1)}[int(d)][int(b<0)]
        if discr<0:
            assert s.simplify(root(d)-root(m)-r)>0
            assert root(m)+r < s.Rational(6902,100)
        else:
            for side in (-1,1):
                w=c*(d+m-r**2+side*I*root(discr))/(2*m)
                assert s.simplify(w*w.conjugate()-d)==0
                assert s.simplify((w-c)*(w-c).conjugate()-r**2)==0
for key,value in sorted(tests.items()):
    print("edge, relative sign",key,"center squared, radius, discriminant",value)
# Real first row gauge, rescale columns 2,3 by sqrt(4770),sqrt(3490).
counts={}
for a,b,c in product((1,-1),repeat=3):
    M=s.Matrix([[72,62,4770,3490],[62,72,z(a)/62,z(b)/62],
                [4770,0,72*4770,z(c)],[3490,0,0,72*3490]])
    for i,j in combinations(range(4),2):
        M[j,i]=M[i,j].conjugate()
    for n in (1,2,3):
        assert s.simplify(M[:n,:n].det())>0
    scale=[1,1,4770,3490]
    for i,j in combinations(range(4),2):
        assert s.expand(M[i,j]*M[j,i])==edge(i,j)*scale[i]*scale[j]
    vals=[s.expand(tri(M,*face)/s.prod(scale[i] for i in face)) for face in faces]
    assert vals[:3]==[z(a),z(b),z(c)]
    det=s.simplify(M.det()/(4770*3490))
    key=(int(s.sign(det)),vals[-1] in (z(1),z(-1)))
    counts[key]=counts.get(key,0)+1
    if det>=0:
        assert key[1]
        assert (det==0)==(a==-b==-c)
        assert M.rank()==(3 if det==0 else 4)
    print((a,b,c),"det",det,"fourth",vals[-1])
assert counts=={(-1,True):2,(-1,False):2,(0,True):2,(1,True):2}
# XOR permutations act transitively on omitted faces while preserving edge data.
for t in range(4):
    assert all(edge(i^t,j^t)==edge(i,j) for i,j in combinations(range(4),2))
# Two overlapping triples, with independent local sign conventions.
S=(-1,-1,1,1)
for u,v in product((1,-1),repeat=2):
    X=[u*S[i] for i in (0,1,2)]
    Y=[v*S[i] for i in (1,2,3)]
    assert X[1]*X[2]==Y[0]*Y[1]==S[1]*S[2]
    assert (X[1:]==Y[:2])==(u==v)
    assert X[0]*X[1]*Y[0]*Y[2]==S[0]*S[3]
# Drop the unsigned face data. All-positive square roots give a PD completion.
W=s.Matrix(4,4,lambda i,j:root(edge(i,j)))
for n in range(1,5):
    assert s.simplify(W[:n,:n].det())>0
print("All-positive completion has strictly positive leading minors.")
# Rank-three boundary in each of 14 sign regions.
# Determinant via permutation expansion, in Q(sqrt(18497)).
from itertools import permutations
def exactdet(M):
    return s.expand(sum((-1)**sum(p[i]>p[j] for i,j in combinations(range(4),2))
                        *s.prod(M[i,p[i]] for i in range(4)) for p in permutations(range(4))))
patterns=set()
for a,b,c in product((1,-1),repeat=3):
    for big in range(3):
        M=W.copy()
        for l,((i,j),sg) in enumerate(zip([(1,2),(1,3),(2,3)],(a,b,c))):
            t=s.Rational(sg,25 if big==l else 1000)
            M[i,j]*=(1-t*t+2*I*t)/(1+t*t)
            M[j,i]=M[i,j].conjugate()
        assert exactdet(M)<-8000
        patterns.add((a,b,c,(a,-b,c)[big]))
assert len(patterns)==14
half=s.Rational(42,1000)
amp=root(3844*4770*3490)
assert 72**3-72*(3844+4770+3490)+2*amp*(1-2*half**2)>0
assert 72**3-72*(3844+4770+3490)+amp<0
print("24 negative endpoints, 14 rank-three sign regions",sorted(patterns))
odd=[p for p in patterns if s.prod(p)==-1]
for face in faces:
    assert len(odd)==len({tuple(p[i] for i in face) for p in odd})==8
print("Odd parity control gives all eight assignments once on each triple.")
print("PASS")
