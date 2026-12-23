"""Separate targeted check of reported review controls and scalar sign.
Not the reviewer's code; no sampling, no new scientific campaign."""
import sympy as s
from itertools import combinations
I=s.I; Q=s.Rational; eta=1/s.sqrt(3); E=s.eye(3); z,x,u=tuple(E[:,j] for j in range(3)); Z=s.eye(6)
def simp(m): return m.applyfunc(s.simplify)
def trP(m): return simp(s.Matrix(2,2,lambda a,b:s.trace(m[3*a:3*a+3,3*b:3*b+3])))
def h(q):
    F=E+q*q.H
    phi=[F[r,j] for j in (1,2) for r in range(3)]
    return simp(s.Matrix(6,6,lambda a,b:s.conjugate(phi[a])*phi[b]*(1 if a//3==b//3 else eta)))
rays=[z,x,u]+[(a+t*b)/s.sqrt(2) for a,b in combinations([z,x,u],2) for t in [1,-1,I,-I]]
H=[h(q) for q in rays]; D=H[13]-H[14]
G=s.diag(1,22,1,1,1,22)/24; G[1,5]=G[5,1]=7/(8*s.sqrt(3))
P=[s.diag(1,0),s.diag(0,1),s.Matrix([[0,1],[1,0]])]; Bi=s.eye(2)/2+s.Matrix([[0,I],[-I,0]])/4
def exp(M,h,B):return s.simplify(s.trace(trP(M.H*h*M)*B))
def failures(M):return sum(exp(M,h,B)!=exp(Z,h,B) for h in H for B in P)
def row(M):return [failures(M),trP(M.H*G*M),exp(M,D,Bi)]
p,q=s.symbols('p q',real=True)
T=s.Matrix([[0,3*eta-p-I*q],[p+I*q,0]])
assert s.simplify(T[0,1]+T[1,0]-3*eta)==0
assert s.simplify(s.trace(I*(T-T.H)*Bi)-(3*eta/2-p))==0
wrong=s.Matrix([[0,3*eta-p+I*q],[p+I*q,0]])
assert s.simplify(wrong[0,1]+wrong[1,0]-3*eta)==2*I*q
print('Review item 4 sign: T01=3eta-p-iq; wrong +iq gives residual 2iq; scalar verified.')
g=(1+I*s.sqrt(2))/s.sqrt(3); Alt=Z[:,[4,1,0,5,2,3]]*s.diag(1,1,1,g,s.conjugate(g),1)
for name,B,orig,alt in [('sign flip',s.eye(2)-Bi,s.sqrt(3)/2,-s.sqrt(3)/2),('real',s.Matrix([[Q(1,2),Q(1,4)],[Q(1,4),Q(1,2)]]),0,0),('rank one',s.Matrix([[1,I],[-I,1]])/2,-s.sqrt(3),s.sqrt(3))]:
    a,b=exp(Z,D,B),exp(Alt,D,B)
    assert (a,b)==(orig,alt)
    print(name, a,b)
for scale,fail,gram,d in [(Q(1,2),6,Q(31,32),-3*s.sqrt(3)/8),(2,6,Q(9,8),-3*s.sqrt(3)/4)]:
    M=s.eye(6);M[4,4]=scale
    a,b,c=row(M);assert a==fail and b==s.diag(1,gram) and c==d
    print('row4 scale',scale,a,b,c)
M=s.diag(1,1,1,2,1,1);a,b,c=row(M)
assert (a,b,c)==(4,s.diag(1,Q(9,8)),-s.sqrt(3)/2)
print('lambda=2',a,b,c)
print('Targeted corroboration passed; independent review source retained verbatim; no universal search.')
