"""Exact checks, Python 3 and SymPy. Run with assertions enabled."""
from sympy import Matrix, eye, I, diag, zeros, trace, sqrt, simplify, kronecker_product as K, Rational as Q
from itertools import combinations
def rank(ms): return Matrix.hstack(*(a.reshape(len(a),1) for a in ms)).rank()
def commdim(ms):
    n=ms[0].rows
    return n*n-Matrix.vstack(*(K(a,eye(n))-K(eye(n),a.T) for a in ms)).rank()
def clean(a):return a.applyfunc(simplify)
# Nonorthogonal rank-one sources
R=diag(1,0)
S=Matrix([[1,1],[1,1]])/2
D=R-S
assert R*R==R and S*S==S and trace(R*S)==Q(1,2)
assert D**2==eye(2)/2 and rank([R,S,eye(2)])==3
assert rank([R,S,(eye(2)/sqrt(2)+D)/2])==3
print('Pure pair span 2, with positive part 3')
# A unital qutrit span with scalar commutant
A=diag(1,0,-1)
B=Matrix([[0,1,0],[1,0,1],[0,1,0]])
L=[eye(3)/3,(eye(3)+A/2)/3,(eye(3)+B/2)/3]
assert all(m.is_positive_definite and trace(m)==1 for m in L)
assert rank(L)==3 and commdim(L)==1 and rank(L+[diag(1,0,0)])==4
print('Unital qutrit span 3, commutant 1, with positive part 4')
# Section 4.15
E=eye(2)
P=[Matrix([[0,1],[1,0]]),Matrix([[0,-I],[I,0]]),diag(1,-1)]
U=[eye(3)[:,j] for j in range(3)]+[Matrix([-2,-3,-6])/7]
v=Matrix([1,-1,-1])
M=(2*eye(3)-v*v.T/3)/sqrt(3)
p,q=Q(3,4),Q(1,4)
Z=diag(E,-E)
def sig(d):return sum((x*a for x,a in zip(d,P)),zeros(2))
def length(d):return sqrt(simplify(d.dot(d)))
for T in (eye(3),M):
    rows=[diag(E+p*sig(u),E-q*sig(T*u))/4 for u in U]
    assert rank(rows)==rank(rows+[eye(4)])==4
    assert commdim(rows)==2 and all(Z*a==a*Z for a in rows)
    assert trace(Z)==0 and rank(rows+[Z])==5
    parts=[]
    for i,j in combinations(range(4),2):
        d=U[i]-U[j]
        D=rows[i]-rows[j]
        a,b=p*length(d)/4,q*length(T*d)/4
        H=diag(a*E,b*E)
        assert a>b>0 and clean(H**2-D**2)==zeros(4)
        F,G=(H+D)/2,(H-D)/2
        assert clean(F*G)==zeros(4)
        for m in [F,G]:
            assert rank(rows+[m])==rank(rows+[m,Z])==5
            parts.append(m)
    assert rank(rows+parts)==5
    print('T =', 'I' if T==eye(3) else 'M', 'commutant 2, original span 4, with any or all 12 parts 5')
print('PASS')
