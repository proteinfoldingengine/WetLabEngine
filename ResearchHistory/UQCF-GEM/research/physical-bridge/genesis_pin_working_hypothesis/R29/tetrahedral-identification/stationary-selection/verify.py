"""Exact verification of three laws and the aligned-class boundary. Python 3.11+, SymPy."""
from collections import defaultdict
from hashlib import sha256
from itertools import permutations, product, combinations
import sympy as s

Q=s.Rational
I=s.eye(3)
Z=s.zeros(3)
L=range(4)
V=list(map(s.Matrix,[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]))
N=[v*v.T/3 for v in V]
P=[I-n for n in N]
k=Q(3,8)
assert sum(N,Z)==4*I/3 and sum(P,Z)==8*I/3
assert s.Matrix.hstack(*V).nullspace()==[s.ones(4,1)]
assert s.Matrix.hstack(*[(n-I/3).reshape(9,1) for n in N]).rank()==3
words=[w for n in range(5) for w in product(L,repeat=n)]
pairs=list(product(L,repeat=2))
quad=list(product(L,repeat=4))

def incidence(mode,a,b):
    # Direct static construction. No branch amplitudes or previous output states.
    na,nb=N[a],N[b]
    if a!=b:
        line=V[a].cross(V[b])
        U=line*line.T/line.dot(line)
        assert na*nb+nb*na==na+nb+8*(U-I)/9
    if mode==0:
        return P[a] if a==b else (P[b]+8*U)/9
    if mode==1:
        return I/9+na/3+(s.trace(na*nb)+Q(1,3))*nb
    return (7*I+87*na)/54 if a==b else (-10*I+57*na+69*nb+24*U)/108

def terms(mode,i):
    # Coefficient times A X A^T, divided by k. Hidden factors can be strictly positive.
    if mode==0:
        return [(1,P[i])]
    if mode==1:
        return [(Q(1,3),I),(1,N[i])]
    return [(Q(1,96),I),(Q(1,2),N[i]+I/2)]+[(Q(1,8),n+I/12) for n in N]

def op(mode,i,X):
    return k*sum((w*A*X*A.T for w,A in terms(mode,i)),Z)

def channel(mode,X):
    return sum((op(mode,i,X) for i in L),Z)

def marginal(p,slots):
    out=defaultdict(int)
    for w in quad:
        out[tuple(w[j] for j in slots)]+=p[w]
    return dict(out)

def law(mode):
    C=[incidence(mode,*ab) for ab in pairs]
    assert sum(C,Z)==64*I/9
    F=[op(mode,i,I) for i in L]
    for i in L:
        assert F[i]==(k*P[i] if mode==0 else I/8+k*N[i])
        assert (F[i]*P[i]/2).trace()==(k if mode==0 else Q(1,8))
        assert (F[i]*N[i]).trace()==(0 if mode==0 else Q(1,2))
        if mode==2:
            assert all(w>0 and A.is_positive_definite for w,A in terms(mode,i))
    for a,b in pairs:
        assert k*k*C[4*a+b]==op(mode,b,F[a])
    assert all(M.rank()==(2 if mode==0 else 3) for M in C)
    gram=s.Matrix(16,16,lambda i,j:k**4*s.trace(C[i]*C[j])/3)
    assert gram==gram.T and sum(gram)==1 and min(gram)>0
    spectra=gram.eigenvals()
    assert all(v>=0 for v in spectra)
    assert gram.rank()==[6,4,6][mode]
    if mode==2:
        assert spectra=={0:10,Q(13,192):1,Q(179,9216):3,Q(1,3072):2}
    p={(a,b,c,d):gram[4*a+b,4*d+c] for a,b,c,d in quad}
    for n in range(4):
        snip=marginal(p,range(n))
        assert snip==marginal(p,range(4-n,4))
        p.update(snip)
    assert set(p)==set(words)
    for w in words:
        assert p[w]==p[w[::-1]] and p[w]>0
        if w:
            assert sum(p[w[:-1]+(j,)] for j in L)==p[w[:-1]]
    for pi in permutations(L):
        assert all(p[w]==p[tuple(pi[j] for j in w)] for w in words)
    q=sum(p[w] for w in product(L,repeat=3) if len(set(w))==2)
    assert q==[Q(131,192),Q(113,192),Q(229,384)][mode]
    assert p[0,0,0]==[Q(9,256),Q(11,256),Q(65,1536)][mode]
    print('model',mode,'q',q,'p(000)',p[0,0,0],'Gram',sorted(spectra.items()))
    return p

