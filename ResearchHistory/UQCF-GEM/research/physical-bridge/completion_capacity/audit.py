"""Exact rational audit; diagnostic completions, not inherited physical dynamics."""
import sympy as s
from itertools import product
from collections import Counter
I=s.eye(3); Z=s.zeros(3); e=[I[:,j] for j in range(3)]
Q=[v*v.T/(v.T*v)[0] for v in (e[0],e[0]+e[1],e[0]+e[1]+e[2])]
P=[I-q for q in Q]
def sm(seq,n): return sum(seq,s.zeros(n))
def close_word(w):
    K=I
    for j in w: K=P[j]*K
    return K

def mu(i,j,n):
    a=s.zeros(n); a[i,j]=1; return a

def verify(M,r):
    n=M.rows; N=n+r; I=s.eye(N); D=s.eye(n)-M.T*M; Dp=s.eye(n)-M*M.T
    t=s.trace(D)
    assert t==s.trace(Dp) and t>=0
    assert D.is_positive_semidefinite and Dp.is_positive_semidefinite
    q=min(t,r)
    def phi(X):
        A=X[:n,:n]; B=X[n:,n:];
        if not t: return s.diag(M*A*M.T,B)
        z=s.trace(D*A)
        return s.diag(M*A*M.T+q/(r*t)*s.trace(B)*Dp+(1-q/t)*z*Dp/t,
                      q/(r*t)*z*s.eye(r)+(1-q/r)*B)
    assert phi(I)==I
    # Analytic CP from the direct-sum compression, single Kraus and positive measure-prepare terms.
    # Also exact Choi PSD: Choi matrix is real symmetric and SymPy certifies it.
    choi=s.zeros(N*N)
    for i,j in product(range(N),repeat=2):
        x=mu(i,j,N); y=phi(x); assert s.trace(x)==s.trace(y)
        choi[i*N:(i+1)*N,j*N:(j+1)*N]=y
        if t<=r and i<n and j<n: assert y[:n,:n]==M*x[:n,:n]*M.T
    assert choi.is_positive_semidefinite, (M,r)
    A=s.diag(s.eye(n),s.zeros(r)); out=phi(A)
    leakage=s.trace(out[:n,:n]-M*M.T)
    assert leakage==max(0,t-r)
    return t,leakage

# Selected original word and unconditional diagnostic replay of all outcomes.
w=(0,1,2,0); K=close_word(w); M=K[1:,1:]; D=s.eye(2)-M.T*M
assert D==s.Matrix([[s.Rational(3,4),s.Rational(1,6)],[s.Rational(1,6),s.Rational(4,9)]])
assert s.trace(D)==s.Rational(43,36)
L=[]
for bits in product((0,1),repeat=4):
    A=I
    for j,b in zip(w,bits): A=(Q[j] if b else P[j])*A
    L.append(A)
assert L[0]==K
assert sm((a.T*a for a in L),3)==I and sm((a*a.T for a in L),3)==I
E=lambda X: sm((a*X*a.T for a in L),3)
assert E(Q[0])==E(e[1]*e[1].T)
for X in [Q[0],e[1]*e[1].T,P[0]/2,I/3]:
    print('full unread input diagonal',list(X.diagonal()),'readings',[s.trace(p*E(X)) for p in P], 'extra active weight',s.trace(P[0]*(E(X)-K*X*K.T)))
assert s.trace(P[0]*E(P[0]/2))==s.Rational(25,36)
assert s.trace(P[0]*K*(P[0]/2)*K.T)==s.Rational(29,72)
assert s.trace(P[0]*E(Q[0]))==s.Rational(11,18)

# Exhaustive declared selected words, including repeats. Threshold is analytic;
# enumeration checks first occurrence of obstruction in this restricted alphabet.
for length in range(2,9):
    c=Counter(); examples={}
    for interior in product(range(3),repeat=length-2):
        w=(0,*interior,0); m=close_word(w)[1:,1:]; t=s.trace(s.eye(2)-m.T*m)
        key='above_1' if t>1 else 'at_1' if t==1 else 'below_1'
        c[key]+=1; examples.setdefault(key,(w,str(t)))
    print('length',length,'counts',dict(c),'examples',examples)

# Test the sharp general bound in both regimes, several dimensions and zero defect.
fixtures=[(M,1),(M,2),(close_word((0,1,0))[1:,1:],1),(s.eye(2),1),
          (s.zeros(2),1),(s.zeros(2),2),(s.diag(s.Rational(1,2),s.Rational(2,3),s.Rational(3,4)),1),
          (s.diag(s.Rational(1,2),s.Rational(2,3),s.Rational(3,4)),2)]
for m,r in fixtures:
    print('completion fixture',m.rows,r,verify(m,r))
# Covariance under anchor phase flips fixes K but not all individual occurrence operators.
U=s.diag(-1,1,1)
assert U*K*U==K and U*P[0]*U==P[0]
assert U*P[1]*U!=P[1] and U*P[2]*U!=P[2]
print('PASS: exact rational audit; no native completion derived.')
