"""Sharp rank threshold under separate branch conjugation invariance."""
from itertools import product
import sympy as s
assert __debug__
Q=s.Rational
I=s.eye(3)
S=[s.Matrix(v) for v in product([1,-1],repeat=3) if s.prod(v)==1]
def M(v):
    a,b,c=v
    return s.Matrix([[0,c,b],[c,0,a],[b,a,0]])
def block(a,z,C):
    return s.Matrix([[a]]).row_join(z.T).col_join(z.row_join(C))
def zero(X):
    assert all(s.expand(u)==0 for u in X),X
basis=[I]+[M(I[:,j]) for j in range(3)]
def act(W,X):
    return sum((W[i,j]*basis[i]*X*basis[j] for i,j in product(range(4),repeat=2)),s.zeros(3))/24

whole=s.diag(16,4,4,4)
w=s.Symbol('w')
assert s.factor(4*w*(6-2*w)-(3+w)**2)==-9*(w-1)**2
assert s.expand(4*w*(6-2*w)-(3-w)**2+3*(3*w-1)*(w-3))==0
for a in S:
    u=s.Matrix([2,*(-a)])
    zero((whole-u*u.T)*s.Matrix([1,*(-2*a)]))
    assert (whole-u*u.T).rank()==3
U=s.Matrix.hstack(*(s.Matrix([4,*a])/s.sqrt(3) for a in S))
zero(U.T*whole.inv()*U-s.eye(4)/3-s.ones(4)/4)
W=[U[:,i]*U[:,i].T for i in [0,1]]
P=2*(whole-W[0]-W[1])
assert P==s.Matrix([[32,-16,0,0],[-16,20,0,0],[0,0,20,-4],[0,0,-4,20]])/3
assert P.is_positive_definite
x,y,h2,h3=s.symbols('x y h2 h3')
w=x+Q(5,3)
h=s.Matrix([y-Q(1,3),h2,h3])
A=block(12-4*w,3*S[2]-h,2*w*I+2*M(h))
v=h2-h3
assert s.expand(s.trace(P.inv()*A)-2-x/2+y/8)==0
E=(A*P.inv()*A-A).subs(y,4*x)
zero([E[0,2]-E[0,3]-x*(39*v-90)/8,E[1,2]-E[1,3]-x*(60*v-72)/32])
E=E.subs(x,0)
zero([E[1,1]-4*E[0,0]-3*v,E[1,1]+2*E[0,1]-(v-1)*(v-2)/2])
print("real ranks: single-branch, three-branch and (1,1,2,2) exclusions checked")
W.append(block(4,S[2],S[2]*S[2].T))
W.append(whole-sum(W,s.zeros(4)))
assert 3*W[3]==s.Matrix([[4,-5,-3,3],[-5,7,3,-3],[-3,3,7,1],[3,-3,1,7]])
assert [W[3][:j,:j].det() for j in range(1,5)]==[Q(4,3),Q(1,3),Q(4,9),0]
assert [a.rank() for a in W]==[1,1,2,3]
G=[act(a,I) for a in W]
for a,g in zip(S,G):
    assert g==(I+a*a.T)/8 and g.is_positive_definite
words={():I/3}
for n in range(1,4):
    words={u+(j,):act(a,T) for j,a in enumerate(W) for u,T in words.items()}
    assert sum(s.trace(T) for T in words.values())==1
    assert all(T.is_positive_definite for T in words.values())
q=sum(s.trace(T) for w,T in words.items() if len(set(w))==2)
assert q==Q(343,576)
print("real full-support control ranks 1,1,2,3. Exact q",q)