for j in range(9):
    X=I.zeros(3)
    X[j]=1
    assert channel(0,X)==channel(1,X)==channel(2,X)==X/2+k*sum((n*X*n for n in N),Z)
for i in L:
    B=k*P[i]-I/4
    assert channel(0,B)==5*B/6
laws=list(map(law,range(3)))
for a,b in combinations(L,2):
    p0,p1,p2=[marginal(p,(a,b)) for p in laws]
    assert p0==p1==p2 and sum(p0[i,i] for i in L)==Q(1,4)+Q(1,8)*Q(5,6)**(b-a-1)
assert len({p[0,0,0] for p in laws})==3
assert len({p[0,0,0,0] for p in laws})==3
assert laws[0][0,1,2,3]!=laws[2][0,1,2,3]
serial=''.join(''.join(map(str,w))+'|'+ '|'.join(str(p[w]) for p in laws)+'\n' for w in words)
print('341 triples of weights SHA256',sha256(serial.encode()).hexdigest())
print('9 matrix units, 6 pair marginals, reversals, all 24 relabelings and 256 static weights per model passed')

# Sharpness of the analytic bound for aligned first outputs, using real coefficient matrices.
S=[]
for i in range(3):
    X=s.zeros(3)
    X[(i+1)%3,(i+2)%3]=X[(i+2)%3,(i+1)%3]=1
    S.append(X)
u=s.symbols('u',real=True)
b=1+u/16
t=1-u/8
G=s.Matrix([[4,b,b,b],[b,1,t,t],[b,t,1,t],[b,t,t,1]])
limit=(32*s.sqrt(37)-176)/3
poly=3*u**2+352*u-2304
assert s.expand(4*(1+2*t)-3*b**2+poly/256)==0
assert s.simplify(poly.subs(u,limit))==0 and 0<limit<7
assert s.simplify(Q(113,192)+limit/512-(91+4*s.sqrt(37))/192)==0
assert s.expand((4+u/4)**2-16*(4-u/3)-poly/48)==0
for j in [0,4,limit]:
    data=G.subs(u,j)
    for size in range(1,5):
        for index in combinations(range(4),size):
            assert s.simplify(data.extract(index,index).det())>=0
assert s.simplify(G.subs(u,7).det())<0
assert s.simplify(G.subs(u,-1).extract([1,2],[1,2]).det())<0

def realize(i,X):
    B=[I]+[V[i][j]*S[j] for j in range(3)]
    return sum((G[a,c]*B[a]*X*B[c].T for a,c in pairs),Z).applyfunc(s.expand)/24

for j in range(9):
    X=s.zeros(3)
    X[j]=1
    assert sum((realize(i,X) for i in L),Z).applyfunc(s.simplify)==channel(0,X)
    for i in L:
        assert realize(i,X).subs(u,0)==op(1,i,X)
        assert realize(i,X).subs(u,4)==op(2,i,X)
for i in L:
    F=realize(i,I)
    assert F==I/8+k*N[i] and F*N[i]==N[i]*F
    triple=s.trace(F*realize(i,F))/3
    assert s.simplify(triple-Q(11,256)+u/6144)==0
    assert s.simplify(Q(3,8)*2+Q(17,48)-12*triple-Q(113,192)-u/512)==0

# The scaled commutation cost is the squared norm transverse to (1,1,1).
d,x1,x2,x3=s.symbols('d x1 x2 x3',real=True)
x=s.Matrix([x1,x2,x3])
m=sum(x)/3
a=d*I+sum((x[i]*S[i] for i in range(3)),Z)
assert s.simplify(a*V[0]-(d+2*m)*V[0]+(x-m*V[0]))==Z[:,0]
assert s.expand((x-m*V[0]).dot(x-m*V[0])-x.dot(x)+3*m**2)==0
# On traceless diagonal and imaginary skew directions Phi acts by 1/2.
for X in (s.diag(1,-1,0),s.diag(1,0,-1),*[s.I*(v*w.T-w*v.T)
          for v,w in combinations([I[:,j] for j in range(3)],2)]):
    assert channel(0,X)==X/2
# Changing the calibration condition breaks the dichotomy.
mix=(k*P[0]+I/8+k*N[0])/2
assert mix==I/4 and s.trace(mix**2)/3==Q(1,16)!=Q(3,32)
print('analytic family q = 113/192 + u/512, u_max =',limit)
print('q_max',s.simplify(Q(113,192)+limit/512),'gap',s.N(Q(131,192)-Q(113,192)-limit/512,12))
print('symbolic channel, effects, triple law, PSD endpoints, invalid parameters and wrong calibration checked')
