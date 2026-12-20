"""Exact checks for the four-state comparison. Run with assertions enabled."""
from sympy import Matrix, I, eye, zeros, diag, trace, Rational as Q, simplify, sqrt, kronecker_product as K
from itertools import combinations
E=eye(2)
P=[Matrix([[0,1],[1,0]]), Matrix([[0,-I],[I,0]]),diag(1,-1)]
U=[eye(3)[:,j] for j in range(3)]+[Matrix([-2,-3,-6])/7]
W=[2,3,6,7]
p,q=Q(3,4),Q(1,4)
v=Matrix([1,-1,-1])
M=(2*eye(3)-v*v.T/3)/sqrt(3)
def clean(A):return A.applyfunc(simplify)
def sig(u):return sum((x*a for x,a in zip(u,P)),zeros(2))
def length(u):return sqrt(simplify(u.dot(u)))
def col(A):return A.reshape(len(A),1)
assert clean(M.T*M)==eye(3)*Q(4,3)-v*v.T/3
assert sum((w*u for w,u in zip(W,U)),zeros(3,1))==zeros(3,1)
for T in [eye(3),M]:
    effects=[]; targets=[]
    for j in range(3):
        for a in [-1,1]:
            effects.append((E+a*P[j])/6)
            targets.append((E-a*sig(T[:,j]))/2)
    assert sum(effects,zeros(2))==E
    assert all(simplify(h.det())==0 and trace(h)>0 and h.H==h for h in effects+targets)
    def phi(A):return clean(sum((trace(h*A)*r for h,r in zip(effects,targets)),zeros(2)))
    assert phi(E)==E
    for j in range(3):assert clean(phi(P[j])+sig(T[:,j])/3)==zeros(2)
    rows=[]; tests=[]
    for u,w in zip(U,W):
        assert length(T*u)==1
        a,b=sig(u),sig(T*u)
        assert clean(a*a)==clean(b*b)==E
        r=diag(E+p*a,E-q*b)/4
        assert clean(phi(E+p*a)-(E-q*b))==zeros(2)
        assert trace(r)==1
        rows.append(r)
        tests.append(w*diag(E-a,E+b)/18)
    assert Matrix.hstack(*map(col,rows)).rank()==4
    assert clean(sum(tests,zeros(4)))==eye(4)
    H=diag((1-p)*E,(1-q)*E)/4
    assert simplify(sum(trace(f*r) for f,r in zip(tests,rows)))==trace(H)==Q(1,2)
    for f,r in zip(tests,rows):
        assert clean(f*(r-H))==zeros(4)
    assert clean(sum((w*r for w,r in zip(W,rows)),zeros(4))/18)==eye(4)/4
    print('Spectrum 1/16 3/16 5/16 7/16. Score',1-trace(H),'span 4.')
ratios=[]; old=[]; new=[]
for i,j in combinations(range(4),2):
    d=U[i]-U[j]
    x,y=length(d),length(M*d)
    a,b=(p+q)*x/4,(p*x+q*y)/4
    old.append(a);new.append(b)
    ratios.append(simplify(b/a))
    print(i+1,j+1,'old',a,'new',b,'ratio',ratios[-1])
assert ratios[0]==ratios[1]==(3+sqrt(Q(2,3)))/4<1
assert ratios[3]==(3+sqrt(Q(4,3)))/4>1
assert len(set(old))==4 and len(set(new))==5
print('PASS')
