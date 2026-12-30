import itertools as it
import sympy as s

I=s.I; R=s.Rational; E=s.eye(2); O=s.zeros(2); J=s.eye(4)
X=s.Matrix([[0,1],[1,0]]); Y=s.Matrix([[0,-I],[I,0]]); Z=s.diag(1,-1)
H=-(2*X+3*Y+6*Z)/7
V=[X,Y,Z,H]
def simp(m): return m.applyfunc(s.simplify)
def eq(a,b): return simp(a-b)==s.zeros(*a.shape)
def off(m): return O.row_join(m).col_join(m.H.row_join(O))
S=[s.diag(v,-v) for v in V]; D=s.diag(E,-E)
G=s.Matrix(4,4,lambda a,b:s.trace(V[a]*V[b])/2)
accepted=[]
for pi in it.permutations(range(4)):
    for signs in it.product((-1,1),repeat=4):
        if all(G[a,b]==signs[a]*signs[b]*G[pi[a],pi[b]] for a in range(4) for b in range(4)):
            accepted.append((pi,signs))
assert accepted==[(tuple(range(4)),(-1,)*4),(tuple(range(4)),(1,)*4)]
print('signed Gram permutations: 2/384')
# Solve complex linear equations on the full carrier (not an assumed sector cut).
M=s.Matrix(4,4,s.symbols('m:16'))
for sign in (1,-1):
    L,_=s.linear_eq_to_matrix([v for a in S for v in M*a-sign*a*M],list(M))
    assert L.rank()==14
    basis=[s.Matrix(4,4,list(v)) for v in L.nullspace()]
    if sign==1: assert all(eq(a*D,D*a) for a in basis)
    else: assert all(eq(a*D,-D*a) for a in basis)
print('complex commutant and anti-commutant dimensions: 2, 2')
phases=[1,-1,I,-I,(3+4*I)/5]
W=off(E)
assert eq(W*W,J)
for z in phases:
    A=off(z*E); U=s.diag(z*E,E)
    assert eq(A,U*W*U.H) and eq(A*A,J) and eq(A.H,A)
    assert all(eq(A*a*A,-a) for a in S)
    assert all(eq(U*a*U.H,a) for a in S)
print('5 exact phase representatives, one reversing orbit')
# All normalized cross blocks: fixed rank-one supports versus full supports.
P=s.diag(1,0)
M1=P/s.sqrt(2); M2=I*M1
assert eq(off(M2),s.diag(I*E,E)*off(M1)*s.diag(-I*E,E))
N1=E/2; N2=s.diag(1,2)/s.sqrt(10)
for n in (N1,N2):
    A=off(n); assert s.simplify(s.trace(A*A))==1 and n.rank()==2
assert s.simplify(s.det(N1*N1.H)-s.det(N2*N2.H))!=0
# The existing z leaf is identified by the largest absolute hub overlap.
assert max(range(3),key=lambda k:abs(G[k,3]))==2
Pplus=(J+S[2])/2; Pminus=(J-S[2])/2
Aplus=off(s.Matrix([[0,1],[0,0]]))/s.sqrt(2)
Aminus=off(s.Matrix([[0,0],[1,0]]))/s.sqrt(2)
assert eq(Pplus*Aplus*Pplus,Aplus) and eq(Pminus*Aminus*Pminus,Aminus)
assert eq(Pplus*Aminus*Pplus,s.zeros(4))
print('full-support collision rejected; fixed rank-one and two intrinsic support pairs passed')
# Relabel and mix proof sectors by an exact unitary.
Q=s.Matrix([[R(3,5),0,R(4,5),0],[0,I,0,0],[-R(4,5),0,R(3,5),0],[0,0,0,1]])
assert eq(Q*Q.H,J)
for pi in it.permutations(range(4)):
    T=[Q*S[i]*Q.H for i in pi]; A=Q*W*Q.H
    assert all(eq(A*a*A,-a) for a in T)
    assert all(s.simplify(s.trace(T[a]*T[b])/4-G[pi[a],pi[b]])==0 for a in range(4) for b in range(4))
print('24 permutations with non-block-diagonal unitary: passed')
for p,q in [(R(3,4),R(1,4)),(R(1,2),R(1,2))]:
    B=[s.diag(p*v,-q*v) for v in V]
    for a in B:
        assert eq(a*a,s.diag(p*p*E,q*q*E))
        assert eq(W*a*W,s.diag(-q*a[:2,:2]/p, -p*a[2:,2:]/q))
        assert eq(W*a*W,-a)==(p==q)
        assert eq(W*((J+a)/4)*W,(J+W*a*W)/4)
        assert ((J+a)/4).is_positive_definite
    for z in phases:
        U=s.diag(z*E,E)
        assert all(eq(U*a*U.H,a) for a in B)
    for a,b,c in it.product(B,repeat=3):
        assert s.simplify(s.trace(W*a*b*c*W)-s.trace(a*b*c))==0
    print('p,q=',p,q,'full centered-line reversal:',p==q,'stationary and trace-product controls passed')
# Removing the hub destroys absolute Gram rigidity: actual signed swap.
K=s.diag((X+Y)/s.sqrt(2),(X+Y)/s.sqrt(2))
assert eq(K*K,J) and eq(K*S[0]*K,S[1]) and eq(K*S[1]*K,S[0]) and eq(K*S[2]*K,-S[2])
assert all(not eq(K*S[3]*K,e*S[3]) for e in (-1,1))
print('hub-removal adversarial control: nontrivial signed permutation exists')
