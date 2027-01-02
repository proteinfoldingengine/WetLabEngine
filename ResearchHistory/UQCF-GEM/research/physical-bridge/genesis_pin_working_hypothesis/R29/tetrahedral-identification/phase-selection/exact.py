"""Exact tests of calibrated phases, static reductions and lower endpoint."""
from itertools import product
import sympy as s
assert __debug__
I = s.eye(3)
J = s.ones(4)/4
E = s.eye(4)
Q = s.Rational
ii = s.I
root = s.sqrt(3)
om = (-1+ii*root)/2
V = [s.Matrix(x) for x in [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]]
M = [v*v.T-I for v in V]
N = [v*v.T/3 for v in V]
P = [I-n for n in N]
L = [2*I-m for m in M]  # unscaled matrices, divide by sqrt(24)
S = range(4)

def ex(X):
    return X.applyfunc(s.expand)

def zero(X):
    assert ex(X).is_zero_matrix, X

def tr(X):
    return s.expand(s.trace(X))

def comm(X,Y):
    return X*Y-Y*X

def rows(A):
    return s.Matrix.vstack(*(a.reshape(1,9) for a in A))

def act(A,X):
    return ex(A*X*A.H/24)

def rev(a,X):
    return ex(X/8+3*N[a]*X*N[a]/8)

def phi(X):
    return sum((act(a,X) for a in L),s.zeros(3))

units = [I[:,i]*I[:,j].T for i,j in product(range(3),repeat=2)]
R = rows(L)
rho = R*R.H/72
zero(rho-2*J/3-(E-J)/9)
zero((9*rho-E)/5-J)
assert R.rank()==4 and tr(rho)==1
u = s.symbols('u',real=True)
assert s.expand((1-4*u)**2-9-8*(u-1)*(2*u+1))==0
print("record spectrum 2/3, 1/9 (x3), rank 4. Calibration polynomial 8(u-1)(2u+1)")
states = []
for z,sign,q0 in [(1,-1,Q(131,192)),(om,1,Q(113,192)),(s.conjugate(om),1,Q(113,192))]:
    D = J+z*(E-J)
    A = [ex(2*I-z*m) for m in M]
    B = rows(A)
    zero(D.H*D-E)
    zero(D**3-E)
    zero(B-D*R)
    zero(B*B.H/72-rho)
    zero(B.T*B.conjugate()-R.T*R.conjugate())
    for C in states:
        ov = tr(C.H*B)/72
        assert s.expand(ov*s.conjugate(ov))==Q(1,3)
    states.append(B)
    G = [act(a,I) for a in A]
    T = 0
    for a in S:
        zero(G[a]-I/4-sign*M[a]/8)
        zero(A[a].H*A[a]/24-G[a])
        assert s.expand(G[a].det())==(0 if sign<0 else Q(1,128))
        assert tr((4*G[a]/3)**2)==Q(1,2)
        zero(phi(M[a])-5*M[a]/6)
        b,c,d = sorted(set(S)-{a})
        C = comm(G[b]-G[c],G[b]-G[d])
        T += tr(C.H*C)
        zero(32*C.H*C-3*P[a]/8)
        for b in S:
            assert tr(G[a]*G[b])/3==Q(1,16)+Q(4*(a==b)-1,96)
    assert T==Q(3,32)
    triples = {(a,b,c):tr(G[c]*act(A[b],G[a]))/3 for a,b,c in product(S,repeat=3)}
    assert sum(triples.values())==1
    q = sum(v for w,v in triples.items() if len(set(w))==2)
    assert q==q0==Q(131,192)-3*sum(g.det() for g in G)
    print("z",z,"T",T,"det G",G[0].det(),"q",q,"all reductions, pairs, reconstructions checked")
print("three pairwise squared overlaps 1/3")

# t=+1 corresponds to -2z=1+i sqrt(3), hence z=conjugate(omega).
t = s.symbols('t', real=True)
def B(a,X):
    return ex(rev(a,X)+ii*t*root*comm(N[a],X)/8)

for X in units:
    zero(sum((B(a,X) for a in S),s.zeros(3))-phi(X))
    for a in S:
        for e in [-1,1]:
            K = 2*I+(1+e*ii*root)*M[a]/2
            zero(act(K,X)-B(a,X).subs(t,e))
print("all nine matrix units checked, including both signs of the commutator")
words = {():I/3}
law = {}
for length in range(1,5):
    words = {w+(a,):B(a,X) for w,X in words.items() for a in S}
    law = {w:tr(X) for w,X in words.items()}
    assert sum(law.values())==1
    for w,p in law.items():
        assert p==law[w[::-1]]==p.subs(t,-t)
        if length<=3:
            assert not p.has(t)
        else:
            a,b,c,d = w
            diff = -Q(9,4096)*t**2*tr(comm(N[d],N[c])*comm(N[b],N[a]))
            assert s.expand(p-p.subs(t,0)-diff)==0
    if length==3:
        assert sum(p for w,p in law.items() if len(set(w))==2)==Q(113,192)
    print("length",length,"words",len(law),"varying",sum(p.has(t) for p in law.values()))
alt = sum(law[a,b,a,b] for a,b in product(S,repeat=2) if a!=b)
nest = sum(law[a,b,b,a] for a,b in product(S,repeat=2) if a!=b)
assert s.expand(4608*alt)==197+24*t**2
assert s.expand(4608*nest)==201-24*t**2
print("pooled ABAB",s.factor(alt),"ABBA",s.factor(nest))
x = {(0,1):1,(1,0):-1,(1,2):1,(2,1):-1,(2,0):1,(0,2):-1}
def test(p):
    return s.expand(sum(a*b*p[u+v[::-1]] for u,a in x.items() for v,b in x.items()))
assert test(law)==-t**2/96
native = {(a,b,c,d):tr(act(L[d],act(L[c],act(L[b],act(L[a],I/3)))))
          for a,b,c,d in product(S,repeat=4)}
assert test(native)>=0
print("cycle test, plane",test(native),"lower endpoint",test(law))
print("exact checks passed")
